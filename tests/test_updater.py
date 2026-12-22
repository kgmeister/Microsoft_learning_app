"""The updater against a pretend GitHub: nothing here goes online."""
import json, shutil
from pathlib import Path
import pytest
import banks, updater

def bank(code, version, n=2, extra=""):
    return json.dumps({"schema": 1, "code": code, "title": "T" + extra, "cert": "C", "emoji": "", "version": version, "updated": "2026-01-01",
                       "exam": {}, "questions": [{"id": i} for i in range(n)]}).encode()

@pytest.fixture
def world(tmp_path, monkeypatch):
    """A portable copy in tmp/pc and a repository in tmp/gh; `publish()` makes the repository's state the latest release."""
    pc, gh = tmp_path / "pc", tmp_path / "gh"
    for d in (pc / "app", pc / "data", pc / "Question_banks", gh / "src", gh / "Question_banks"): d.mkdir(parents=True)
    for r in (pc / "app", gh / "src"):
        (r / "app.py").write_text("x = 1\n"); (r / "old.py").write_text("gone = 1\n"); (r / "VERSION").write_text("1.00\n")
    def put(root, code, version, **k):
        d = root / "Question_banks" / code; (d / "assets").mkdir(parents=True, exist_ok=True)
        (d / f"{code}.json").write_bytes(bank(code, version, **k)); (d / "assets" / "a b.png").write_bytes(b"img%d" % version)
    for r in (pc, gh): put(r, "AZ-305", 1); put(r, "AZ-104", 1)
    monkeypatch.setattr(updater, "APP_DIR", pc / "app"); monkeypatch.setattr(updater, "DATA_DIR", pc / "data")
    monkeypatch.setattr(updater, "BANKS_DIR", pc / "Question_banks"); monkeypatch.setattr(updater, "BACKUP_DIR", pc / "data" / "update_backup")
    monkeypatch.setattr(updater, "BUILD_INFO", pc / "app" / "build_info.json"); monkeypatch.setattr(updater, "CONFIG_FILE", pc / "data" / "c.json")
    monkeypatch.setattr(banks, "BANK_ROOTS", [pc / "Question_banks"]); monkeypatch.setattr(updater, "is_git_checkout", lambda: False)
    class W: pass
    w = W(); w.pc, w.gh, w.put, w.asked, w.tamper = pc, gh, put, [], None
    def publish(version="1.00.2", apk=True):
        m = {"version": version, "commit": "c0ffee", "app": {"files": updater.tree(gh / "src")}, "banks": {}}
        for d in (gh / "Question_banks").iterdir():
            b = json.loads((d / f"{d.name}.json").read_text())
            m["banks"][d.name] = {"title": b["title"], "version": b["version"], "updated": b["updated"], "count": len(b["questions"]), "schema": b["schema"], "files": updater.tree(d)}
        w.manifest = m
    def get(url, accept="*/*"):
        w.asked.append(url)
        if url.endswith("/releases/latest"):
            return json.dumps({"published_at": "2026-01-02T00:00:00Z", "assets": [{"name": "manifest.json", "url": "https://api.github.com/m", "browser_download_url": ""},
                                                                              {"name": "CertQuiz.apk", "url": "", "browser_download_url": "https://github.com/x/CertQuiz.apk"}]}).encode()
        if url == "https://api.github.com/m": return json.dumps(w.manifest).encode()
        from urllib.parse import unquote
        rel = unquote(url.split("/c0ffee/")[1]); data = (gh / rel).read_bytes()
        return data + b"!" if w.tamper == rel else data
    monkeypatch.setattr(updater, "_get", get); w.publish = publish; publish()
    return w

states = lambda i: {s["code"]: s["state"] for s in i["subjects"]}

def test_up_to_date(world):
    i = updater.check()
    assert i["app"] == "current" and states(i) == {"AZ-104": "current", "AZ-305": "current"} and i["kind"] == "portable"

def test_only_the_chosen_subject_changes(world):
    world.put(world.gh, "AZ-305", 2, n=5); world.put(world.gh, "AZ-104", 2); world.put(world.gh, "AI-200", 1); world.publish()
    i = updater.check(); assert states(i) == {"AZ-104": "update", "AZ-305": "update", "AI-200": "new"} and i["app"] == "current"
    r = updater.apply(i, False, ["AZ-305"]); assert not r["restart"] and "AZ-305" in r["messages"][0]
    assert states(updater.check()) == {"AZ-104": "update", "AZ-305": "current", "AI-200": "new"}
    assert banks.installed()["AZ-305"]["count"] == 5
    b = next((world.pc / "data" / "update_backup").glob("*/Question_banks/AZ-305"))
    assert json.loads((b / "AZ-305.json").read_text())["version"] == 1 and (b / "assets" / "a b.png").read_bytes() == b"img1"

