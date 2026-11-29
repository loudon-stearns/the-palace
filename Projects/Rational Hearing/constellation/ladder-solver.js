/* ---------- ladder: the handout's zigzag, partials 1,2,3,4,5,6,8,9,15,16 (constellation study, 2026-11-29) ---------- */
/* One layout config (LCFG, set per version) and one solver. Lines stop at each numeral's own box, not a fixed radius.
   Each interval chip slides along its line to the spot with the most clear space around it; each note letter tries
   eight spots around its numeral and takes the clearest. Sizes are read from Projector mode, and the ladder rebuilds
   when it toggles, because the chips are sized in script (tuning item 2). */
const COL=LCFG.col;
const NODES=LCFG.nodes;
const NPOS={}; NODES.forEach(d=>NPOS[d.n]=d);
const EDGES=[[1,2,'0'],[2,3,'P5'],[3,4,'P4'],[3,5,'M6'],[4,5,'M3'],[5,6,'-3'],[5,8,'-6'],[8,9,'M2'],[8,15,'M7'],[9,16,'-7'],[15,16,'-2']];
const ladder=$('ladder');
const edgeEls=[], nodeEls={};
const CW=0.6, CAP=0.73;
function sizes(){ const p=document.documentElement.getAttribute('data-present')==='on'; return p?LCFG.sizes.present:LCFG.sizes.normal; }
function segRectDist(x1,y1,x2,y2,r){
  // 0 if the segment crosses the rect, else the shortest gap between them
  const inside=(x,y)=>x>=r.x&&x<=r.x+r.w&&y>=r.y&&y<=r.y+r.h;
  if(inside(x1,y1)||inside(x2,y2)) return 0;
  const P=[[r.x,r.y],[r.x+r.w,r.y],[r.x+r.w,r.y+r.h],[r.x,r.y+r.h]];
  const cross=(ax,ay,bx,by,cx,cy,dx,dy)=>{ const d=(bx-ax)*(dy-cy)-(by-ay)*(dx-cx); if(!d) return false; const u=((cx-ax)*(dy-cy)-(cy-ay)*(dx-cx))/d, v=((cx-ax)*(by-ay)-(cy-ay)*(bx-ax))/d; return u>=0&&u<=1&&v>=0&&v<=1; };
  for(let i=0;i<4;i++){ const [a,b]=P[i],[c,d]=P[(i+1)%4]; if(cross(x1,y1,x2,y2,a,b,c,d)) return 0; }
  const ps=(px,py)=>{ const dx=x2-x1, dy=y2-y1, L=dx*dx+dy*dy, t=Math.max(0,Math.min(1,((px-x1)*dx+(py-y1)*dy)/L)); return Math.hypot(px-x1-t*dx, py-y1-t*dy); };
  const pr=(px,py)=>Math.hypot(Math.max(r.x-px,0,px-r.x-r.w), Math.max(r.y-py,0,py-r.y-r.h));
  return Math.min(...P.map(([a,b])=>ps(a,b)), pr(x1,y1), pr(x2,y2));
}
function rectRectDist(a,b){ return Math.hypot(Math.max(b.x-a.x-a.w,0,a.x-b.x-b.w), Math.max(b.y-a.y-a.h,0,a.y-b.y-b.h)); }
function numBox(d,S,pad){ if(LCFG.disc){ const R=LCFG.disc.r+pad; return {x:d.x-R,y:d.y+LCFG.disc.dy-R,w:2*R,h:2*R}; } const hw=S.num*CW*String(d.n).length/2+pad, hh=S.num*CAP/2+pad; return {x:d.x-hw,y:d.y-hh,w:2*hw,h:2*hh}; }
function trimTo(A,B,S){ // where the line from A's centre leaves A's padded numeral box (or its disc)
  if(LCFG.disc){ const dy=LCFG.disc.dy, dx=B.x-A.x, dd=B.y-A.y, L=Math.hypot(dx,dd), R=LCFG.disc.r+LCFG.gap; return [A.x+dx/L*R, A.y+dy+dd/L*R]; }
  const r=numBox(A,S,LCFG.gap), dx=B.x-A.x, dy=B.y-A.y; const tx=dx?(r.w/2)/Math.abs(dx):1e9, ty=dy?(r.h/2)/Math.abs(dy):1e9, t=Math.min(tx,ty);
  return [A.x+dx*t, A.y+dy*t];
}
function buildLadder(){
  const S=sizes();
  ladder.innerHTML=''; edgeEls.length=0; for(const k in nodeEls) delete nodeEls[k];
  ladder.setAttribute('viewBox', LCFG.viewBox);
  const gG=el('g',{class:'guides','aria-hidden':'true'},ladder), gE=el('g',{},ladder), gN=el('g',{},ladder);
  /* column guides and heads: the primes */
  const [,,VW,VH]=LCFG.viewBox.split(' ').map(Number);
  Object.entries(COL).forEach(([p,x])=>{
    if(LCFG.guides) el('line',{x1:x,y1:LCFG.headY+8,x2:x,y2:VH-6,stroke:'var(--rule)','stroke-dasharray':'2 6','stroke-width':1},gG);
    const t=el('text',{x, y:LCFG.headY, 'text-anchor':'middle', 'font-family':'var(--font-mono)', 'font-size':S.head, 'font-weight':500, 'letter-spacing':'0.12em', fill:'var(--ink-2)'},gG); t.textContent='×'+p;
  });
  const segs=EDGES.map(([a,b,lab])=>{ const A=NPOS[a],B=NPOS[b], [x1,y1]=trimTo(A,B,S), [x2,y2]=trimTo(B,A,S); return {a,b,lab,x1,y1,x2,y2}; });
  const nums=NODES.map(d=>numBox(d,S,LCFG.disc?0:5));
  const chips=[];
  const chipH=S.edge+10;
  // place the most crowded chips first: those whose line passes nearest other things
  const order=segs.map((s,i)=>i);
  order.forEach(i=>{
    const s=segs[i], w=s.lab.length*S.edge*CW+14;
    let best=null;
    for(let k=0;k<=40;k++){
      const t=LCFG.tMin+(LCFG.tMax-LCFG.tMin)*k/40, mx=s.x1+(s.x2-s.x1)*t, my=s.y1+(s.y2-s.y1)*t;
      const r={x:mx-w/2,y:my-chipH/2,w,h:chipH};
      let c=1e9;
      segs.forEach((o,j)=>{ if(j!==i) c=Math.min(c, segRectDist(o.x1,o.y1,o.x2,o.y2,r)); });
      nums.forEach(nb=>c=Math.min(c, rectRectDist(r,nb)));
      chips.forEach(cb=>c=Math.min(c, rectRectDist(r,cb.r)));
      const score=Math.min(c,LCFG.enough)-Math.abs(t-0.5)*LCFG.centrePull; // clear enough, then as central as possible
      if(!best||score>best.score) best={score,mx,my,r,c};
    }
    chips[i]=best;
  });
  segs.forEach((s,i)=>{
    const {mx,my,r}=chips[i], cls=BY_SHORT[s.lab][4];
    const g=el('g',{class:'edge hit c-'+cls, tabindex:'0', role:'button', 'aria-label':'Hear '+BY_SHORT[s.lab][1]+', partials '+s.b+' and '+s.a},gE);
    el('line',{x1:s.x1, y1:s.y1, x2:s.x2, y2:s.y2, stroke:'currentColor'},g);
    el('rect',{class:'focus', x:r.x-5, y:r.y-5, width:r.w+10, height:r.h+10, fill:'none', stroke:'var(--ink)', 'stroke-dasharray':'3 3'},g);
    el('rect',{class:'chip', x:r.x, y:r.y, width:r.w, height:r.h},g);
    const tx=el('text',{x:mx, y:my+S.edge*CAP/2, 'text-anchor':'middle', 'font-size':S.edge},g); tx.textContent=s.lab;
    g.addEventListener('click',()=>{ stopClimb(); active=new Set([s.a,s.b]); render(); });
    edgeEls.push({g,a:s.a,b:s.b,lab:s.lab,my});
  });
  buildBrackets(gE,S);
  /* note letters: eight spots around the numeral, the clearest wins (room kept for two characters, C# or G#) */
  const placedLet=[];
  NODES.forEach(d=>{
    const g=el('g',{class:'node hit', tabindex:'0', role:'button'},gN);
    const nb=numBox(d,S,0);
    if(LCFG.disc){ el('circle',{class:'disc', cx:d.x, cy:d.y+LCFG.disc.dy, r:LCFG.disc.r},g); }
    el('circle',{cx:d.x, cy:d.y, r:Math.max(30,nb.w/2+6), fill:'transparent'},g);
    el('circle',{class:'ring', cx:d.x, cy:d.y+(LCFG.disc?LCFG.disc.dy:0), r:LCFG.disc?LCFG.disc.r:Math.max(28,nb.w/2+6)},g);
    el('circle',{class:'focus', cx:d.x, cy:d.y, r:Math.max(33,nb.w/2+11), fill:'none', stroke:'var(--ink)', 'stroke-dasharray':'3 3'},g);
    const num=el('text',{class:'num', x:d.x, y:d.y+S.num*CAP/2, 'text-anchor':'middle', 'font-size':S.num},g); num.textContent=d.n;
    const lw=2*S.let*CW, lh=S.let*CAP, m=3;
    let spots;
    if(LCFG.letters==='below') spots=[[d.x-lw/2, LCFG.disc ? d.y+S.num*CAP/2+4 : nb.y+nb.h+m+4]]; // inside the star, under its number
    else spots=[
      [nb.x-lw-m, nb.y-lh*0.2],[nb.x-lw-m, nb.y+nb.h-lh*0.8],[nb.x+nb.w+m, nb.y+nb.h-lh*0.8],[nb.x+nb.w+m, nb.y-lh*0.2],
      [nb.x-lw-m, d.y-lh/2],[nb.x+nb.w+m, d.y-lh/2],[d.x-lw/2, nb.y+nb.h+m],[d.x-lw/2, nb.y-lh-m]];
    let best=null;
    spots.forEach(([x,y],k)=>{
      const r={x,y,w:lw,h:lh}; let c=1e9;
      segs.forEach(o=>c=Math.min(c, segRectDist(o.x1,o.y1,o.x2,o.y2,r)));
      chips.forEach(cb=>c=Math.min(c, rectRectDist(r,cb.r)));
      nums.forEach((o,j)=>{ if(NODES[j].n!==d.n) c=Math.min(c, rectRectDist(r,o)); });
      placedLet.forEach(o=>c=Math.min(c, rectRectDist(r,o)));
      const score=Math.min(c,12)-k*0.01;
      if(!best||score>best.score) best={score,r};
    });
    placedLet.push(best.r);
    const right=best.r.x>d.x;
    const let_=el('text',{class:'let', x:right?best.r.x:best.r.x+lw, y:best.r.y+lh, 'text-anchor':LCFG.letters==='below'?'middle':(right?'start':'end'), 'font-size':S.let},g);
    if(LCFG.letters==='below') let_.setAttribute('x', d.x);
    g.addEventListener('click',()=>toggle(d.n));
    nodeEls[d.n]={g,let_};
  });
  [...ladder.querySelectorAll('.hit')].forEach(h=>h.addEventListener('keydown',e=>{ if(e.key==='Enter'||e.key===' '){ e.preventDefault(); h.dispatchEvent(new Event('click')); } }));
}

