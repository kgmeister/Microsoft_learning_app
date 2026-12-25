"""The real app in a real browser: every question is answered with its key, and the main flows are clicked through."""
import json, os, subprocess, sys, urllib.error, urllib.request
from pathlib import Path
import pytest
pw = pytest.importorskip("playwright.sync_api")
ROOT = Path(__file__).resolve().parents[1]
BANKS = Path(os.environ.get("CERTQUIZ_BANKS", ROOT / "Question_banks"))

@pytest.fixture(scope="module")
def url(tmp_path_factory):
    env = dict(os.environ, CERTQUIZ_DATA=str(tmp_path_factory.mktemp("data")), CERTQUIZ_BANKS=str(BANKS))
    p = subprocess.Popen([sys.executable, str(ROOT / "src/app.py"), "--no-window", "--port", "8411"], env=env, stdout=subprocess.PIPE, text=True)
    yield p.stdout.readline().strip(); p.kill()

@pytest.fixture(scope="module")
def browser():
    with pw.sync_playwright() as p:
        b = p.chromium.launch(); yield b; b.close()

@pytest.fixture
def page(browser, url):
    c = browser.new_context(viewport={"width": 1100, "height": 900}); pg = c.new_page(); errs = []
    pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    pg.goto(url); pg.wait_for_selector(".lib,.bank-strip"); yield pg
    c.close(); assert errs == []

def test_server_refuses_strangers(url):
    base = url.split("/?")[0]
    def status(**k):
        try: return urllib.request.urlopen(urllib.request.Request(**k)).status
        except urllib.error.HTTPError as e: return e.code
    assert status(url=base + "/api/boot") == 200
    assert status(url=base + "/api/boot", headers={"Host": "evil.example"}) == 403
    assert status(url=base + "/api/state", data=b"{}", method="POST") == 403
    assert status(url=base + "/bank/AZ-305/../../src/app.py") == 404 and status(url=base + "/bank/AZ-305/%2e%2e/%2e%2e/src/app.py") == 404
    assert status(url=base + "/..%2fapp.py") == 404

@pytest.mark.parametrize("code", sorted(p.parent.name for p in BANKS.glob("*/*.json")))
def test_every_question_grades_and_renders(page, code):
    page.evaluate("c => openSubject(c)", code); page.wait_for_selector(".bank-strip")
    r = page.evaluate("""() => { const bad=[]; const key=(q,alt)=>q.type==='matching'?{map:Object.fromEntries(q.prompts.map(p=>[p.id,alt&&p.dump_alt||p.answer]))}
        :q.type==='ordering'?{seq:alt?q.dump_alt:orderWant(q)}:{sel:alt?q.dump_alt:q.choices.filter(c=>c.correct).map(c=>c.id)};
      for(const raw of BANK.questions){ const q=prep(raw), k=key(q);
        if(keyMatch(q,k)!=='key'||!answered(q,k)) bad.push(q.id+' key');
        if(hasAlt(q)&&keyMatch(q,key(q,true))!=='alt') bad.push(q.id+' alt');
        if((q.also_orders||[]).some(s=>keyMatch(q,{seq:s})!=='key'||s.length!==orderWant(q).length)) bad.push(q.id+' also_orders');
        const wrong=q.type==='matching'?{map:{}}:q.type==='ordering'?{seq:[...orderWant(q)].reverse()}:{sel:[]};
        if(keyMatch(q,wrong)!==null) bad.push(q.id+' wrong answer scores');
        S={screen:'quiz',mode:'lookup',queue:[q],idx:0,ans:{},done:{}}; let h=renderQuiz();
        if(/dump_alt|two answers accepted|corrected|undefined|\\[object/i.test(h.replace(/<button class="pickbtn[\\s\\S]*/,''))&&!/corrected|undefined/i.test(q.stem+JSON.stringify(q.choices.map(c=>c.text)))) bad.push(q.id+' leaks before submit');
        S.ans[0]=k; S.done[0]=true; h=renderQuiz();
        if(!h.includes('✓ Correct')||(/undefined/.test(JSON.stringify(raw))?/\\[object/:/undefined|\\[object/).test(h.replace(/<[^>]*>/g,' '))) bad.push(q.id+' result page');
        const d=document.createElement('div'); d.innerHTML=h; d.querySelectorAll('code').forEach(x=>x.remove()); if(/\\*\\*|&lt;q|<q>/.test(d.textContent)) bad.push(q.id+' raw markup: '+d.textContent.match(/.{20}(?:\\*\\*|<q>).{20}/)); }
      S={screen:'home'}; render(); return bad; }""")
    assert r == []

