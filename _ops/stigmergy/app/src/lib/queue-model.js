// queue-model.js — the unified QUEUE item model (Phase 4, the QUEUE reframe).
//
// QUEUE is the prospective deck: it holds ONLY open, future-facing items, and
// items are closed by git events. A board that never claims past facts cannot
// lie about them (Two Batons / Drift and Consolidation).
//
// Every item is HONEST about its own staleness:
//   - it asserts an act at a time from a vantage ("announced at T, from X")
//   - it names its stale_if git-condition (the commit that would retire it)
//   - it points to live state (a STATE entry / its LOG history)
//   - it never declares present truth
//
// Items come from board messages:
//   - RESOURCE_REQUEST without a matching GRANT/DENY    → 'resource_request'
//   - BROADCAST with payload.kind 'handoff_ready'        → 'handoff_ready'
//   - BROADCAST with payload.kind 'vector_proposal'      → 'vector_proposal'
//     (Weave swarm's proposals — promote-unsung, new-typed-link, label-
//      enrichment, stage-transition, vector-tuning. Render as cards in
//      QUEUE; resolve via the existing RESOURCE_GRANT/RESOURCE_DENY flow
//      referencing the proposal's message id.)
//   - BROADCAST with payload.kind 'weave_flag'           → 'weave_flag'
//     (Deposit Ceremony's flags for a future Weave — backlink_audit,
//      missing_connection_audit, section_expansion, hub_candidate,
//      mirror_link_sweep, standard_reference. Carries source_entries: [string]
//      so a commit touching any one of them closes it via reconcileQueue.
//      Unlike a vector_proposal, a GRANT/DENY does not retire an entry flag:
//      the Weave still has to carry it out and lint-weave-flags.py still counts
//      it, so it stays, marked `answered`, until a trailer or a Declined line
//      greys it (reconcileWeaveFlags).
//      A PROPAGATE flag (flag_type 'propagate') is a decision for every page:
//      no source entries, never closed by a GRANT/DENY or a touch, only by a
//      Palace-Resolves trailer — see reconcileWeaveFlags.)
//   - BROADCAST with payload.kind 'human_eval' naming a page → 'human_eval'
//     (Loudon's review notes from a page's rich face, posted by
//      _ops/rich-face/rich-handler.mjs. Keyed on the kind and the page the
//      note names — never on the board or session_id. One card per page and
//      round (buildReviewCards). Closes like a weave_flag: a commit touching
//      the page, or a RESOURCE_GRANT/DENY.)
//
// A RETRACT whose `re` names any of these messages withdraws its card
// (SCHEMA — Reference §9), as it does a handoff_ready. A RETRACT whose `re`
// names an answer withdraws the answer, and the card it retired is back in
// play: a GRANT/DENY retracted leaves its card unanswered; a handoff_closed
// retracted leaves its handoff claimed (or open, if no live claim); a claim
// retracted leaves it open. A RETRACT naming a RETRACT does nothing: the first
// retraction stands. Retracting a partial close leaves the remainder it posted
// standing: a handoff_ready of its own, retracted by name if it should go too
// (mirrors _ops/stigmergy/handoff-model.mjs foldHandoffs). A commit that
// closed a weave flag still closes it, whatever becomes of its answer.
//
// reconcileQueue() layers git resolution on top: given the LOG commits, it
// marks an item resolved when its stale_if is satisfied — the prospective →
// retrospective crossing made concrete.

import { tsCompare, tsToEpoch } from './format.js';
import { normalizeApplyOp } from './weave-apply-op.js';
import { retractedIds, isWithdrawn, liveAnswers, liveAnswerFor, askKey, liveTakeUps } from '../../../live-answers.mjs';

// ── Build the open queue from board messages ─────────────────────────────────

