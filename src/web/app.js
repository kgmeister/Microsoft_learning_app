"use strict";
/* Cert Quiz. Interface and quiz behaviour follow the PL-400 quiz app; subjects, resume and updates are new here.
   Data: /api/boot (subjects, saved state), /bank/<CODE>/<CODE>.json (one subject). See HANDOVER.md. */

/* ─── helpers ─────────────────────────────────────────────── */
const KEY = new URLSearchParams(location.search).get("k") || "";
const LETTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
const $ = s => document.querySelector(s);
const post = (path, body) => fetch(path, {method: "POST", headers: {"X-Key": KEY, "Content-Type": "application/json"}, body: JSON.stringify(body || {})}).then(r => r.json());
function shuffle(a){a=[...a];for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]];}return a;}
function esc(s){return String(s==null?"":s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));}
// Text may carry four inline tags: <q> (Microsoft Learn's words), <i> (words from the question), <b>, <code>.
// Everything is escaped first and only those exact tags are restored, so any other tag prints as text.
function inlineSafe(s){return esc(s).replace(/&lt;(\/?)(q|i|b|code)&gt;/g,"<$1$2>");}
function eqSet(a,b){return a.size===b.size&&[...a].every(x=>b.has(x));}
const plural=(n,w)=>`${n} ${w}${n===1?"":"s"}`;