@pytest.mark.parametrize("code", sorted(p.parent.name for p in BANKS.glob("*/assets")))
def test_images_load(page, code):
    page.evaluate("c => openSubject(c)", code); page.wait_for_selector(f'[data-act=menu]:has-text("{code}")')
    bad = page.evaluate("""async c=>{const f=new Set();JSON.stringify(BANK).replace(/\\]\\((assets\\/[^)]+)\\)/g,(m,a)=>f.add(a));const bad=[];
      for(const a of f){const i=new Image();i.src='/bank/'+c+'/'+a;try{await i.decode();}catch(e){bad.push(a);}}return [f.size,bad];}""", code)
    assert bad[0] > 0 and bad[1] == []

def test_switching_subjects_keeps_each_quiz(page):
    page.evaluate("openSubject('AZ-104')"); page.wait_for_selector('[data-act=menu]:has-text("AZ-104")')
    page.click('[data-act=start][data-n="10"]'); page.wait_for_selector(".qcard"); stem = page.inner_text(".stem")
    page.click('[data-act=menu]'); page.click('.menu-item[data-code="GH-600"]'); page.wait_for_selector('[data-act=menu]:has-text("GH-600")')
    assert page.is_visible(".bank-strip")
    page.click('[data-act=menu]'); page.click('.menu-item[data-code="AZ-104"]'); page.wait_for_selector('[data-act=menu]:has-text("AZ-104")')
    assert page.inner_text(".stem") == stem

def test_home_button_and_back(page):
    page.evaluate("openSubject('AZ-104')"); page.wait_for_selector('[data-act=menu]:has-text("AZ-104")'); page.evaluate("S={screen:'home'};render()")
    page.click('[data-act=library]'); assert page.locator(".lib .card").count() == len(list(BANKS.glob("*/*.json")))
    page.click('.lib .card[data-code="AZ-104"]'); page.click('[data-act=start][data-n="10"]'); page.wait_for_selector(".qcard"); stem = page.inner_text(".stem")
    page.click('[data-act=library]'); assert page.is_visible('.lib .card[data-code="AZ-104"] .going')
    page.click('.lib .card[data-code="GH-600"]'); page.wait_for_selector('[data-act=menu]:has-text("GH-600")'); page.click('[data-act=library]')
    page.click('.lib .card[data-code="AZ-104"]'); page.wait_for_selector(".qcard"); assert page.inner_text(".stem") == stem
    page.evaluate("goBack()"); assert page.is_visible(".bank-strip"); page.evaluate("goBack()"); assert page.is_visible(".lib")      # Android's back button

def test_quiz_survives_a_restart(page):
    page.evaluate("openSubject('AI-103')"); page.wait_for_selector('[data-act=menu]:has-text("AI-103")')
    page.click('[data-act=start][data-n="10"]'); page.wait_for_selector(".qcard")
    page.evaluate("()=>{S.ans[0]={sel:['c1']};S.done[0]=true;S.idx=1;render();}"); ids = page.evaluate("S.queue.map(q=>q.id)")
    page.wait_for_timeout(600); page.reload(); page.wait_for_selector(".resume")
    page.click(".resume [data-act=resume]"); assert page.evaluate("S.queue.map(q=>q.id)") == ids and page.evaluate("S.idx") == 1
    for _ in range(8): page.click('[data-act=next]')
    page.click('[data-act=finish]'); page.click('[data-act=finish2]'); assert "of 10 correct" in page.inner_text(".score-sub")