// A handoff_ready is resolved (already closed) when a later message carries a
// Palace-Resolves-style pointer; but on the board side the durable resolver is
// git (reconcileQueue). Here we only drop handoff_ready items that have an
// explicit board-level "consumed" acknowledgement (a BROADCAST whose payload
// references the handoff id as picked-up), which is rare; git is the main path.
export function buildQueue(messages) {
  if (!Array.isArray(messages)) return [];
  const items = [];

  // A RETRACT withdraws the message its `re` names (SCHEMA — Reference §9): the
  // card that message raised leaves the list, whatever its kind, and an answer
  // it names no longer answers. Keyed by the withdrawn message's id (a
  // request's request_id is honoured too). A RETRACT is never itself withdrawn.
  // The rule is shared with every other board reader: ../../../live-answers.mjs.
  const retracted = retractedIds(messages);
  const isRetracted = (m) => isWithdrawn(m, retracted);

  // Resource requests + vector proposals are both answered by RESOURCE_GRANT
  // / RESOURCE_DENY messages that carry `re: <message_id>`. One shared map
  // covers both (the dedup is by the answered message's id); it keeps the
  // latest live answer, so an entry flag can say who answered it and when. A
  // retracted answer is no answer.
  const answers = liveAnswers(messages, { retracted }); // answered message id -> latest live answer
  const responded = new Set(answers.keys());

  // Handoff lifecycle — three states, folded from board events (mirrors
  // _ops/stigmergy/handoff-model.mjs and STIGMERGY.md § Handoff Lifecycle):
  //   CLOSED  — a handoff_closed points at it, OR a LEGACY handoff_picked_up
  //             (one with no `lifecycle: "claim"` marker) does. Legacy pickups
  //             grandfather to closed: they were start-claims for work since
  //             landed, and the old UI "clear" button minted them. Dropped here.
  //   CLAIMED — a handoff_picked_up carrying `lifecycle: "claim"` points at it
  //             and nothing has closed it. Kept visible, flagged in-flight — a
  //             claim aging with no close is how a fumble surfaces.
  //   OPEN    — neither. Available to catch.
  // A lifecycle message names its handoff two ways, both honored: payload
  // handoff_id and the top-level `re`. Done is NEVER inferred from git — only an
  // explicit close (or the migration grandfather) retires a card. A RETRACT
  // whose `re` names a handoff_ready withdraws it too (SCHEMA — Reference §9);
  // one that names a close or a claim withdraws that event, so the card falls
  // back to claimed or open.
  const closedHandoffs = new Set();
  const claimByHandoff = new Map();            // handoff_ready id -> its claim message
  for (const m of messages) {
    if (m?.type === 'RETRACT' && typeof m.re === 'string' && m.re) { closedHandoffs.add(m.re); continue; }
    const p = m?.payload;
    if (!p || (p.kind !== 'handoff_closed' && p.kind !== 'handoff_picked_up')) continue;
    if (retracted.has(m.id)) continue;         // a withdrawn close or claim moves nothing
    const refs = [];
    if (typeof p.handoff_id === 'string' && p.handoff_id) refs.push(p.handoff_id);
    if (typeof m.re === 'string' && m.re) refs.push(m.re);
    if (refs.length === 0) continue;
    const isClaim = p.kind === 'handoff_picked_up' && p.lifecycle === 'claim';
    for (const ref of refs) {
      if (isClaim) claimByHandoff.set(ref, m);
      else closedHandoffs.add(ref);            // handoff_closed OR a legacy pickup
    }
  }

  for (const m of messages) {
    if (!m || typeof m !== 'object') continue;
    if (isRetracted(m)) continue;
    const p = m.payload || {};

    // A request is keyed and answered as every reader keys it (askKey,
    // liveAnswerFor): by its request_id, else its own id, and settled by a live
    // answer naming either, so a request with no request_id still clears.
    if (m.type === 'RESOURCE_REQUEST' && !liveAnswerFor(m, answers)) {
      items.push({
        id: askKey(m),
        sourceId: m.id,
        kind: 'resource_request',
        from: m.from,
        ts: m.ts,
        board: m.board,
        sessionId: m.session_id || null,
        // Keep `summary` for legacy callers (the technical resource type).
        summary: p.resource || p.rationale || 'resource request',
        // `ask` is the human-language question the card LEADS with.
        // Prefer the explicit decision form, then subject, then a first-
        // sentence trim of the rationale, falling back to resource type.
        ask: deriveAsk(p),
        // `resourceType` is the technical label (e.g. "sensory_audition_gate")
        // -- demoted to dim metadata in the card.
        resourceType: typeof p.resource === 'string' ? p.resource : null,
        rationale: typeof p.rationale === 'string' ? p.rationale : null,
        recommendation: typeof p.steward_recommendation === 'string' ? p.steward_recommendation : null,
        // Asker-designed a/b/c options (already normalized upstream).
        options: Array.isArray(p.options) ? p.options : null,
        entry: typeof p.entry === 'string' ? p.entry : null,
        stale_if: 'a RESOURCE_GRANT or RESOURCE_DENY answers this request',
        pointer: { type: 'board', target: 'TRICKSTER' },
        resolved: { done: false, reason: null, commit: null },
        blocking: p.blocking === true,
        health: m.health || null,
        raw: m,
      });
      continue;
    }

    if (p.kind === 'vector_proposal' && !responded.has(m.id)) {
      const proposalType = typeof p.proposal_type === 'string' ? p.proposal_type : 'unknown';
      const source = typeof p.source_entry === 'string' ? p.source_entry : null;
      const target = typeof p.target_entry === 'string' ? p.target_entry : null;
      const proposed = typeof p.proposed_change === 'string' ? p.proposed_change : null;
      // The card LEADS with proposed_change; if absent, synthesize a
      // human-language ask from the proposal_type + source/target.
      const ask = proposed || synthesizeProposalAsk(proposalType, source, target);
      items.push({
        id: m.id,
        sourceId: m.id,
        kind: 'vector_proposal',
        from: m.from,
        ts: m.ts,
        board: m.board,
        sessionId: m.session_id || null,
        proposal_type: proposalType,
        source_entry: source,
        target_entry: target,
        // `entry` aliases source_entry so reconcileQueue's entry-touch path
        // closes the proposal when the source entry is committed.
        entry: source,
        ask,
        summary: ask,
        rationale: typeof p.rationale === 'string' ? p.rationale : null,
        evidence: p.evidence ?? null,
        // A structured, mechanically-applicable change (set-vector, ...) the
        // executor can run on "grant & apply", or null when the proposal is
        // prose-only (manual grant, as before). Single source of truth for the
        // op shape lives in weave-apply-op.js — the server validates identically.
        apply: normalizeApplyOp(p.apply),
        // No grant/deny yet -- by the same logic as resource_request: a
        // committed edit to the source entry would coarsely close it, but
        // the canonical resolution is a RESOURCE_GRANT/DENY referencing
        // this message id. The reconciler covers the entry-touch path.
        stale_if: typeof p.stale_if === 'string' && p.stale_if !== ''
          ? p.stale_if
          : (source
              ? `a RESOURCE_GRANT/DENY answers this proposal, or a commit touches ${source}`
              : 'a RESOURCE_GRANT or RESOURCE_DENY answers this proposal'),
        pointer: source ? { type: 'entry', target: source } : { type: 'board', target: m.board },
        resolved: { done: false, reason: null, commit: null },
        blocking: p.blocking === true,
        health: m.health || null,
        raw: m,
      });
      continue;
    }

    // A GRANT/DENY never retires a weave flag. A propagate flag is a decision
    // Loudon already made, so an answer means nothing to it (Weave Ceremony
    // Step 0c). An entry flag Loudon granted or denied stays, marked `answered`:
    // the Weave still has to carry it out and the linter still counts it, so a
    // grant must never look like done. A trailer or a Declined line greys it.
    if (p.kind === 'weave_flag') {
      // source_entries is an array of entry titles. We expose it as `entries`
      // on the queue item so reconcileQueue's array-aware entry-touch path
      // can close the flag when a commit touches any one of them. We also
      // populate the singular `entry` with the first title for backward-
      // compat with code that reads `item.entry` (the pointer chip, etc.).
      const sourceEntries = Array.isArray(p.source_entries)
        ? p.source_entries.filter((e) => typeof e === 'string' && e.trim() !== '')
        : [];
      const flagType = typeof p.flag_type === 'string' ? p.flag_type : 'unknown';
      const targetEntry = typeof p.target_entry === 'string' ? p.target_entry : null;
      const proposedAction = typeof p.proposed_action === 'string' ? p.proposed_action : null;
      const str = (v) => (typeof v === 'string' && v.trim() !== '' ? v.trim() : null);
      const propagate = flagType === 'propagate'
        ? {
            decision: str(p.decision),
            scope: str(p.scope),
            check: str(p.check),
            rhythm: p.rhythm === 'by-touch' ? 'by-touch' : 'sweep',
            pattern: str(p.pattern),
            paths: Array.isArray(p.paths) ? p.paths.filter((x) => typeof x === 'string') : null,
          }
        : null;
      const ask = proposedAction || synthesizeFlagAsk(flagType, sourceEntries, targetEntry, propagate);
      const primary = sourceEntries[0] || null;
      items.push({
        id: m.id,
        sourceId: m.id,
        kind: 'weave_flag',
        from: m.from,
        ts: m.ts,
        board: m.board,
        sessionId: m.session_id || null,
        flag_type: flagType,
        source_deposit_id: typeof p.source_deposit_id === 'string' ? p.source_deposit_id : null,
        source_entries: sourceEntries,
        target_entry: targetEntry,
        ask,
        summary: propagate?.decision || ask,
        rationale: typeof p.rationale === 'string' ? p.rationale : null,
        propagate,
        // `entry` aliases the primary source entry; `entries` carries the full
        // set for reconcileQueue's array-aware entry-touch matching.
        entry: primary,
        entries: sourceEntries,
        // An applicable change, if the flag carries one (same op shape as a
        // vector_proposal); null for the common prose-only flag.
        apply: normalizeApplyOp(p.apply),
        stale_if: typeof p.stale_if === 'string' && p.stale_if !== ''
          ? p.stale_if
          : propagate
            ? `a commit carries Palace-Resolves: ${m.id} once the check is clean`
            : (sourceEntries.length > 0
                ? `a commit touches any of [${sourceEntries.join(', ')}], or a commit carries Palace-Resolves: ${m.id} or a decline line for it`
                : `a commit carries Palace-Resolves: ${m.id} or a decline line for it`),
        // A propagate flag points at its decision's home; it still names no
        // `entry`, so no touch to that page can close it.
        pointer: primary ? { type: 'entry', target: primary }
          : (propagate && targetEntry ? { type: 'entry', target: targetEntry } : { type: 'board', target: m.board }),
        carried: null,
        // Loudon's live answer to an entry flag, or null: granted or denied, and
        // waiting on the commit that carries it out. Never set on a propagate flag.
        answered: !propagate && answers.has(m.id) ? answerOf(answers.get(m.id)) : null,
        resolved: { done: false, reason: null, commit: null },
        blocking: p.blocking === true,
        health: m.health || null,
        raw: m,
      });
      continue;
    }

    if (p.kind === 'stigmergy_todo' && !responded.has(m.id)) {
      // A STIGMERGY-dev to-do captured by the Companion (Stage 1). Unlike a
      // weave_flag it names no palace entry — it is feedback about the terminal
      // itself — so it does not auto-close on an entry touch; it is retired by a
      // RESOURCE_GRANT/DENY answering it, or (Stage 3) a commit carrying
      // `Palace-Resolves: <id>`.
      const title = typeof p.title === 'string' && p.title.trim() ? p.title.trim() : 'untitled feedback';
      items.push({
        id: m.id,
        sourceId: m.id,
        kind: 'stigmergy_todo',
        from: m.from,
        ts: m.ts,
        board: m.board,
        sessionId: m.session_id || null,
        ask: title,
        summary: title,
        rationale: typeof p.detail === 'string' && p.detail.trim() ? p.detail.trim() : null,
        area: typeof p.area === 'string' ? p.area : 'general',
        severity: typeof p.severity === 'string' ? p.severity : 'minor',
        stale_if: typeof p.stale_if === 'string' && p.stale_if !== ''
          ? p.stale_if
          : `a RESOURCE_GRANT/DENY answers this, or a commit carries Palace-Resolves: ${m.id}`,
        pointer: { type: 'board', target: m.board },
        resolved: { done: false, reason: null, commit: null },
        blocking: false,
        health: m.health || null,
        raw: m,
      });
      continue;
    }

    if (p.kind === 'handoff_ready' && !closedHandoffs.has(m.id)) {
      const entry = typeof p.entry === 'string' ? p.entry : null;
      const str = (v) => (typeof v === 'string' && v.trim() !== '' ? v.trim() : null);
      // `move` is the in-flight move (the state description), `invocation` is
      // how the catcher picks it up (the immediate next step), and
      // `receiving_surface` names where the baton is meant to land. All three
      // are already on the board convention (Baton Ceremony § Announcing the
      // Baton on the Board) — surfaced here so the card is pick-up-able without
      // opening the file. Older announcements predate the convention and carry
      // only `summary`; the card falls back to it.
      const move = str(p.move);
      const invocation = str(p.invocation);
      const receivingSurface = str(p.receiving_surface);
      // Lifecycle state: OPEN unless a claim points at it (CLOSED handoffs were
      // already dropped by the closedHandoffs gate above). A CLAIMED card stays
      // in the queue, flagged in-flight, until an explicit close retires it.
      const claim = claimByHandoff.get(m.id) || null;
      const state = claim ? 'claimed' : 'open';
      items.push({
        id: m.id,
        sourceId: m.id,
        kind: 'handoff_ready',
        state,
        // Who claimed it and when (for the CLAIMED badge); null when open.
        claimedBy: claim ? (claim.from || null) : null,
        claimedAt: claim ? (claim.ts || null) : null,
        from: m.from,
        ts: m.ts,
        board: m.board,
        summary: p.summary || (entry ? `handoff ready: ${entry}` : 'handoff ready'),
        // The card LEADS with the move; undefined (not null) when absent so a
        // move-less baton keeps leading with `summary` (see QueueItem HERO 2).
        ask: move || undefined,
        move,
        invocation,
        receiving_surface: receivingSurface,
        entry,
        // The worktree coordinate the baton lives in (Baton Ceremony §
        // Announcing the Baton on the Board). Carried through so the launch
        // prompt can send the catcher into the right worktree, not the root.
        worktree: (p.worktree && typeof p.worktree === 'object') ? p.worktree : null,
        handoff_path: typeof p.handoff_path === 'string' ? p.handoff_path : null,
        // A handoff closes by an explicit board event, never by a git guess —
        // so its stale_if names the lifecycle close, not a commit condition.
        stale_if: 'a handoff_closed (or grandfathered legacy pickup) retires it — done is never inferred from git',
        pointer: entry ? { type: 'entry', target: entry } : { type: 'board', target: m.board },
        resolved: { done: false, reason: null, commit: null },
        blocking: false,
        health: m.health || null,
        raw: m,
      });
      continue;
    }
  }

  // Loudon's rich-face notes, one card per page and round (buildReviewCards).
  // A retracted send leaves its round.
  // A note a session has taken up (a live `answer_taken`, live-answers.mjs) is closed too.
  items.push(...buildReviewCards(messages.filter((m) => !(m && typeof m === 'object' && isRetracted(m))), responded, new Set(liveTakeUps(messages, { retracted }).keys())));

  return rankQueue(items);
}