/* Markdown from the bank -> HTML. Raw HTML is neutralised outside code, except the same four tags. */
function md(text, code){
  const src=String(text||"").split(/(```[\s\S]*?```|`[^`\n]*`)/).map((p,i)=>i%2?p:p.replace(/<(?!\/?(?:q|i|b|code)>)/g,"&lt;")).join("");
  return marked.parse(src,{gfm:true})
    .replace(/<img src="assets\/([^"]+)"([^>]*)>/g,(m,f,r)=>`<img src="/bank/${code}/assets/${f}"${r.replace(/alt="(?:Question|Scenario) Image"/,'alt="Exhibit for this question"')}>`)
    .replace(/<a href="(?!https:)[^"]*"/g,"<a").replace(/<a href="https:/g,'<a target="_blank" rel="noopener" href="https:')
    .replace(/<table>/g,'<div class="tbl"><table>').replace(/<\/table>/g,"</table></div>");
}

const TYPE_LABEL={"single-select":["Select 1 answer","b-single"],"multi-select":["Multi-select","b-multi"],
  "yes-no":["Yes / No","b-single"],"matching":["Matching","b-match"],"ordering":["Put in order","b-order"]};
const VERIF={"confirmed":["✔ Verified on Learn","b-ok","Microsoft Learn supports the source's answer"],
  "corrected":["✔ Answer corrected","b-corrected","The earlier answer didn't match Microsoft Learn, so it was replaced"],
  "dual-accepted":["⚖ Two answers accepted","b-disputed","Microsoft Learn and the source disagree; both score"],
  "disputed":["⚠ Answer disputed","b-disputed","Microsoft Learn can be read more than one way"],
  "learn-keyed":["✔ Answered from Learn","b-ok","The source printed no answer, so this one comes straight from Microsoft Learn"],
  "practice":["✎ Practice question","b-ok","Written for this app from Microsoft Learn, not taken from an exam bank"],
  "unverified":["… Not checked yet","b-disputed","This is the source's own answer, not yet compared with Microsoft Learn"]};
const SEP="::";

/* ─── app state ───────────────────────────────────────────── */
let BOOT={subjects:[],state:{}};
let SAVED={};                    // what the server keeps for us: {theme, subject, per:{CODE:{best, shuffleOpts, session}}}
let LIB=false;                   // the home screen with every subject is on top; the subject below keeps its place
let CODE=null, BANK=null;        // current subject and its bank
const BANKS={}, VIEW={};         // loaded banks; per-subject screen state, so switching back continues where you were
let S={screen:"home"}, F=null, OPEN=new Set(), TAXO=[], ALL_TKEYS=[], BY_NUMBER=[], CASES=[];
const JUMP={val:"",err:"",focus:false}, DETAILS={};
let MENU=false, DLG=null, UP=null, PICK=null;
const per=()=>{SAVED.per=SAVED.per||{};return SAVED.per[CODE]=SAVED.per[CODE]||{};};
let saveTimer=0;
function save(){clearTimeout(saveTimer);saveTimer=setTimeout(()=>post("/api/state",SAVED).catch(()=>{}),250);}

/* ─── subjects ────────────────────────────────────────────── */
const subj=c=>BOOT.subjects.find(s=>s.code===c);
const order=()=>[...BOOT.subjects].sort((a,b)=>a.code.localeCompare(b.code));
async function openSubject(code,keep){
  MENU=false;if(!keep) LIB=false;
  if(CODE&&CODE!==code) VIEW[CODE]={S,F,OPEN};
  if(!BANKS[code]){
    const r=await fetch(`/bank/${code}/${code}.json`);
    if(!r.ok) return dialog("That subject couldn't be opened",`<p class="sub">Its question file is missing or damaged. Open <b>Updates</b> and download ${esc(code)} again.</p>`);
    BANKS[code]=await r.json();
  }
  CODE=code;BANK=BANKS[code];SAVED.subject=code;
  const weights={};BANK.domains.forEach(d=>weights[d.name]=d.weight);
  const m=new Map(BANK.domains.map(d=>[d.name,new Map(d.topics.map(t=>[t,0]))]));
  BANK.questions.forEach(q=>{const g=tgroup(q),s=tsub(q);if(!m.has(g))m.set(g,new Map());m.get(g).set(s,(m.get(g).get(s)||0)+1);});
  TAXO=[...m].map(([k,sm])=>({k,weight:weights[k]||"",subs:[...sm].filter(x=>x[1]).map(x=>x[0])})).filter(d=>d.subs.length);
  ALL_TKEYS=TAXO.flatMap(d=>d.subs.map(s=>d.k+SEP+s));
  BY_NUMBER=[...BANK.questions].sort((a,b)=>a.number-b.number);
  CASES=Object.entries(BANK.cases||{}).map(([id,c])=>({id,title:c.title})).filter(c=>BANK.questions.some(q=>q.case===c.id))
    .sort((a,b)=>a.title.localeCompare(b.title));
  const v=!keep&&VIEW[code];
  if(v){S=v.S;F=v.F;OPEN=v.OPEN;}
  else{S={screen:"home"};OPEN=new Set();F={types:new Set(types()),topics:new Set(ALL_TKEYS),source:"all",cases:new Set(),checks:new Set(checks())};}
  JUMP.val=JUMP.err="";PICK=null;
  document.title=`${code} · Cert Quiz`;save();render();
}
const tgroup=q=>q.topic_group||"Other", tsub=q=>q.topic||"General", tkey=q=>tgroup(q)+SEP+tsub(q);
const types=()=>Object.keys(TYPE_LABEL).filter(t=>BANK.questions.some(q=>q.type===t));
const checks=()=>Object.keys(VERIF).filter(t=>BANK.questions.some(q=>q.verification===t));
const srcLabel=k=>(BANK.sources.find(s=>s.key===k)||{label:k}).label;

/* ─── filters ─────────────────────────────────────────────── */
/* F.cases holds the ticked case studies. Empty means the filter is off and every question counts. */
function poolWith(over){
  const f=Object.assign({},F,over||{});
  return BANK.questions.filter(q=>(f.source==="all"||q.source===f.source)&&f.topics.has(tkey(q))&&f.types.has(q.type)
    &&(!f.cases.size||f.cases.has(q.case))&&(f.checks.has(q.verification)||!VERIF[q.verification]));
}
const filtered=()=>poolWith();
const poolIgnoringTopics=()=>poolWith({topics:new Set(ALL_TKEYS)});
function topicLabel(){
  const n=F.topics.size;
  return n===0?"No topics selected":n===ALL_TKEYS.length?"All topics":n===1?[...F.topics][0].split(SEP)[1]:n+" topics";
}
function caseLabel(){
  const on=CASES.filter(c=>F.cases.has(c.id));
  return !on.length?"Filter off":on.length===1?on[0].title:on.length===CASES.length?"All case studies":`${on.length} of ${CASES.length} case studies`;
}
/* With that filter on, a quiz keeps each case study's questions together, so the reader takes in each scenario once.
   The case studies come in random order, and so do the questions inside each one. */
function byCase(qs){
  if(!F.cases.size) return qs;
  const at=new Map();qs.forEach(q=>{if(!at.has(q.case))at.set(q.case,at.size);});
  return [...qs].sort((a,b)=>at.get(a.case)-at.get(b.case));
}

/* ─── jump to a question by number ────────────────────────── */
function resolveJump(raw){
  const m=String(raw==null?"":raw).trim().match(/^[Qq]?\s*0*(\d{1,4})$/);
  if(!m) return {err:"Enter a question number, like 52."};
  const n=parseInt(m[1],10);
  return BY_NUMBER.some(q=>q.number===n)?{n}:{err:`${CODE} has no question Q${n}.`};
}
function initLookup(n){S={screen:"quiz",mode:"lookup",queue:BY_NUMBER.map(prep),idx:BY_NUMBER.findIndex(q=>q.number===n),ans:{},done:{}};}
function doJump(){
  const box=$("[data-jump]"),raw=box?box.value:"",r=resolveJump(raw);
  if(r.err){JUMP.val=raw;JUMP.err=r.err;JUMP.focus=true;return render(true);}
  JUMP.val=JUMP.err="";initLookup(r.n);render();
}

/* ─── sessions ────────────────────────────────────────────── */
function initStandard(n){
  const pool=filtered();
  S={screen:"quiz",mode:"standard",queue:byCase(shuffle(pool).slice(0,Math.min(n,pool.length))).map(prep),idx:0,ans:{},done:{}};
}
function initEndless(){
  S={screen:"quiz",mode:"endless",queue:byCase(shuffle(filtered())).map(prep),idx:0,round:1,tot:0,corr:0,streak:0,best:per().best||0,ans:{},done:{}};
}
/* Options keep the printed order unless you turn on "Shuffle answer options" (explanations name options by content, never
   by letter, so either is safe). Ordering tiles and matching lists always shuffle: the bank lists the right steps first. */
function prep(q,ord){
  const c={...q},all=q.choices||[];
  if(Array.isArray(ord)&&ord.length===all.length) c._choices=ord.map(id=>all.find(x=>x.id===id));
  else c._choices=(q.type==="ordering"||q.type==="matching"||(per().shuffleOpts&&q.type!=="yes-no"))?shuffle(all):[...all];
  return c;
}
/* A quiz in progress is saved after every step, so it survives closing the app or updating it. */
function keepSession(){
  const p=per();
  if(S.screen==="quiz"&&S.mode!=="lookup"){
    const {mode,idx,ans,done,round,tot,corr,streak,best,fromResults}=S;
    p.session={mode,idx,ans,done,round,tot,corr,streak,best,fromResults,q:S.queue.map(q=>q.id),o:S.queue.slice(0,400).map(q=>q._choices.map(c=>c.id)),at:Date.now()};
  }else if(S.screen==="results"||S.screen==="endless-results") delete p.session;
  save();
}
function restoreSession(){
  const s=per().session,by=new Map(BANK.questions.map(q=>[q.id,q]));
  if(!s||!Array.isArray(s.q)||!s.q.length||s.q.some(id=>!by.has(id))) return null;      // the bank changed: that set is gone
  const queue=s.q.map((id,i)=>prep(by.get(id),(s.o||[])[i]));
  if(queue.some(q=>q._choices.some(c=>!c))) return null;
  const {q,o,at,...rest}=s;
  return {screen:"quiz",...rest,queue};
}
function expOrder(q){
  const rank=c=>{if(q.type==="ordering")return c.position||Infinity;const i=(q.prompts||[]).findIndex(p=>p.answer===c.id);return i<0?Infinity:i;};
  return q._choices.map((c,i)=>[c,i]).sort((x,y)=>(rank(x[0])-rank(y[0]))||(x[1]-y[1])).map(x=>x[0]);
}

/* ─── grading ─────────────────────────────────────────────── */
/* The graded key is the answer Microsoft Learn backs. Where the source keyed another one (dump_alt), that ALSO scores,
   in case an exam still keys it. Nothing about it shows before you submit. */
function orderWant(q){return (q.choices||[]).filter(c=>c.position).sort((x,y)=>x.position-y.position).map(c=>c.id);}
function hasAlt(q){return q.type==="matching"?(q.prompts||[]).some(p=>p.dump_alt):Array.isArray(q.dump_alt)&&q.dump_alt.length>0;}
function keyMatch(q,a){          // "key" = Learn's answer, "alt" = the source's key, null = neither
  if(q.type==="matching"){
    let alt=false;
    for(const p of (q.prompts||[])){
      const v=a&&a.map&&a.map[p.id];
      if(v===p.answer) continue;
      if(p.dump_alt&&v===p.dump_alt){alt=true;continue;}
      return null;
    }
    return alt?"alt":"key";
  }
  if(q.type==="ordering"){      // also_orders: other sequences the source itself calls correct
    const got=(a&&a.seq)||[],same=ids=>got.length===ids.length&&got.every((id,i)=>id===ids[i]);
    return same(orderWant(q))||(q.also_orders||[]).some(same)?"key":hasAlt(q)&&same(q.dump_alt)?"alt":null;
  }
  const sel=new Set((a&&a.sel)||[]),want=new Set((q.choices||[]).filter(c=>c.correct).map(c=>c.id));
  return eqSet(sel,want)?"key":hasAlt(q)&&eqSet(sel,new Set(q.dump_alt))?"alt":null;
}
const grade=(q,a)=>keyMatch(q,a)!==null;
function answered(q,a){
  if(!a)return false;
  if(q.type==="matching")return (q.prompts||[]).every(p=>a.map&&a.map[p.id]);
  if(q.type==="ordering"){const n=orderWant(q).length,l=(a.seq||[]).length;return l===n||(hasAlt(q)&&l===q.dump_alt.length);}
  return (a.sel||[]).length>0;
}

/* ─── theme ───────────────────────────────────────────────── */
const curTheme=()=>document.documentElement.dataset.theme==="light"?"light":"dark";
function setTheme(t){document.documentElement.dataset.theme=t;SAVED.theme=t;save();}
function themeBtn(){
  const l=curTheme()==="light";
  return `<button class="btn theme-btn" data-act="theme" aria-label="Switch to ${l?"dark":"light"} mode">${l?"\u{1F319} Dark":"☀️ Light"}</button>`;
}

/* ─── render ──────────────────────────────────────────────── */
const app=$("#app"), layer=$("#layer");
let wasHome=null;
function render(keepScroll){
  const y=keepScroll?window.scrollY:0;
  app.innerHTML=!BANK||LIB?renderLibrary():S.screen==="home"?renderHome():S.screen==="results"?renderResults()
    :S.screen==="endless-results"?renderEndlessResults():renderQuiz();
  layer.innerHTML=DLG?DLG():"";
  for(const root of [app,layer]){
    root.querySelectorAll("[data-act]").forEach(el=>el.addEventListener("click",onAct));
    root.querySelectorAll("details[data-keep]").forEach(el=>el.addEventListener("toggle",()=>{DETAILS[el.dataset.keep]=el.open;}));
  }
  app.querySelectorAll("[data-jump]").forEach(el=>{
    el.addEventListener("keydown",ev=>{if(ev.key==="Enter"){ev.preventDefault();doJump();}});
    if(JUMP.focus){el.focus();el.setSelectionRange(el.value.length,el.value.length);}
  });
  JUMP.focus=false;
  if(MENU){const on=app.querySelector(".menu-item.on")||app.querySelector(".menu-item");if(on)on.focus({preventScroll:true});}
  if(BANK) keepSession();
  const home=!DLG&&!MENU&&(!BANK||LIB);
  if(BOOT.platform==="android"&&home!==wasHome){wasHome=home;post("/api/home",{home}).catch(()=>{});}
  window.scrollTo({top:y,behavior:"instant"});
}
window.goBack=()=>{              // Android's back button
  if(DLG){if(!(UP&&UP.busy)){DLG=null;render(true);}return;}
  if(MENU){MENU=false;return render(true);}
  if(PICK){PICK=null;return render(true);}
  if(LIB||!BANK) return;
  if(S.screen==="home"){LIB=true;return render();}
  if(S.screen==="quiz"&&S.fromResults){S.screen="results";return render();}
  S={screen:"home"};render();
};

/* The subject switcher: on every screen, big on the home screen, compact on the others. */
function subjectSwitch(small){
  const s=subj(CODE);
  const items=order().map(x=>`<button class="menu-item ${x.code===CODE?"on":""}" data-act="subject" data-code="${x.code}">
    <span class="em">${x.emoji||"\u{1F4D8}"}</span><span class="mid"><b>${x.code}</b><small>${esc(x.title)}</small></span>
    <span class="n">${x.count} questions${hasSaved(x.code)?"<br>quiz in progress":""}</span></button>`).join("");
  return `<div class="menu-wrap ${small?"":"main"}">
    <button class="subj-btn ${small?"small":""}" data-act="menu" aria-haspopup="true" aria-expanded="${MENU}" title="Switch subject">
      ${small?`${s.emoji||""} ${CODE}`:`<span class="logo">${CODE.split("-")[0]}</span><span class="subj-txt"><b>${CODE}</b><span>${esc(s.title)}</span></span>`}
      <span class="caret">▾</span></button>
    ${MENU?`<div class="menu">${items}<div class="menu-sep"></div>
      <button class="menu-item" data-act="updates"><span class="em">⟳</span><span class="mid"><b>Get or update subjects</b><small>Choose which question banks to download</small></span></button></div>`:""}
  </div>`;
}
const hasSaved=c=>c===CODE?S.screen==="quiz"||!!per().session:!!(SAVED.per&&SAVED.per[c]&&SAVED.per[c].session);
const homeBtn=()=>`<button class="btn" data-act="library" title="Back to the list of all subjects">⌂ Home</button>`;
const updBtn=()=>`<button class="btn" data-act="updates">⟳ Updates</button>`;

function renderLibrary(){
  const cards=order().map(s=>`<button class="card" data-act="subject" data-code="${s.code}"><span class="em">${s.emoji||"\u{1F4D8}"}</span>
    <h2>${s.code}</h2><p>${esc(s.title)}</p><div class="card-meta">${s.count} questions · ${esc(s.cert)}${hasSaved(s.code)?`<br><b class="going">Quiz in progress</b>`:""}</div></button>`).join("");
  return `<div class="header"><div class="logo">✓</div><div><h1>Cert Quiz</h1><span>Pick the exam you're preparing for. You can switch any time.</span></div>
    <div class="head-tools">${updBtn()}${themeBtn()}</div></div>
    ${cards?`<div class="lib">${cards}</div>`:`<div class="warn-box">No question banks are installed yet. Open <b>Updates</b> and pick your subjects.</div>`}
    <p class="home-foot">Version ${esc(BOOT.version)}</p>`;
}

function renderTopicPanel(){
  const base=poolIgnoringTopics(),sel=filtered(),cKey={},cDom={},sDom={};
  base.forEach(q=>{const k=tkey(q),d=tgroup(q);cKey[k]=(cKey[k]||0)+1;cDom[d]=(cDom[d]||0)+1;});
  sel.forEach(q=>{const d=tgroup(q);sDom[d]=(sDom[d]||0)+1;});
  const rows=TAXO.map((d,di)=>{
    const keys=d.subs.map(s=>d.k+SEP+s),on=keys.filter(k=>F.topics.has(k)).length;
    const state=on===keys.length?"all":on>0?"some":"",open=OPEN.has(d.k);
    const chips=!open?"":`<div class="sub-list">${d.subs.map((s,si)=>{const k=d.k+SEP+s,n=cKey[k]||0;
      return `<button class="sub-chip ${F.topics.has(k)?"on":""} ${n===0?"zero":""}" data-act="tsub" data-d="${di}" data-s="${si}">${esc(s)} <b>${n}</b></button>`;}).join("")}</div>`;
    return `<div class="dom-row">
      <button class="dom-check ${state}" data-act="tdom" data-d="${di}" aria-label="Select or clear ${esc(d.k)}">${state==="all"?"✓":state==="some"?"–":""}</button>
      <button class="dom-name ${open?"open":""}" data-act="xdom" data-d="${di}" aria-expanded="${open}"><span class="chev">▶</span>
        <span class="dom-lbl">${esc(d.k)}<span class="weight">${d.weight?d.weight.replace("-","–")+" of the exam":""}</span></span>
        <span class="dom-n"><b>${sDom[d.k]||0}</b> / ${cDom[d.k]||0}</span></button></div>${chips}`;
  }).join("");
  return `<div class="panel"><div class="panel-head"><span class="panel-title">\u{1F9ED} Topic scope</span>
      <span class="panel-count">${esc(topicLabel())} · <b>${sel.length}</b> question${sel.length===1?"":"s"} in scope</span></div>
    <div class="topic-tools"><button class="tool-btn" data-act="topicall">Select all</button><button class="tool-btn" data-act="topicnone">Clear all</button>
      <button class="tool-btn" data-act="topicexp">${OPEN.size===TAXO.length?"Collapse":"Expand"} all</button></div>
    <div class="dom-list">${rows}</div>
    <p class="panel-note">These are the official exam areas. Tick one to drill all of it, or open it to pick single topics.</p></div>`;
}

/* Case studies: tick one, several or all of them. Nothing ticked means the filter is off. A subject without case studies has no panel. */
function renderCasePanel(){
  if(!CASES.length) return "";
  const cnt={},sel=filtered().length,many=CASES.length>1;
  poolWith({cases:new Set()}).forEach(q=>{if(q.case)cnt[q.case]=(cnt[q.case]||0)+1;});
  const chips=CASES.map(c=>{const on=F.cases.has(c.id),n=cnt[c.id]||0;
    return `<button class="sub-chip ${on?"on":""} ${n===0?"zero":""}" data-act="tcase" data-val="${esc(c.id)}" aria-pressed="${on}">${esc(c.title)} <b>${n}</b></button>`;}).join("");
  return `<div class="panel"><div class="panel-head"><span class="panel-title">\u{1F4CB} Case studies</span>
      <span class="panel-count">${esc(caseLabel())} · <b>${sel}</b> question${sel===1?"":"s"} in scope</span></div>
    ${many?`<div class="topic-tools"><button class="tool-btn" data-act="caseall">All case studies</button><button class="tool-btn" data-act="caseoff">Clear</button></div>`:""}
    <div class="case-list">${chips}</div>
    <p class="panel-note">A case study is one long scenario with its own set of questions. ${many?"Tick one, several or all. The quiz then asks only those questions, one case study at a time."
      :"Tick it and the quiz asks only those."}</p></div>`;
}

function renderHome(){
  const n=filtered().length,Q=BANK.questions,total=Q.length,s=subj(CODE),full=Q.filter(q=>q.walkthrough).length;
  const chip=(on,act,val,label)=>`<button class="chip ${on?"on":""}" data-act="${act}" data-val="${esc(val)}">${esc(label)}</button>`;
  const opt=(on,act,label,sub)=>`<button class="opt ${on?"on":""}" style="background:none;border:0;text-align:left;padding:0" data-act="${act}" aria-pressed="${on}"><span class="opt-box">✓</span><span class="opt-txt">${label}<small>${sub}</small></span></button>`;
  const T=types(),C=checks(),narrow=[],cases=Q.filter(q=>q.case).length;
  if(F.types.size!==T.length)narrow.push(`${F.types.size}/${T.length} types`);
  if(F.checks.size!==C.length)narrow.push(`${F.checks.size}/${C.length} answer checks`);
  if(per().shuffleOpts)narrow.push("options shuffled");
  const saved=per().session&&S.screen==="home"?restoreSession():null;
  const dn=saved?Object.keys(saved.done).length:0;
  const segs=BANK.sources.length<2?"":`<div class="panel"><div class="panel-head"><span class="panel-title">\u{1F3AF} Question source</span>
      <span class="panel-count">Drawing from <b>${n}</b> question${n===1?"":"s"}</span></div>
    <div class="seg">${[{key:"all",label:"Everything",note:"All questions in this subject"},...BANK.sources].map(x=>`<button class="seg-btn ${F.source===x.key?"on":""}" data-act="tsource" data-val="${x.key}">
      <span class="seg-lbl">${esc(x.label)} · ${poolWith({source:x.key}).length}</span><span class="seg-sub">${esc(x.note)}</span></button>`).join("")}</div></div>`;
  return `<div class="header">${subjectSwitch()}<div class="head-tools">${homeBtn()}${updBtn()}${themeBtn()}</div></div>
<div class="bank-strip">
  <div class="bank-chip"><b>${total}</b>questions</div>
  <div class="bank-chip accent"><b>${Q.filter(q=>q.verification&&q.verification!=="unverified").length}</b>checked on Microsoft Learn</div>
  ${full?`<div class="bank-chip"><b>${full}</b>with full walkthroughs</div>`:""}
  ${cases?`<div class="bank-chip"><b>${cases}</b>case-study questions</div>`:""}
  ${per().best?`<div class="bank-chip"><b>${per().best}</b>best endless streak</div>`:""}
</div>
${saved?`<div class="resume"><div><b>${saved.mode==="endless"?"Endless quiz":`Quiz of ${saved.queue.length}`} in progress</b>
  <small>${saved.mode==="endless"?`${saved.tot} answered, ${saved.corr} correct`:`${dn} of ${saved.queue.length} answered`}</small></div>
  <button class="btn" data-act="discard">Discard</button><button class="btn btn-primary" data-act="resume">Continue →</button></div>`:""}
<div class="home-desc">Answer, then read why <em>every</em> option is right or wrong. Answers are checked against Microsoft Learn. Where the source's
  key and Learn disagree, Learn's answer is graded, and the app shows you both.</div>
${segs}
<div class="panel"><div class="panel-head"><span class="panel-title">\u{1F50D} Jump to a question</span><span class="panel-count">Q1–Q${BY_NUMBER[BY_NUMBER.length-1].number}</span></div>
  <div class="jump-row"><input class="jump-in" data-jump="1" type="text" inputmode="numeric" autocomplete="off" placeholder="e.g. 52" value="${esc(JUMP.val)}" aria-label="Question number">
    <button class="btn btn-primary" data-act="jump">Go →</button></div>
  <p class="panel-note${JUMP.err?" jump-err":""}">${JUMP.err?esc(JUMP.err):"Opens that exact question and ignores the filters."}</p></div>
${renderTopicPanel()}
${renderCasePanel()}
<details class="more" data-keep="more" ${DETAILS.more?"open":""}>
  <summary><span>⚙️ More filters</span>${narrow.length?`<span class="more-badge">${narrow.join(" · ")}</span>`:""}</summary>
  <div class="more-body"><div class="more-tools"><button class="tool-btn" data-act="moreall">Reset filters</button></div>
    <div class="frow"><label>Types</label>${T.map(t=>chip(F.types.has(t),"ttype",t,TYPE_LABEL[t][0])).join("")}</div>
    ${C.length>1?`<div class="frow"><label>Answer check</label>${C.map(t=>chip(F.checks.has(t),"tcheck",t,VERIF[t][0].slice(2))).join("")}</div>`:""}
    <div class="frow opts"><label>Options</label><div class="opt-list">
      ${opt(per().shuffleOpts,"tshuffle","Shuffle answer options","Off keeps the order the source printed. Applies to the next quiz you start.")}</div></div></div>
</details>
${n===0?`<div class="warn-box">⚠️ Nothing matches your filters. Widen the topic scope${F.cases.size?", clear the case studies":""} or reset the filters.</div>`:""}
<div class="mode-label">Standard quiz: fixed set, scored, with review</div>
<div class="cards">
  ${[[10,"Quick","10 questions","A short set for a focused session."],[25,"Standard","25 questions","A realistic block of exam-style practice."],[50,"Mock","50 questions","Exam length. The real one gives you 100 minutes."],[9999,"Everything","Full pool",`All ${n} questions in scope, in random order.`]]
    .map(([k,t,h,p])=>`<div class="card" data-act="start" data-mode="std" data-n="${k}"><span class="tag tag-std">${t}</span><h2>${h}</h2><p>${p}</p><button class="card-btn">Start →</button></div>`).join("")}
</div>
<div class="mode-label">Endless: never runs out</div>
<div class="cards"><div class="card" data-act="start" data-mode="end"><span class="tag tag-end">∞ Endless</span><h2>Endless mode</h2>
  <p>Questions keep coming and the pool reshuffles when it runs out. Build the longest streak you can.</p><button class="card-btn end">Start endless →</button></div></div>
<div class="mode-label">Official exam pages</div>
<div class="labs"><div class="labs-cta">${BANK.links.map((l,i)=>`<a class="labs-hub ${i?"labs-hub-alt":""}" target="_blank" rel="noopener" href="${esc(l.url)}">${esc(l.label)} ↗</a>`).join("")}</div>
  <p class="labs-note" style="margin:6px 0 0">${esc(s.cert)}. Skills outline as of ${esc(BANK.exam.skills_as_of)}. ${BANK.exam.minutes} minutes, ${esc(BANK.exam.questions)} questions.</p></div>
<p class="home-foot">${CODE} questions version ${BANK.version}, ${esc(BANK.updated)} · App version ${esc(BOOT.version)}</p>`;
}

/* ── question ── */
function badgesFor(q,done){
  const tl=TYPE_LABEL[q.type];
  let b=`<span class="badge ${tl[1]}">${q.type==="multi-select"?"Select "+q.correct_count+" answers":tl[0]}</span>`;
  const FMT={hotspot:"Hotspot","drag-drop":"Drag and drop"};
  if(FMT[q.original_format]) b+=`<span class="badge b-fmt" title="How the real exam presents it">◇ Exam style: ${FMT[q.original_format]}</span>`;
  const v=VERIF[q.verification];
  if(done&&v) b+=`<span class="badge ${v[1]}" title="${v[2]}">${v[0]}</span>`;
  if(done&&q.retired) b+=`<span class="badge b-dep">Retired or renamed</span>`;
  return `<div class="badges">${b}</div>`;
}
const stemHtml=q=>q._stem||(q._stem=md(q.stem,CODE));
function caseHtml(q){
  const c=q.case&&BANK.cases[q.case];
  return c?`<details class="deep case" data-keep="case" ${DETAILS.case?"open":""}><summary>\u{1F4CB} Case study: ${esc(c.title)}</summary><div class="deep-body">${md(c.body,CODE)}</div></details>`:"";
}
function renderChoices(q,a,done){
  const m=done&&hasAlt(q)?keyMatch(q,a):null,alt=hasAlt(q)?q.dump_alt:[];
  return `<div class="choices">${q._choices.map((c,i)=>{
    const sel=((a&&a.sel)||[]).includes(c.id);let cls="choice";
    if(done){
      const inKey=m==="alt"?alt.includes(c.id):!!c.correct,inOther=m==="alt"?!!c.correct:alt.includes(c.id);
      cls+=inKey&&sel?" correct-sel":inKey?" correct-unsel":inOther?" alt-unsel":sel?" wrong-sel":" neutral";
    }else if(sel) cls+=" sel";
    return `<button class="${cls}" data-act="pick" data-cid="${c.id}" aria-pressed="${sel}" ${done?"disabled":""}><span class="ckey">${LETTERS[i]}</span><span>${esc(c.text)}</span></button>`;
  }).join("")}</div>`;
}
/* Matching uses our own pick list instead of <select>: answers can be long sentences, which phones cut off. */
function renderMatching(q,a,done){
  const map=(a&&a.map)||{},txt=id=>{const c=q.choices.find(x=>x.id===id);return c?c.text:"";};
  return (q.prompts||[]).map(p=>{
    const opts=q._choices.filter(c=>!c.for||c.for===p.id),cur=map[p.id]||"";let cls="match-row",fix="";
    if(done){
      const ok=cur===p.answer,viaAlt=!ok&&!!p.dump_alt&&cur===p.dump_alt;
      cls+=ok?" ok":viaAlt?" alt":" no";
      if(viaAlt) fix=`<div class="match-fix">⚖️ The source's key, also accepted. Microsoft Learn backs <b>${esc(txt(p.answer))}</b>.</div>`;
      else if(!ok) fix=`<div class="match-fix">✔ Correct answer: <b>${esc(txt(p.answer))}</b>${p.dump_alt?` (the source's <b>${esc(txt(p.dump_alt))}</b> is also accepted)`:""}</div>`;
    }
    const open=!done&&PICK===p.id;
    return `<div class="${cls}"><div>${esc(p.text)}</div>
      <button class="pickbtn" data-act="openpick" data-p="${p.id}" aria-expanded="${open}" ${done?"disabled":""}><span class="${cur?"":"ph"}">${cur?esc(txt(cur)):"Choose…"}</span>${done?"":"<i>▾</i>"}</button>
      ${open?`<div class="picks">${opts.map(c=>`<button class="${c.id===cur?"on":""}" data-act="match" data-p="${p.id}" data-cid="${c.id}">${esc(c.text)}</button>`).join("")}</div>`:""}${fix}</div>`;
  }).join("");
}
function renderOrdering(q,a,done){
  const seq=(a&&a.seq)||[],want=orderWant(q),byId=id=>q.choices.find(c=>c.id===id),ref=done&&grade(q,a)?seq:want;
  const chosen=seq.map((id,i)=>`<div class="order-item${done?(ref[i]===id?" slot-ok":" slot-no"):""}" ${done?"":`role="button" tabindex="0" data-act="unpick" data-cid="${id}"`}><span class="pos">${i+1}</span><span>${esc(byId(id).text)}</span></div>`).join("")
    ||`<div style="color:var(--faint);font-size:13px;padding:6px">Click the steps below in the right order.</div>`;
  const avail=q._choices.filter(c=>!seq.includes(c.id)).map(c=>`<div class="order-item" role="button" tabindex="0" data-act="pickorder" data-cid="${c.id}"><span class="pos" style="background:var(--panel2);color:var(--faint)">+</span><span>${esc(c.text)}</span></div>`).join("");
  const list=ids=>ids.map((id,i)=>`${i+1}. ${esc(byId(id).text)}`).join("<br>");let fix="";
  if(done&&!grade(q,a)){
    fix=`<div class="notice"><b>Correct sequence:</b><br>${list(want)}</div>`;
    if(hasAlt(q)) fix+=`<div class="notice"><b>The source's sequence, also accepted:</b><br>${list(q.dump_alt)}</div>`;
  }
  return `<div class="zone-label">Your answer (${seq.length} of ${want.length}): click a step to remove it</div>
    <div class="order-zone${done?(grade(q,a)?" ok":" no"):""}">${chosen}</div>
    ${done?"":`<div class="zone-label">Available steps</div><div>${avail}</div>`}${fix}`;
}