/* The handout's bracket column: PERFECT, IMPERFECT, DISSONANT down the left, each short name at the height of its
   edge label, brackets joining the complementary pairs (P5-P4, M6/-3, M3/-6, M2/-7, M7/-2). Built from the edges so it
   stays true when the ladder moves. Names that would touch are nudged apart, and a short tick marks the true height. */
const BRACKETS=[
  {cls:'perfect',   names:['0','P5','P4'],         pairs:[['P5','P4','r']]},
  {cls:'imperfect', names:['M6','M3','-3','-6'],   pairs:[['M6','-3','l'],['M3','-6','r']]},
  {cls:'dissonant', names:['M2','M7','-7','-2'],   pairs:[['M2','-7','l'],['M7','-2','r']]}
];
function buildBrackets(parent,S){
  const yOf={}; edgeEls.forEach(e=>yOf[e.lab]=e.my);
  const g=el('g',{class:'brackets', 'aria-hidden':'true'},parent);
  const B=LCFG.brackets, X_WORD=B.word, X_NAME=B.name, X_L=B.l, X_R=B.r, ARM=8;
  // nudge names apart where two would touch
  const all=Object.keys(yOf).sort((a,b)=>yOf[a]-yOf[b]); const yName={}; let last=-1e9;
  all.forEach(n=>{ yName[n]=Math.max(yOf[n], last+S.bracket*1.25); last=yName[n]; });
  BRACKETS.forEach(b=>{
    const col='var(--'+b.cls+')';
    const ys=b.names.map(n=>yName[n]);
    const mid=(Math.min(...ys)+Math.max(...ys))/2;
    const w=el('text',{x:X_WORD, y:mid, 'text-anchor':'middle', 'font-family':'var(--font-mono)', 'font-size':S.bracketWord, 'font-weight':500, 'letter-spacing':'0.18em', fill:col, transform:'rotate(90 '+X_WORD+' '+mid+')'},g); w.textContent=b.cls.toUpperCase();
    b.names.forEach(n=>{ const t=el('text',{x:X_NAME, y:yName[n]+S.bracket*CAP/2, 'text-anchor':'end', 'font-family':'var(--font-mono)', 'font-size':S.bracket, 'font-weight':600, fill:col},g); t.textContent=n; });
    b.pairs.forEach(([a,c,side])=>{
      const y1=yName[a], y2=yName[c], x=side==='r'?X_R:X_L, dir=side==='r'?-1:1;
      el('path',{d:'M'+(x+dir*ARM)+' '+y1+' H'+x+' V'+y2+' H'+(x+dir*ARM), fill:'none', stroke:col, 'stroke-width':1.2},g);
    });
  });
}