// The answer a card shows: { type: 'grant' | 'deny', by, id, ts, option }.
function answerOf(a) {
  const p = a.payload || {};
  return {
    type: a.type === 'RESOURCE_DENY' ? 'deny' : 'grant',
    by: a.from || null,
    id: a.id || null,
    ts: a.ts || null,
    option: (typeof p.option_label === 'string' && p.option_label) || (typeof p.option_id === 'string' && p.option_id) || null,
  };
}

// ── Rich-face review notes: one card per page and round ──────────────────────
//
// The review dock keeps its notes in the browser's localStorage, keyed by the
// page's origin and its ?entry= string, and sends every note in that store each
// time. So a send is not the whole round: another browser, another origin
// (localhost vs 127.0.0.1) or another spelling of the page keeps another store.
// And because the dock never clears after a send, the next send repeats notes
// already answered. One card per page and round answers both:
//   - a RESOURCE_GRANT/DENY on any send answers it and every send of the round
//     at or before it (by ts, board order on a tie) -- the card it was given on
//     showed all of them;
//   - a live `answer_taken` REPLY on a send (a session acted on it and cites its
//     commit, or says why nothing changed) closes that one send; a RETRACT of the
//     take-up reopens it;
//   - the card gathers the notes of the sends after that, newest send winning
//     a section, and leaves out any note whose section and words an answered
//     send already carried;
//   - it leads with the newest of those sends (its id is what the deck answers)
//     and names every send it gathered in `sources`.
// A round whose new sends add nothing new raises no card. Pages match without
// regard to case. A human_eval that names no page (a loudon-eval rating sheet,
// read back by the session that asked for it) or carries no words stays off.
function buildReviewCards(messages, responded, taken = new Set()) {
  const rounds = new Map();                    // page+round key -> [{ m, review, epoch, order }]
  messages.forEach((m, order) => {
    if (m?.payload?.kind !== 'human_eval') return;
    const review = readReview(m.payload);
    if (!review) return;
    if (!rounds.has(review.key)) rounds.set(review.key, []);
    rounds.get(review.key).push({ m, review, epoch: tsToEpoch(m.ts), order });
  });

  const byTime = (a, b) => (Number.isFinite(a.epoch) && Number.isFinite(b.epoch) && a.epoch !== b.epoch
    ? a.epoch - b.epoch
    : a.order - b.order);
  const noteKey = (n) => `${n.section ?? ''}\u0000${n.note}`;

  const cards = [];
  for (const sends of rounds.values()) {
    sends.sort(byTime);
    let answeredUpTo = -1;
    sends.forEach((s, i) => { if (responded.has(s.m.id)) answeredUpTo = i; });
    const answered = new Set();
    for (const s of sends.slice(0, answeredUpTo + 1)) for (const n of s.review.notes) answered.add(noteKey(n));
    // A take-up closes the one send it names, and no other: a session acts on one
    // answer at a time, where his grant on the card answered everything it showed.
    const open = sends.slice(answeredUpTo + 1).filter((s) => !taken.has(s.m.id));
    if (open.length === 0) continue;

    const bySection = new Map();               // section (null = the page) -> note; first-seen order
    for (const s of open) {
      for (const n of s.review.notes) {
        if (!answered.has(noteKey(n))) bySection.set(n.section, n);
      }
    }
    if (bySection.size === 0) continue;
    const notes = [...bySection.values()].sort((a, b) => (a.section === null ? -1 : 0) - (b.section === null ? -1 : 0));

    const newest = open[open.length - 1];
    const { m } = newest;
    const { entry, round } = newest.review;
    // A note from the rich face's review dock is a note on the page's rich face. Anything else
    // that names a page — Loudon's answers to a rough, sent through the answers server
    // (_ops/loudon-eval/) — is a note on the page itself, and says which page it was sent from.
    const viaRichFace = newest.review.via === 'rich-face';
    const sentFrom = [...new Set(open.map((s) => s.review.url).filter(Boolean).map((u) => u.split('/').pop()))];
    const where = viaRichFace ? `on the rich face of [[${entry}]]` : `on [[${entry}]]`;
    const from = viaRichFace || sentFrom.length === 0 ? ''
      : `, sent from ${sentFrom.at(-1)}${sentFrom.length > 1 ? ` and ${sentFrom.length - 1} other page${sentFrom.length > 2 ? 's' : ''}` : ''}`;
    const ask = `act on ${notes.length} review note${notes.length === 1 ? '' : 's'} ${where}${from}`
      + (round ? ` (round ${round})` : '');
    cards.push({
      id: m.id,
      sourceId: m.id,
      kind: 'human_eval',
      from: m.from,
      ts: m.ts,
      board: m.board,
      sessionId: m.session_id || null,
      task: typeof m.payload.task === 'string' ? m.payload.task : null,
      // Every send this card gathered, oldest first; answering the card (re: id)
      // answers all of them.
      sources: open.map((s) => s.m.id),
      entry,
      // `entries` for reconcileQueue's array-aware entry-touch path, as weave_flag.
      entries: [entry],
      round,
      notes,
      // 'rich-face' (the review dock) or 'page' (any other poster that names the page).
      via: viaRichFace ? 'rich-face' : 'page',
      ask,
      summary: ask,
      // The notes themselves, one to a line, for the card's [+] show context.
      rationale: notes.map((n) => `${n.section ?? 'The whole page'}: ${n.note}`).join('\n'),
      stale_if: `a commit touches ${entry}, or a RESOURCE_GRANT/DENY answers this note`,
      pointer: { type: 'entry', target: entry },
      resolved: { done: false, reason: null, commit: null },
      blocking: false,
      health: m.health || null,
      raw: m,
    });
  }
  return cards;
}