function expItem(key,tick,text,isC,isW,opt,isA){
  return `<div class="exp-item ${isC?"is-correct":isA?"is-alt":isW?"is-wrong":""}"><div class="exp-head">${key}${tick}</div>
    ${opt!=null?optEcho(opt):""}<p class="exp-text">${inlineSafe(text)}</p></div>`;
}
function optEcho(t){
  t=String(t||"").replace(/\s+/g," ").trim();
  if(t.length>160) t=t.slice(0,160).replace(/\s+\S*$/,"")+"…";
  return t?`<p class="exp-opt">${esc(t)}</p>`:"";
}
function explanationPanel(q,a){
  const m=keyMatch(q,a),ok=m!==null,dual=hasAlt(q);
  const T={ok:"✓ Correct",step:n=>`✓ Step ${n}`,used:"✓ Used in the answer",alt:"⚖️ The source's key, also accepted",bad:"✗ Your pick",no:"Distractor"};
  const tick=(k,cls)=>`<span class="exp-tick ${cls}">${k}</span>`;
  let items="";
  if(q.type==="matching"){
    const map=(a&&a.map)||{},right=new Set(q.prompts.map(p=>p.answer)),alts=new Set(q.prompts.filter(p=>p.dump_alt).map(p=>p.dump_alt)),picked=new Set(Object.values(map));
    const label=c=>{const p=q.prompts.find(p=>p.id===c.for);return (p&&q.prompts.length>1?`<span style="color:var(--dim);font-weight:400">${esc(p.text.length>70?p.text.slice(0,68)+"…":p.text)}</span> `:"")+esc(c.text);};
    items=expOrder(q).map(c=>{const R=right.has(c.id),A=!R&&alts.has(c.id),W=picked.has(c.id)&&!R&&!A;
      return expItem(`<b style="font-size:13.5px;flex:1">${label(c)}</b>`,R?tick(T.used,"t-ok"):A?tick(T.alt,"t-alt"):W?tick(T.bad,"t-bad"):tick(T.no,"t-neutral"),c.exp,R,W,null,A);}).join("");
  }else if(q.type==="ordering"){
    const alt=dual?q.dump_alt:[];
    items=expOrder(q).map(c=>{const A=!c.position&&alt.includes(c.id),W=((a&&a.seq)||[]).includes(c.id)&&!c.position&&!A;
      return expItem(`<b style="font-size:13.5px;flex:1">${esc(c.text)}</b>`,c.position?tick(T.step(c.position),"t-ok"):A?tick(T.alt,"t-alt"):W?tick(T.bad,"t-bad"):tick(T.no,"t-neutral"),c.exp,!!c.position,W,null,A);}).join("");
  }else{
    const sel=(a&&a.sel)||[],alt=dual?q.dump_alt:[];
    items=q._choices.map((c,i)=>{const was=sel.includes(c.id),A=alt.includes(c.id)&&!c.correct,W=was&&!c.correct&&!A;
      return expItem(`<span class="exp-key ${c.correct?"k-ok":A?"k-alt":was?"k-bad":""}">${LETTERS[i]}</span>`,
        c.correct?tick(T.ok+(dual?" (Microsoft Learn)":""),"t-ok"):A?tick(T.alt,"t-alt"):W?tick(T.bad,"t-bad"):tick(T.no,"t-neutral"),c.exp,c.correct,W,c.text,A);}).join("");
  }
  let warn="";
  if(dual) warn=altBanner(q,m);
  if(q.verification==="corrected") warn=`<div class="notice">✔ <b>Corrected answer.</b> The earlier answer was <b>${esc(q.original_answer||"")}</b>. Microsoft Learn supports the one marked correct here.</div>`;
  if(q.verification==="unverified") warn=`<div class="notice">… <b>Not checked yet.</b> The source's own answer is graded. Nobody has compared it with Microsoft Learn so far, so treat it with care.</div>`;
  if(q.verification==="disputed") warn=`<div class="notice">⚠ <b>Disputed answer.</b> Microsoft Learn can be read more than one way here. The source's answer is graded; learn both readings.</div>`;
  if(q.retired) warn+=`<div class="notice src">\u{1F570}️ <b>Things have moved on.</b> ${esc(q.retired)}</div>`;
  const deep=(k,t,open)=>q[k]?`<details class="deep" data-keep="${k}" ${(DETAILS[k]!==undefined?DETAILS[k]:open)?"open":""}><summary>${t}</summary><div class="deep-body">${md(q[k],CODE)}</div></details>`:"";
  return `<div class="verdict ${ok?"ok":"no"}">${ok?(m==="alt"?"✓ Correct, by the source's key":"✓ Correct"):"✗ Not quite"}</div>
    <div class="exp-panel"><h3>\u{1F4A1} Why each option is right or wrong</h3>${items}</div>${warn}
    ${deep("answer","Answer detail",true)}${deep("walkthrough","\u{1F4DA} Concept walkthrough: learn how it works",false)}${deep("exam_technique","\u{1F3AF} Spotting it on the exam",false)}
    ${(q.sources||[]).length?`<div class="exp-panel srcbox"><b>Sources</b><ul>${q.sources.map(s=>`<li><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)}</a></li>`).join("")}</ul></div>`:""}`;
}
function altBanner(q,m){
  const txt=id=>{const c=q.choices.find(x=>x.id===id);return c?c.text.replace(/\.\s*$/,""):"";};let learn,src;
  if(q.type==="matching"){
    const rows=q.prompts.filter(p=>p.dump_alt),f=k=>rows.map(p=>`${esc(p.text)} <b>${esc(txt(p[k]))}</b>`).join("; ");learn=f("answer");src=f("dump_alt");
  }else if(q.type==="ordering"){const f=ids=>ids.map((id,i)=>`${i+1}. <b>${esc(txt(id))}</b>`).join(" ");learn=f(orderWant(q));src=f(q.dump_alt);}
  else{const f=ids=>ids.map(id=>`<b>${esc(txt(id))}</b>`).join(" + ");learn=f(q.choices.filter(c=>c.correct).map(c=>c.id));src=f(q.dump_alt);}
  const you=m==="key"?"Microsoft Learn's answer":m==="alt"?"the source's key":"neither";
  return `<div class="alt-banner">⚖️ <b>Two answers accepted.</b> Microsoft Learn backs ${learn}. The question's source keys ${src}, and that scores here too in case an exam still uses it. You matched <b>${you}</b>. Learn's answer is the one to understand.</div>`;
}