def test_new_subject_and_removed_image(world):
    world.put(world.gh, "AI-200", 1); (world.gh / "Question_banks/AZ-305/assets/a b.png").unlink(); world.put(world.gh, "AZ-104", 2); world.publish()
    updater.apply(updater.check(), False, ["AI-200", "AZ-305"])
    assert "AI-200" in banks.installed() and not (world.pc / "Question_banks/AZ-305/assets/a b.png").exists()

def test_app_update_leaves_subjects_alone(world):
    (world.gh / "src/app.py").write_text("x = 2\n"); (world.gh / "src/old.py").unlink(); (world.gh / "src/web").mkdir(); (world.gh / "src/web/n.js").write_text("n")
    world.put(world.gh, "AZ-305", 2); world.publish("1.00.9")
    i = updater.check(); assert i["app"] == "update"
    r = updater.apply(i, True, []); assert r["restart"]
    assert (world.pc / "app/app.py").read_text() == "x = 2\n" and not (world.pc / "app/old.py").exists() and (world.pc / "app/web/n.js").exists()
    i = updater.check(); assert i["app"] == "current" and i["version"] == "1.00.9" and states(i)["AZ-305"] == "update"

@pytest.mark.parametrize("what", ["Question_banks/AZ-305/AZ-305.json", "src/app.py"])
def test_damaged_download_changes_nothing(world, what):
    before = {p: p.read_bytes() for p in world.pc.rglob("*") if p.is_file()}
    world.put(world.gh, "AZ-305", 2); (world.gh / "src/app.py").write_text("x = 2\n"); world.publish(); world.tamper = what
    with pytest.raises(updater.UpdateError, match="hash"): updater.apply(updater.check(), what.startswith("src"), [] if what.startswith("src") else ["AZ-305"])
    assert {p: p.read_bytes() for p in world.pc.rglob("*") if p.is_file()} == before

def test_app_that_does_not_compile_is_refused(world):
    (world.gh / "src/app.py").write_text("def broken(:\n"); world.publish()
    with pytest.raises(updater.UpdateError, match="compile"): updater.apply(updater.check(), True, [])
    assert (world.pc / "app/app.py").read_text() == "x = 1\n"

def test_unsafe_paths_are_refused(world):
    world.manifest["banks"]["AZ-305"]["files"]["../../evil.py"] = "0" * 40
    with pytest.raises(updater.UpdateError, match="unsafe"): updater.apply(updater.check(), False, ["AZ-305"])

def test_newer_local_bank_and_newer_format(world):
    world.put(world.pc, "AZ-305", 7); world.manifest["banks"]["AZ-104"]["schema"] = 99
    assert states(updater.check()) == {"AZ-305": "ahead", "AZ-104": "needs-app"}
    with pytest.raises(updater.UpdateError, match="newer app"): updater.apply(updater.check(), False, ["AZ-104"])

def test_token_is_not_sent_to_another_host():
    import urllib.request
    h = updater._KeepTokenHome(); r = urllib.request.Request("https://api.github.com/a", headers={"Authorization": "Bearer x"})
    assert not h.redirect_request(r, None, 302, "", {}, "https://objects.githubusercontent.com/a").has_header("Authorization")
    assert h.redirect_request(r, None, 302, "", {}, "https://api.github.com/b").has_header("Authorization")

def test_hash_is_gits():
    assert updater.blob_sha(b"hello\n") == "ce013625030ba8dba906f756967f9e9ca394464a"

def test_android_prefers_the_newer_copy(world, monkeypatch, tmp_path):
    dl = tmp_path / "dl"; monkeypatch.setattr(banks, "BANK_ROOTS", [dl, world.pc / "Question_banks"])
    d = dl / "AZ-305"; d.mkdir(parents=True); (d / "AZ-305.json").write_bytes(bank("AZ-305", 3))
    assert banks.installed()["AZ-305"]["dir"] == str(d)
    world.put(world.pc, "AZ-305", 4); assert banks.installed()["AZ-305"]["version"] == 4