// Ranking: blocking first, then newest-first (chronological, tz-safe).
export function rankQueue(items) {
  return [...items].sort((a, b) => {
    if (a.blocking !== b.blocking) return a.blocking ? -1 : 1;
    return tsCompare(b.ts, a.ts);
  });
}

// Read a human_eval payload as a review of one page: { entry, round, notes, key, via, url },
// or null when it names no page or holds no words. The page is payload.entry when
// a poster names it outright, else the rich face's task, `rich-face:<page>:round-<n>`
// (rich.html collectNotes) — greedy, so a title with a colon stays whole. Notes are
// the page note first (section null), then each section's, in the order sent.
// `via` is 'rich-face' exactly when the task is the dock's, the one shape only the
// dock sends; anything else is 'page'. `url` is the page it was sent from, when the
// poster says (the answers server's payload.url), else null.
const RICH_FACE_TASK = /^rich-face:(.+):round-(\d+)$/;
export function readReview(p) {
  if (!p || typeof p !== 'object') return null;
  const str = (v) => (typeof v === 'string' && v.trim() !== '' ? v.trim() : null);
  const task = typeof p.task === 'string' ? p.task.match(RICH_FACE_TASK) : null;
  const entry = str(p.entry) || (task ? str(task[1]) : null);
  if (!entry) return null;
  const overall = p.overall && typeof p.overall === 'object' ? p.overall : {};
  const n = task ? Number(task[2]) : Number(overall.round);
  const round = Number.isInteger(n) && n > 0 ? n : null;
  const notes = [];
  const pageNote = str(overall.note);
  // A dock note's page note is on the whole page (section null), and the newest send wins it.
  // Another poster's page note stands under its task (the answers server: which ask on the
  // page), so answers from two roughs on one page both stay on the card, and a re-send of the
  // same rough replaces its own.
  if (pageNote) notes.push({ section: task ? null : (str(p.task) || null), note: pageNote });
  if (p.groups && typeof p.groups === 'object' && !Array.isArray(p.groups)) {
    for (const [section, g] of Object.entries(p.groups)) {
      const note = g && typeof g === 'object' ? str(g.note) : str(g);
      if (note) notes.push({ section, note });
    }
  }
  if (notes.length === 0) return null;
  const via = task ? 'rich-face' : 'page';
  const url = !task ? str(p.url) : null;
  return { entry, round, notes, via, url, key: `${entry.toLowerCase()}\u0000${round ?? ''}\u0000${via}` };
}