function renderQuiz(){
  const q=S.queue[S.idx],a=S.ans[S.idx],done=!!S.done[S.idx],endless=S.mode==="endless",lookup=S.mode==="lookup";
  const body=q.type==="matching"?renderMatching(q,a,done):q.type==="ordering"?renderOrdering(q,a,done):renderChoices(q,a,done);
  const bar=(l,r,w)=>`<div class="progress-wrap"><span>${l}</span><span>${r}</span></div><div class="progress-bar"><div class="progress-fill" style="width:${w*100}%"></div></div>`;
  let top;
  if(endless){
    const st=(v,l,c)=>`<div class="estat"><div class="estat-val ${c||""}">${v}</div><div class="estat-lbl">${l}</div></div>`;
    top=`<div class="estats">${st(S.tot,"Answered")}${st(S.corr,"Correct","v-ok")}${st((S.streak>=3?"\u{1F525}":"")+S.streak,"Streak","v-streak")}${st("⭐"+S.best,"Best","v-best")}</div>`
      +bar(`∞ Endless · round ${S.round} · ${S.idx+1}/${S.queue.length} through the pool`,`${S.tot?Math.round(S.corr/S.tot*100):0}% accuracy`,S.idx/S.queue.length);
  }else if(lookup) top=bar(`\u{1F50D} Question lookup · <b>Q${q.number}</b>`,`${S.idx+1} of ${S.queue.length}, in number order`,(S.idx+1)/S.queue.length);
  else top=bar(`Question ${S.idx+1} of ${S.queue.length}`,`${Object.keys(S.done).length} answered`,(S.idx+1)/S.queue.length);
  const last=S.idx===S.queue.length-1;let nav;
  if(endless) nav=done?`<div class="navrow"><span></span><button class="btn btn-primary" data-act="enext">Next question →</button></div>`:"";
  else if(lookup){const pn=S.idx>0?S.queue[S.idx-1].number:null,nn=last?null:S.queue[S.idx+1].number;
    nav=`<div class="navrow"><button class="btn" data-act="prev" ${pn===null?"disabled":""}>← ${pn===null?"Previous":"Q"+pn}</button><button class="btn" data-act="next" ${nn===null?"disabled":""}>${nn===null?"Next":"Q"+nn} →</button></div>`;}
  else nav=`<div class="navrow"><button class="btn" data-act="prev" ${S.idx===0?"disabled":""}>← Previous</button>
      ${S.fromResults?`<button class="btn btn-primary" data-act="results">↩ Back to results</button>`:""}
      ${last?`<button class="btn ${S.fromResults?"":"btn-primary"}" data-act="finish">Finish &amp; see results</button>`:`<button class="btn ${done&&!S.fromResults?"btn-primary":""}" data-act="next">Next →</button>`}</div>`;
  return `<div class="navbar"><span class="nav-left">${homeBtn()}<button class="btn" data-act="home">← All modes</button>${subjectSwitch(true)}${themeBtn()}</span>
      ${lookup?`<span class="jump-inline">${JUMP.err?`<span class="jump-err" style="font-size:12px">${esc(JUMP.err)}</span>`:""}
        <input class="jump-in" data-jump="1" type="text" inputmode="numeric" autocomplete="off" placeholder="Q#" value="${esc(JUMP.val)}" aria-label="Jump to question number"><button class="btn" data-act="jump">Go</button></span>`:""}
      ${endless?`<button class="btn btn-danger" data-act="endsession">End session</button>`:""}</div>
    ${top}
    <div class="qcard">${badgesFor(q,done)}<div class="qnum">Q${q.number} · ${esc(srcLabel(q.source))} · ${esc(tsub(q))}</div>
      ${caseHtml(q)}<div class="stem">${stemHtml(q)}</div>
      ${q.type==="multi-select"&&!done?`<p class="hint">Choose ${plural(q.correct_count,"answer")}.</p>`:""}
      ${body}
      ${done?"":`<div class="navrow"><span></span><button class="btn btn-primary" data-act="submit" ${answered(q,a)?"":"disabled"}>Submit answer</button></div>`}</div>
    ${done?explanationPanel(q,a):""}${nav}`;
}