def test_endless_and_filters(page):
    page.evaluate("openSubject('AZ-305')"); page.wait_for_selector('[data-act=menu]:has-text("AZ-305")'); page.click('[data-act=topicnone]')
    page.click('[data-act=tdom][data-d="1"]'); n = page.evaluate("filtered().length"); assert 0 < n < 340
    page.click('[data-act=start][data-mode=end]'); page.wait_for_selector(".estats"); assert page.evaluate("S.queue.length") == n
    page.click('[data-act=endsession]'); assert page.is_visible(".score-hero")

@pytest.mark.parametrize("code", sorted(p.parent.name for p in BANKS.glob("*/*.json")))
def test_case_study_filter(page, code):
    """One case study, a few or all of them: the pool is exactly their questions, and a quiz keeps each case study's set together."""
    bank = json.loads((BANKS / code / f"{code}.json").read_text(encoding="utf-8")); want = {}
    for q in bank["questions"]:
        if q.get("case"): want[q["case"]] = want.get(q["case"], 0) + 1
    sets = lambda ids: sorted(c for c in ids for _ in range(want[c])); tick = lambda c: page.click(f'[data-act=tcase][data-val="{c}"]')
    page.evaluate("c => openSubject(c)", code); page.wait_for_selector(".bank-strip"); page.evaluate("()=>{delete per().session;render();}")   # an earlier test's quiz
    pool = lambda: sorted(page.evaluate("filtered().map(q=>q.case||'')")); label = lambda: page.inner_text(".panel:has(.case-list) .panel-count")
    if not want: assert page.locator(".case-list").count() == 0; return     # a subject without case studies has no panel
    assert page.locator("[data-act=tcase]").count() == len(want) and len(pool()) == len(bank["questions"]) and "Filter off" in label()
    for c in want:                                                          # one at a time
        tick(c); assert pool() == sets([c]) and bank["cases"][c]["title"] in label() and f"{want[c]} question" in label(); tick(c)
    few = list(want)[:2]
    for c in few: tick(c)
    assert pool() == sets(few)                                              # a few
    if len(want) > 1: page.click("[data-act=caseall]"); assert "All case studies" in label()
    assert pool() == sets(want)                                             # all
    page.click('[data-act=start][data-n="9999"]'); page.wait_for_selector(".qcard"); seq = page.evaluate("S.queue.map(q=>q.case)")
    assert sorted(seq) == sets(want) and sum(i == 0 or c != seq[i - 1] for i, c in enumerate(seq)) == len(want)
    page.click("[data-act=home]"); page.click(".resume [data-act=discard]")
    if len(want) > 1: page.click("[data-act=caseoff]")
    else: tick(few[0])
    assert len(pool()) == len(bank["questions"]) and "Filter off" in label()

@pytest.mark.parametrize("code", ["AZ-305", "AZ-700", "GH-300", "AB-400"])
@pytest.mark.parametrize("w", [360, 390, 820])
def test_no_sideways_scrolling(browser, url, w, code):
    c = browser.new_context(viewport={"width": w, "height": 800}); pg = c.new_page(); pg.goto(url); pg.wait_for_selector(".lib,.bank-strip")
    pg.evaluate("c => openSubject(c)", code); pg.wait_for_selector(f'[data-act=menu]:has-text("{code}")')
    wide = pg.evaluate("""()=>{const bad=[];for(const raw of BANK.questions){const q=prep(raw);S={screen:'quiz',mode:'lookup',queue:[q],idx:0,ans:{},done:{0:true}};render();
      if(document.documentElement.scrollWidth>innerWidth+1)bad.push(q.id);}S={screen:'home'};render();if(document.documentElement.scrollWidth>innerWidth+1)bad.push('home');
      F.cases=new Set(CASES.map(c=>c.id));render();if(document.documentElement.scrollWidth>innerWidth+1)bad.push('home, case studies ticked');return bad;}""")
    c.close(); assert wide == []