// ── Git reconciliation: close items whose stale_if git-condition is met ───────
//
// `commits` is the LOG shape from /api/log: each { shortHash, date, entries:
// [...], resolves: [...] }. An item resolves when:
//   (1) a commit carries Palace-Resolves: <item.id>           (explicit), OR
//   (2) the item names an entry and a commit touched that entry
//       with a commit date AFTER the item's ts                (stale_if).
// Returns a NEW item array; never mutates inputs. Resolution is advisory:
// the item greys with "looks done -- clear it?", it is not silently removed
// (the human confirms, per the spec).
export function reconcileQueue(items, commits) {
  if (!Array.isArray(items)) return [];
  const cs = Array.isArray(commits) ? commits : [];

  return items.map((item) => {
    if (item.resolved?.done) return item;

    // Handoffs never git-reconcile — they close by an explicit board event
    // (handoff_closed), folded in buildQueue. Inferring "done" from a commit
    // touching the entry is the exact bug the three-state lifecycle removed
    // (STIGMERGY.md § Handoff Lifecycle): entry files are high-traffic, so a
    // commit touch does not mean this baton's move landed.
    if (item.kind === 'handoff_ready') return item;

    // (1) explicit Palace-Resolves pointer.
    const byResolve = cs.find((c) => Array.isArray(c.resolves) && c.resolves.includes(item.id));
    if (byResolve) {
      return {
        ...item,
        resolved: { done: true, reason: `resolved by commit ${byResolve.shortHash}`, commit: byResolve.shortHash },
      };
    }

    // (2) stale_if: a commit touched the item's entry after it was posted.
    // Items with `entries: [string]` (e.g. weave_flag) close when a commit
    // touches ANY of those titles; singular `entry` is also honored.
    const watchEntries = (Array.isArray(item.entries) && item.entries.length > 0)
      ? item.entries
      : (item.entry ? [item.entry] : []);
    if (watchEntries.length > 0) {
      const itemEpoch = tsToEpoch(item.ts);
      const watchLower = watchEntries.map((e) => e.toLowerCase());
      let matchedEntry = null;
      const touch = cs.find((c) => {
        if (!Array.isArray(c.entries)) return false;
        const hit = c.entries.find((e) => watchLower.includes(e.toLowerCase()));
        if (!hit) return false;
        const cEpoch = tsToEpoch(c.date);
        if (!(Number.isFinite(cEpoch) && Number.isFinite(itemEpoch) && cEpoch > itemEpoch)) {
          return false;
        }
        // Preserve the canonical-cased title from the watch list for the reason string.
        matchedEntry = watchEntries.find((w) => w.toLowerCase() === hit.toLowerCase()) || hit;
        return true;
      });
      if (touch) {
        return {
          ...item,
          resolved: {
            done: true,
            reason: `a commit (${touch.shortHash}) touched ${matchedEntry} after this was posted`,
            commit: touch.shortHash,
          },
        };
      }
    }

    return item;
  });
}

