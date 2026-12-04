// append.js — atomic append to .jsonl files.
//
// Writes always end in a single newline. The validator MUST run before append:
// this module checks nothing and refuses nothing. It does one thing beyond the
// I/O: a message with a plain-object `health` is stored carrying the origin stamp
// (`health._orchestrator_metadata.posted_by`, see origin.js), written here over
// anything the message came with, so every line that reaches a board through core
// says where it really came from. The stamp goes on a copy; the caller's object
// is not touched, and anything without a `health` is written exactly as given.

import { existsSync, mkdirSync, appendFileSync, readFileSync } from 'node:fs';
import { dirname, resolve } from 'node:path';
import { stampOrigin } from './origin.js';

/**
 * Append a single message to a .jsonl file as one line. Atomic per call:
 * one fs.appendFileSync write that includes the trailing newline. For sub-
 * PIPE_BUF writes (well under 4KB on macOS/Linux), this is OS-atomic.
 *
 * Preserves final-newline invariant: if the file ends without a newline (e.g.
 * a previous writer crashed mid-line), this prepends one before the new line.
 *
 * The line written is `message` with the origin stamp (origin.js) when it has a
 * `health`; `message` itself is left as it was. Read `wrote` for what was stored.
 *
 * @param {string} path
 * @param {object} message — already-validated JS object
 * @returns {{ wrote: string, path: string }} the exact line written (without trailing newline)
 */
export function appendMessage(path, message) {
  const abs = resolve(path);
  mkdirSync(dirname(abs), { recursive: true });
  const line = JSON.stringify(stampOrigin(message));
  let prefix = '';
  if (existsSync(abs)) {
    const text = readFileSync(abs, 'utf8');
    if (text.length > 0 && !text.endsWith('\n')) {
      prefix = '\n';
    }
  }
  appendFileSync(abs, prefix + line + '\n', 'utf8');
  return { wrote: line, path: abs };
}

/**
 * Read all lines of a .jsonl file as parsed JSON objects. Skips blank lines.
 * Throws on any malformed line (with line number).
 *
 * @param {string} path
 * @returns {Array<object>}
 */
export function readJsonl(path) {
  const abs = resolve(path);
  if (!existsSync(abs)) return [];
  const text = readFileSync(abs, 'utf8');
  const lines = text.split('\n');
  const out = [];
  lines.forEach((line, idx) => {
    if (line.trim() === '') return;
    try {
      out.push(JSON.parse(line));
    } catch (e) {
      throw new Error(`malformed line ${idx + 1} in ${abs}: ${e.message}`);
    }
  });
  return out;
}