function renderResults(){
  const total=S.queue.length;let c=0;const byDom={};
  S.queue.forEach((q,i)=>{const ok=!!S.done[i]&&grade(q,S.ans[i]);if(ok)c++;const d=byDom[tgroup(q)]=byDom[tgroup(q)]||[0,0];d[1]++;if(ok)d[0]++;});
  const pct=total?Math.round(c/total*100):0,mark=BANK.exam.pass_mark||70,pass=pct>=mark;
  const rows=S.queue.map((q,i)=>{const d=S.done[i],ok=d&&grade(q,S.ans[i]);
    return `<div class="review-item ${!d?"rs":ok?"rc":"rw"}" role="button" tabindex="0" data-act="goto" data-i="${i}"><span style="flex:0 0 20px">${!d?"○":ok?"✓":"✗"}</span>
      <span><b>Q${q.number}</b> · ${esc(tsub(q))}<br><span style="color:var(--dim);font-size:13px">${esc(q.stem.replace(/!\[[^\]]*\]\([^)]*\)|[*`#|]/g," ").replace(/\s+/g," ").trim().slice(0,110))}…</span></span></div>`;}).join("");
  const doms=TAXO.filter(d=>byDom[d.k]);
  return `<div class="navbar"><span class="nav-left">${homeBtn()}<button class="btn" data-act="home">← All modes</button>${subjectSwitch(true)}${themeBtn()}</span><button class="btn" data-act="retry">Try another set</button></div>
    <div class="score-hero"><div class="score-pct" style="color:${pass?"var(--ok)":"var(--bad)"}">${pct}%</div><div class="score-sub">${c} of ${total} correct · ${pass?"at or above":"below"} the ${mark}% mark</div></div>
    ${doms.length>1?`<div class="panel"><div class="panel-head"><span class="panel-title">By exam area</span></div>${doms.map(d=>{const [g,t]=byDom[d.k];
      return `<div class="progress-wrap" style="margin-top:8px"><span>${esc(d.k)}</span><span>${g} / ${t}</span></div><div class="progress-bar" style="margin-bottom:4px"><div class="progress-fill" style="width:${g/t*100}%"></div></div>`;}).join("")}</div>`:""}
    <div class="mode-label">Review: click any question to revisit it</div>${rows}`;
}
function renderEndlessResults(){
  const acc=S.tot?Math.round(S.corr/S.tot*100):0,st=(v,l,c)=>`<div class="estat"><div class="estat-val ${c||""}">${v}</div><div class="estat-lbl">${l}</div></div>`;
  return `<div class="navbar"><span class="nav-left">${homeBtn()}<button class="btn" data-act="home">← All modes</button>${subjectSwitch(true)}${themeBtn()}</span><button class="btn btn-primary" data-act="start" data-mode="end">Go again</button></div>
    <div class="score-hero"><div class="score-pct" style="color:var(--accent2)">${S.corr}<span style="font-size:24px;color:var(--dim)">/${S.tot}</span></div><div class="score-sub">${acc}% accuracy · best streak ${S.best}</div></div>
    <div class="estats">${st(S.tot,"Answered")}${st(S.corr,"Correct","v-ok")}${st(S.best,"Best streak","v-streak")}${st(S.round,"Rounds","v-best")}</div>`;
}

/* ─── dialogs and updates ─────────────────────────────────── */
function dialog(title,body,buttons){
  DLG=()=>`<div class="shade"><div class="dlg" role="dialog" aria-modal="true" aria-label="${esc(title)}"><h2>${esc(title)}</h2>${body}
    <div class="dlg-row">${buttons||`<button class="btn btn-primary" data-act="close">OK</button>`}</div></div></div>`;
  render(true);
}
const size=b=>b>1e6?(b/1e6).toFixed(1)+" MB":Math.max(1,Math.round(b/1e3))+" KB";
function renderUpdates(){
  const r=UP.result,busy=UP.busy;
  let body="";
  if(UP.error) body+=`<div class="notice">${esc(UP.error)}</div>`;
  if(UP.messages&&UP.messages.length) body+=`<div class="notice src" style="margin-bottom:12px">${UP.messages.map(esc).join("<br>")}</div>`;
  if(busy) body+=`<div class="progress-wrap" style="margin-top:14px"><span>${esc(UP.text||"Working")}…</span><span>${UP.total>1?`${UP.done} / ${UP.total}`:""}</span></div>
    <div class="progress-bar"><div class="progress-fill" style="width:${UP.total?UP.done/UP.total*100:15}%"></div></div>`;
  let n=0;
  if(r){
    const row=(on,can,act,data,title,sub,pill,cls)=>{if(on&&can)n++;return `<button class="up ${on&&can?"on":""}" data-act="${act}" ${data} aria-pressed="${!!(on&&can)}" ${can&&!busy?"":"disabled"}><span class="box ${can?"":"none"}">✓</span>
      <span class="mid"><b>${title}</b><small>${sub}</small></span><span class="pill ${cls}">${pill}</span></button>`;};
    const appNew=r.app==="update";
    body+=`<div class="up-h">App</div>`+row(UP.pickApp,appNew,"upapp","","Cert Quiz",r.app_same?`You have the newest app (${esc(r.version)}).${r.version===r.latest||r.kind==="git"?"":` Release ${esc(r.latest)} only changed question banks.`}`:`This version ${esc(r.version)} · latest ${esc(r.latest)}`,appNew?"Update":"Up to date",appNew?"new":"ok");
    if(r.kind==="android"&&appNew) body+=`<p class="panel-note" style="margin:0 0 6px">The app update downloads as an APK in your browser. Open it to install over this one; your settings stay.</p>`;
    const L={update:["Update","new"],new:["Not installed","new"],current:["Up to date","ok"],ahead:["Newer than release","ok"],"local-only":["Only on this device","ok"],"needs-app":["Update the app first","new"]};
    const can=s=>s.state==="update"||s.state==="new",news=r.subjects.filter(can);
    body+=`<div class="up-h"><span>Question banks</span>${news.length>1&&!busy?`<button class="tool-btn" data-act="upall">${news.every(s=>UP.pick.has(s.code))?"Clear all":"Select all"}</button>`:""}</div>`
      +r.subjects.map(s=>row(UP.pick.has(s.code),can(s),"upsub",`data-code="${esc(s.code)}"`,`${s.emoji||""} ${esc(s.code)}`,
        `${esc(s.title)}<br>${s.local?`Yours: version ${s.local} (${s.local_date}), ${s.local_count} questions`:`Download ${size(s.bytes)}`}${s.remote&&s.remote!==s.local?` · Latest: version ${s.remote} (${s.remote_date}), ${s.remote_count} questions`:""}`,...L[s.state])).join("");
    if(r.subjects.some(s=>!can(s))) body+=`<p class="panel-note">Only subjects with something new can be ticked.</p>`;
    if(r.kind==="git") body+=`<p class="panel-note">This copy is a git clone, so one <b>git pull</b> updates the app and every subject together.</p>`;
  }
  const btns=UP.restart?`<button class="btn" data-act="close">Later</button><button class="btn btn-primary" data-act="restart">Restart now</button>`
    :`<button class="btn" data-act="close" ${busy?"disabled":""}>Close</button>${r?`<button class="btn btn-primary" data-act="upgo" ${n&&!busy?"":"disabled"}>${n?`Update ${n===1?"1 item":n+" items"}`:"Nothing to update"}</button>`:busy?"":`<button class="btn btn-primary" data-act="upcheck">Try again</button>`}`;
  return `<div class="shade"><div class="dlg" role="dialog" aria-modal="true" aria-label="Updates"><h2>Updates</h2><p class="sub">Pick what to update: the app, or only the subjects you want. The app goes online only from this screen.</p>${body}<div class="dlg-row">${btns}</div></div></div>`;
}
async function openUpdates(){
  MENU=false;UP={busy:true,text:"Checking GitHub for the latest version",pick:new Set(),pickApp:false};DLG=renderUpdates;render(true);
  await post("/api/update/check");pollUpdate(true);
}
async function pollUpdate(fresh){
  let s;
  try{s=await fetch("/api/update").then(r=>r.json());}catch(e){s={busy:false,error:"The app's background part stopped. Close the app and open it again."};}
  Object.assign(UP,s);
  if(!s.busy&&s.result){
    const can=s.result.subjects.filter(x=>x.state==="update"||x.state==="new");
    UP.pick=new Set(fresh?s.result.subjects.filter(x=>x.state==="update").map(x=>x.code):can.filter(x=>UP.pick.has(x.code)).map(x=>x.code));   // a subject you don't have yet is never ticked for you
    UP.pickApp=s.result.app==="update"&&(fresh||UP.pickApp);
    if(!fresh&&s.messages&&s.messages.length) await reloadSubjects();
  }
  if(DLG===renderUpdates) render(true);
  if(s.busy) setTimeout(()=>pollUpdate(fresh),350);
}
async function reloadSubjects(){
  const b=await fetch("/api/boot").then(r=>r.json());
  const old=Object.fromEntries(BOOT.subjects.map(s=>[s.code,s.version+s.updated+s.count]));BOOT.subjects=b.subjects;
  for(const s of b.subjects) if(old[s.code]!==s.version+s.updated+s.count){delete BANKS[s.code];delete VIEW[s.code];if(s.code===CODE){const d=DLG;await openSubject(CODE,true);DLG=d;}}
}
async function restart(){
  UP={busy:true,text:"Restarting"};render(true);
  await post("/api/state",SAVED).catch(()=>{});await post("/api/restart").catch(()=>{});
  for(let i=0;i<60;i++){await new Promise(r=>setTimeout(r,500));try{if((await fetch("/api/ping")).ok&&i>1) return location.reload();}catch(e){}}
  UP={busy:false,error:"The app didn't come back by itself. Close this window and start it again.",pick:new Set()};render(true);
}

/* ─── events ──────────────────────────────────────────────── */
function onAct(e){
  e.stopPropagation();
  const el=e.currentTarget,act=el.dataset.act,v=el.dataset.val,q=S.queue?S.queue[S.idx]:null,A=()=>S.ans[S.idx]=S.ans[S.idx]||{};
  const flip=(set,k)=>set.has(k)?set.delete(k):set.add(k);
  switch(act){
    case "theme":setTheme(curTheme()==="light"?"dark":"light");return render(true);
    case "menu":MENU=!MENU;return render(true);
    case "library":LIB=true;MENU=false;PICK=null;return render();
    case "subject":return el.dataset.code===CODE&&BANK?(MENU=LIB=false,render(true)):openSubject(el.dataset.code);
    case "updates":return openUpdates();
    case "close":DLG=null;return render(true);
    case "upcheck":return openUpdates();
    case "upapp":UP.pickApp=!UP.pickApp;return render(true);
    case "upsub":flip(UP.pick,el.dataset.code);return render(true);
    case "upall":{const c=UP.result.subjects.filter(s=>s.state==="update"||s.state==="new").map(s=>s.code);UP.pick=new Set(c.every(k=>UP.pick.has(k))?[]:c);return render(true);}
    case "upgo":{
      const apk=UP.pickApp&&UP.result.kind==="android";
      if(apk) post("/api/open",{url:UP.result.apk});
      const app=UP.pickApp&&!apk,subjects=[...UP.pick];
      if(!app&&!subjects.length) return;
      UP.busy=true;UP.text="Updating";UP.done=UP.total=0;UP.messages=null;render(true);
      return post("/api/update/apply",{app,subjects}).then(()=>pollUpdate(false));}
    case "restart":return restart();
    case "tsource":F.source=v;return render(true);
    case "tsub":{const d=TAXO[+el.dataset.d];flip(F.topics,d.k+SEP+d.subs[+el.dataset.s]);return render(true);}
    case "tdom":{const d=TAXO[+el.dataset.d],k=d.subs.map(s=>d.k+SEP+s),all=k.every(x=>F.topics.has(x));k.forEach(x=>all?F.topics.delete(x):F.topics.add(x));return render(true);}
    case "xdom":flip(OPEN,TAXO[+el.dataset.d].k);return render(true);
    case "topicall":F.topics=new Set(ALL_TKEYS);return render(true);
    case "topicnone":F.topics=new Set();return render(true);
    case "topicexp":OPEN.size===TAXO.length?OPEN.clear():TAXO.forEach(d=>OPEN.add(d.k));return render(true);
    case "ttype":flip(F.types,v);return render(true);
    case "tcheck":flip(F.checks,v);return render(true);
    case "tcase":flip(F.cases,v);return render(true);
    case "caseall":F.cases=new Set(CASES.map(c=>c.id));return render(true);
    case "caseoff":F.cases=new Set();return render(true);
    case "tshuffle":per().shuffleOpts=!per().shuffleOpts;return render(true);
    case "moreall":F.types=new Set(types());F.checks=new Set(checks());return render(true);
    case "start":{
      if(!filtered().length) return dialog("No questions in scope",`<p class="sub">Nothing matches those filters. Widen the topic scope or reset the filters.</p>`);
      const p=per().session,go=()=>{el.dataset.mode==="end"?initEndless():initStandard(parseInt(el.dataset.n,10));DLG=null;PICK=null;render();};
      if(S.screen==="home"&&p&&Object.keys(p.done||{}).length+(p.tot||0)>0&&restoreSession()){
        startNew=go;return dialog("Start a new quiz?",`<p class="sub">Your quiz in progress will be replaced.</p>`,`<button class="btn" data-act="close">Cancel</button><button class="btn" data-act="resume">Continue the old one</button><button class="btn btn-primary" data-act="startnew">Start new</button>`);}
      return go();}
    case "startnew":return startNew&&startNew();
    case "resume":{const s=restoreSession();DLG=null;if(s)S=s;return render();}
    case "discard":delete per().session;return render(true);
    case "jump":return doJump();
    case "home":S={screen:"home"};JUMP.err="";PICK=null;MENU=false;return render();
    case "pick":{const a=A(),c=el.dataset.cid;a.sel=a.sel||[];if(q.type!=="multi-select")a.sel=[c];else a.sel=a.sel.includes(c)?a.sel.filter(x=>x!==c):[...a.sel,c];return render(true);}
    case "openpick":PICK=PICK===el.dataset.p?null:el.dataset.p;return render(true);
    case "match":{const a=A();a.map=a.map||{};a.map[el.dataset.p]=el.dataset.cid;const nx=q.prompts.find(p=>!a.map[p.id]);PICK=nx?nx.id:null;return render(true);}
    case "pickorder":{const a=A();a.seq=[...(a.seq||[]),el.dataset.cid];return render(true);}
    case "unpick":{const a=A();a.seq=(a.seq||[]).filter(x=>x!==el.dataset.cid);return render(true);}
    case "submit":S.done[S.idx]=true;PICK=null;if(S.mode==="endless")tally(grade(q,S.ans[S.idx]));return render(true);
    case "next":S.idx++;PICK=null;return render();
    case "prev":S.idx--;PICK=null;return render();
    case "goto":S.screen="quiz";S.idx=parseInt(el.dataset.i,10);S.fromResults=true;return render();
    case "results":S.screen="results";return render();
    case "finish":{
      const left=S.queue.length-Object.keys(S.done).length;
      if(left&&!S.fromResults) return dialog("Finish now?",`<p class="sub">${plural(left,"question")} not submitted yet. They count as wrong.</p>`,`<button class="btn" data-act="close">Keep going</button><button class="btn btn-primary" data-act="finish2">Finish</button>`);
      S.fromResults=true;S.screen="results";return render();}
    case "finish2":DLG=null;S.fromResults=true;S.screen="results";return render();
    case "retry":initStandard(S.queue.length);return render();
    case "endsession":S.screen="endless-results";return render();
    case "enext":S.idx++;if(S.idx>=S.queue.length){S.round++;S.queue=byCase(shuffle(filtered())).map(x=>prep(x));S.idx=0;}S.ans={};S.done={};PICK=null;return render();
  }
}
let startNew=null;
function tally(ok){S.tot++;if(ok){S.corr++;S.streak++;if(S.streak>S.best){S.best=S.streak;if(S.best>(per().best||0))per().best=S.best;}}else S.streak=0;}

document.addEventListener("click",e=>{
  if(MENU&&!e.target.closest(".menu-wrap")){MENU=false;render(true);}
  const a=e.target.closest("a[href^='https:']");
  if(a&&BOOT.platform==="android"){e.preventDefault();post("/api/open",{url:a.href});}
});
document.addEventListener("keydown",e=>{
  if(e.key==="Escape"&&(MENU||DLG||PICK)) return window.goBack();
  if((e.key==="Enter"||e.key===" ")&&e.target.matches&&e.target.matches("[role=button][data-act]")){e.preventDefault();return e.target.click();}
  if(MENU&&(e.key==="ArrowDown"||e.key==="ArrowUp")){
    const it=[...app.querySelectorAll(".menu-item")],i=it.indexOf(document.activeElement);e.preventDefault();it[(i+(e.key==="ArrowDown"?1:it.length-1))%it.length].focus();}
});

(async()=>{
  try{BOOT=await fetch("/api/boot").then(r=>r.json());}
  catch(e){app.innerHTML=`<p class="empty">The app's background part isn't running. Close this window and start Cert Quiz again.</p>`;return;}
  SAVED=BOOT.state||{};document.documentElement.dataset.theme=SAVED.theme==="light"?"light":"dark";
  if(BOOT.platform!=="android") new EventSource("/api/alive");
  if(SAVED.subject&&subj(SAVED.subject)) await openSubject(SAVED.subject);else render();
})();