// The weave flags' own close rules, the ones `_ops/swarm/lint-weave-flags.py`
// gates the Weave with (Weave Ceremony Step 0c), and nothing else:
//   - a commit carrying `Palace-Resolves: <id>` closes any weave flag;
//   - a `Declined flag <id>: <reason>` line closes an entry flag, never a
//     propagate flag (only Loudon retires one, by a trailer on his word);
//   - a `Carried flag <id>: <how far>` line marks a propagate flag a weave
//     carried but did not finish: it stays open, with the latest note shown.
// No touch path: a commit touching a flag's entry proves nothing (the guess
// that switched reconcileQueue off in the QUEUE deck). Items of other kinds
// pass through untouched. Returns a NEW array; resolution stays advisory (the
// card greys with "looks done", and the human clears it).
const flagNames = (id) => [id, `msg-${id}`];
const flagLineFor = (list, id) => (Array.isArray(list) ? list.find((d) => flagNames(id).includes(d.id)) : null);

// The commit that closes a weave flag, by the first two rules above: a
// Palace-Resolves trailer naming it closes any flag, a Declined line closes an
// entry flag. Returns { commit, reason } or null. An answer on the board, live
// or retracted, plays no part: a commit that closed a flag still closes it.
function weaveFlagClose(id, isPropagate, cs) {
  const byResolve = cs.find((c) => Array.isArray(c.resolves)
    && c.resolves.some((r) => String(r).split(/[\s,]+/).includes(id)));
  if (byResolve) return { commit: byResolve.shortHash, reason: `resolved by commit ${byResolve.shortHash}` };
  if (isPropagate) return null;
  for (const c of cs) {
    const d = flagLineFor(c.declined, id);
    if (d) return { commit: c.shortHash, reason: `declined in commit ${c.shortHash}${d.note ? `: ${d.note}` : ''}` };
  }
  return null;
}

