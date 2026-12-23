"""Click through the Updates screen against the pretend GitHub of test_updater.py."""
import json
import pytest
pw = pytest.importorskip("playwright.sync_api")
import banks, server, updater
from test_updater import world  # noqa: F401  (fixture)

def full_bank(code, version, n):
    q = lambda i: {"id": f"{code}-{i}", "number": i, "type": "single-select", "source": "levelup", "stem": f"Question {i} of {code} v{version}?", "correct_count": 1,
                   "choices": [{"id": "c1", "text": "Yes it is", "correct": True, "exp": "<b>Correct.</b>"}, {"id": "c2", "text": "No", "correct": False, "exp": "<b>Wrong.</b>"}],
                   "topic_group": "D", "topic": "T", "verification": "confirmed", "answer": "**Yes.**", "sources": []}
    return json.dumps({"schema": 1, "code": code, "title": f"Title {code}", "cert": "C", "emoji": "", "version": version, "updated": "2026-01-01", "cases": {}, "held": [],
                       "exam": {"minutes": 100, "questions": "40-60", "skills_as_of": "2026"}, "links": [], "sources": [{"key": "levelup", "label": "L", "note": ""}],
                       "domains": [{"name": "D", "weight": "100%", "topics": ["T"]}], "questions": [q(i + 1) for i in range(n)]})

def test_update_one_subject_from_the_screen(world, monkeypatch, tmp_path):
    for root, v, n in ((world.pc, 1, 3), (world.gh, 2, 8)):
        for c in ("AZ-305", "AZ-104"): (root / "Question_banks" / c / f"{c}.json").write_text(full_bank(c, v, n))
    world.put(world.gh, "AI-200", 1); (world.gh / "Question_banks/AI-200/AI-200.json").write_text(full_bank("AI-200", 1, 4))
    (world.gh / "src/app.py").write_text("x = 2\n"); world.publish("1.00.5")
    monkeypatch.setattr(server, "DATA_DIR", tmp_path); monkeypatch.setattr(server, "STATE_FILE", tmp_path / "state.json")
    a = server.App(); s = server.start(a, 8421)
    with pw.sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 900, "height": 900}); errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(f"http://127.0.0.1:{a.port}/?k={a.key}"); pg.click('[data-code="AZ-305"]'); pg.wait_for_selector(".bank-strip"); assert "3" in pg.inner_text(".bank-chip")
        pg.click("[data-act=updates]"); pg.wait_for_selector(".up"); on = lambda: pg.eval_on_selector_all(".up.on", "e=>e.map(x=>x.dataset.code||'app')")
        assert on() == ["app", "AZ-104", "AZ-305"]                              # what you have is ticked, a new subject isn't
        pg.screenshot(path=str(tmp_path / "updates.png"))
        pg.click('.up[data-act=upapp]'); pg.click('.up[data-code="AZ-104"]'); assert on() == ["AZ-305"]
        pg.click("[data-act=upgo]"); pg.wait_for_selector("text=AZ-305: version 2 installed"); pg.wait_for_selector('.up[data-code="AZ-305"] .pill.ok')
        assert banks.installed()["AZ-305"]["version"] == 2 and banks.installed()["AZ-104"]["version"] == 1 and (world.pc / "app/app.py").read_text() == "x = 1\n"
        pg.click("[data-act=close]"); assert "8" in pg.inner_text(".bank-chip")    # the open subject shows its new questions at once
        pg.click("[data-act=updates]"); pg.wait_for_selector(".up"); pg.click('.up[data-code="AZ-104"]'); pg.click("[data-act=upgo]")
        pg.wait_for_selector("[data-act=restart]"); assert (world.pc / "app/app.py").read_text() == "x = 2\n"
        import shutil; shutil.copy(tmp_path / "updates.png", "/tmp/updates.png")
        world.publish("1.00.6"); pg.reload(); pg.wait_for_selector("[data-act=updates]"); pg.click("[data-act=updates]"); pg.wait_for_selector(".up")   # same app, new release number
        assert "newest app" in pg.inner_text(".up[data-act=upapp]") and "1.00.6 only changed question banks" in pg.inner_text(".up[data-act=upapp]")
        assert "Only subjects with something new can be ticked" in pg.inner_text(".dlg"); pg.screenshot(path="/tmp/updates2.png")
        assert errs == []; b.close()
    s.shutdown()