export function reconcileWeaveFlags(items, commits) {
  if (!Array.isArray(items)) return [];
  const cs = Array.isArray(commits) ? commits : [];
  return items.map((item) => {
    if (item?.kind !== 'weave_flag' || item.resolved?.done) return item;
    const isPropagate = item.flag_type === 'propagate';
    const closed = weaveFlagClose(item.id, isPropagate, cs);
    if (closed) return { ...item, resolved: { done: true, reason: closed.reason, commit: closed.commit } };
    if (!isPropagate) return item;
    // Commits arrive newest first, so the first Carried line is the latest.
    for (const c of cs) {
      const d = flagLineFor(c.carried, item.id);
      if (d) return { ...item, carried: { commit: c.shortHash, date: c.date ?? null, note: d.note } };
    }
    return item;
  });
}

// Convenience: split a reconciled list into open vs resolved, preserving rank.
export function partitionQueue(items) {
  const open = [];
  const resolved = [];
  for (const it of items ?? []) {
    (it.resolved?.done ? resolved : open).push(it);
  }
  return { open, resolved };
}

// Per-board lane counts (the six boards become lanes/filters, not tabs).
export function laneCounts(items) {
  const out = new Map();
  for (const it of items ?? []) {
    const b = it.board || 'GENERAL';
    out.set(b, (out.get(b) ?? 0) + 1);
  }
  return out;
}

// Derive a human-language "ask" from a request payload. Preference order:
//   1. decision_topic / decision_needed -- the asker's explicit question
//   2. subject                          -- a short one-liner
//   3. first sentence of rationale      -- trimmed at the first period or 200 chars
//   4. the technical resource type      -- absolute fallback
// Returns a non-empty string or null.
export function deriveAsk(payload) {
  if (!payload || typeof payload !== 'object') return null;
  const pick = (v) => (typeof v === 'string' && v.trim() !== '' ? v.trim() : null);
  const fromExplicit = pick(payload.decision_topic)
    || pick(payload.decision_needed)
    || pick(payload.subject);
  if (fromExplicit) return fromExplicit;
  const rationale = pick(payload.rationale);
  if (rationale) {
    // Trim to first sentence (period followed by space or end), cap at 200.
    const match = rationale.match(/^(.+?[.?!])(\s|$)/);
    const head = match ? match[1] : rationale;
    return head.length > 200 ? `${head.slice(0, 197)}...` : head;
  }
  return pick(payload.resource);
}

// Synthesize a human-language ask from a vector_proposal's structured
// fields when the proposer didn't supply a `proposed_change` string.
export function synthesizeProposalAsk(proposalType, source, target) {
  const s = source ? `[[${source.replace(/\.md$/, '')}]]` : 'an entry';
  const t = target ? `[[${target.replace(/\.md$/, '')}]]` : 'another entry';
  switch (proposalType) {
    case 'promote_unsung':
      return `promote the body wikilink ${s} → ${t} to a typed link`;
    case 'promote_hub':
      return `promote ${s} to a hub (it has crossed the inbound-link threshold)`;
    case 'new_typed_link':
      return `add a typed link ${s} → ${t}`;
    case 'label_enrichment':
      return `add a resonant link label to a link from ${s}`;
    case 'stage_transition':
      return `propose a stage transition for ${s}`;
    case 'vector_tuning':
      return `propose a forward-vector revision for ${s}`;
    default:
      return `Weave proposal on ${s}`;
  }
}

// Synthesize a human-language ask from a weave_flag's structured fields
// when the author didn't supply a `proposed_action` string. The flag_type
// enum is open; renderer falls back to "Weave flag" for unknown types.
export function synthesizeFlagAsk(flagType, sourceEntries, targetEntry, propagate = null) {
  const srcs = Array.isArray(sourceEntries) ? sourceEntries.filter(Boolean) : [];
  const wikilink = (s) => `[[${String(s).replace(/\.md$/, '')}]]`;
  const srcList = srcs.length > 0
    ? srcs.map(wikilink).join(srcs.length === 2 ? ' and ' : ', ')
    : 'an entry';
  const tgt = targetEntry ? wikilink(targetEntry) : null;
  switch (flagType) {
    case 'backlink_audit':
      return tgt
        ? `audit backlinks: add inbound links from ${srcList} pointing at ${tgt}`
        : `audit backlinks across ${srcList}`;
    case 'missing_connection_audit':
      return `audit ${srcList} for missing connections`;
    case 'section_expansion':
      return `expand a section in ${srcList}`;
    case 'hub_candidate':
      return `evaluate ${srcList} as a hub candidate`;
    case 'mirror_link_sweep':
      return `sweep ${srcList} for mirror / same-object links`;
    case 'standard_reference':
      return tgt
        ? `reference ${tgt} as a standard from ${srcList}`
        : `reference ${srcList} as a standard`;
    case 'propagate': {
      const what = propagate?.decision ? `"${propagate.decision}"` : 'a decision';
      const where = propagate?.scope || 'every page it reaches';
      return `carry ${what}${tgt ? ` (home ${tgt})` : ''} to ${where}`;
    }
    default:
      return `Weave flag on ${srcList}`;
  }
}

// Compact age of an item from its ts — a readout on EVERY card, not just
// batons: "just now" / "5m" / "3h" / "6d" / "2w" / "4mo" / "1y". `stale` flags
// an item that has sat open long enough to deserve skepticism (>= 3 days) — the
// passive backstop now that git auto-resolution is off. nowMs is injectable for
// tests; it defaults to Date.now() (fine in app runtime; never called from a
// workflow script). Returns { label, ms, stale }; label is null for a bad ts.
export const STALE_AGE_MS = 3 * 24 * 60 * 60 * 1000;
export function cardAge(ts, nowMs) {
  const then = tsToEpoch(ts);
  if (!Number.isFinite(then)) return { label: null, ms: null, stale: false };
  const now = Number.isFinite(nowMs) ? nowMs : Date.now();
  const ms = Math.max(0, now - then);
  const s = Math.floor(ms / 1000);
  let label;
  if (s < 60) label = 'just now';
  else {
    const m = Math.floor(s / 60);
    if (m < 60) label = `${m}m`;
    else {
      const h = Math.floor(m / 60);
      if (h < 24) label = `${h}h`;
      else {
        const d = Math.floor(h / 24);
        if (d < 7) label = `${d}d`;
        else if (d < 30) label = `${Math.floor(d / 7)}w`;
        else if (d < 365) label = `${Math.floor(d / 30)}mo`;
        else label = `${Math.floor(d / 365)}y`;
      }
    }
  }
  return { label, ms, stale: ms >= STALE_AGE_MS };
}

// A short human vantage string: "announced HH:MM:SSZ, from X".
export function vantage(item) {
  const ts = typeof item?.ts === 'string' ? item.ts : '';
  const m = ts.match(/T(\d{2}:\d{2}:\d{2})(?:\.\d+)?(Z|[+-]\d{2}:\d{2})?/);
  const when = m ? `${m[1]}${m[2] || ''}` : (ts || 'unknown time');
  return `announced ${when}, from ${item?.from ?? '?'}`;
}
