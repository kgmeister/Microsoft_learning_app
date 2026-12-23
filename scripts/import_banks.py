#!/usr/bin/env python3
"""One-time import (2026-12-23): legacy/question-bank-sources/ -> one de-duplicated file per subject.

    python scripts/import_banks.py OUT_DIR      -> OUT_DIR/<code>.json  (answers as the sources had them, ungrounded)

Kept for provenance: it documents which source question went where and why. Question_banks/<code>/<code>.json is the
source of truth from then on. Never run this over Question_banks/: it would drop the Microsoft Learn grounding."""
import json, re, sys
from collections import defaultdict
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from bank_sources import parse_md, norm
from subjects import SUBJECTS

RAW = Path(__file__).resolve().parents[1] / "legacy" / "question-bank-sources"
ORDER = ["AZ-305", "AZ-104", "AI-200", "AI-103", "AB-100", "GH-600", "AZ-700", "GH-300"]

# ---------------------------------------------------------------- duplicates found by reading, beyond exact matches
# {kept: [merged into it]}. "S2-6" = MS Level Up set 2 question 6, "J-19" = AZ-305-partial.json number 19.
MERGE = {
    "AI-200": {"S1-11": ["S2-6"]},
    "AI-103": {"J-83": ["J-115"], "J-25": ["J-172"], "J-67": ["J-158"], "J-38": ["J-98"]},
    "AB-100": {"J-27": ["J-118", "J-80", "J-116"], "J-68": ["J-119"],            # monitoring: Application Insights / Analytics tab
               "J-49": ["J-113", "J-21"], "J-58": ["J-114"], "J-72": ["J-120", "J-30"]},
    "GH-600": {"S1-25": ["S1-30"], "S2-20": ["S1-33"],      # same table with and without the case study; malformed pair
               "J-65": ["J-50"]},                           # one question, and only J-65 names its branches right
    "AZ-305": {
        "S1-27": ["S1-32"], "S1-35": ["S1-50"],
        "J-123": ["J-107"], "J-19": ["J-39"], "J-59": ["J-213"], "J-60": ["J-214"], "J-162": ["J-319", "J-294"],
        "J-196": ["J-249"],      # J-26 and J-199 stay apart: "virtual nodes" and "Virtual Kubelet ACI" are different answers
        # The next four are one question each, printed 10-20 times with the distractors redrawn. One copy is kept for
        # every different correct answer.
        "J-86": ["J-250", "J-243", "J-160", "J-154", "J-197", "J-168", "J-205", "J-47", "J-172"],             # Premium
        "J-141": ["J-138", "J-103", "J-120", "J-225", "J-226", "J-151", "J-46", "J-55"],            # Business Critical
        "J-8": ["J-104", "J-54", "J-207", "J-82"],                                                        # Activity Log
        "J-267": ["J-284", "J-125", "J-89", "J-122", "J-274", "J-12", "J-175"],                          # Log Analytics
        "J-136": ["J-223", "J-271", "J-144", "J-185", "J-183", "J-263"],                      # entitlement management
        "J-270": ["J-166", "J-171"],                                                        # supported account types
        "J-149": ["J-42", "J-158", "J-57", "J-72", "J-108", "J-105", "J-276", "J-181", "J-25"],            # Service Bus
        "J-186": ["J-212", "J-48", "J-134", "J-211", "J-217", "J-264", "J-153", "J-268"],               # Queue Storage
    },
}
JSON_BANK = {"AZ-305": "AZ-305-partial.json", "AZ-104": "AZ-104.json", "AI-200": "AI-200-partial.json", "AI-103": "AI-103-partial.json", "AB-100": "AB-100-partial.json",
             "AZ-700": "AZ-700.json", "GH-300": "GH-300.json", "GH-600": "GH-600-partial.json"}
# Case-study questions the scrape left without their case (the text is in the same file, on their siblings).
CASE_OF = {"AZ-305": {"litware": [27, 34, 65, 107, 111, 118, 123, 219, 251, 288, 289],
           "fabrikam": [44, 66, 198, 235, 275], "contoso": [16, 67, 81, 90, 127, 155, 182, 216]},
           "AZ-104": {"adatum": [79, 196, 197, 198, 199, 200, 201]},
           "AI-200": {"fabrikam": [6, 7, 8, 9, 10, 38, 39, 105, 106, 127], "proseware": [25, 26, 27, 40, 41, 86, 89, 103, 121, 128]},
         "AI-103": {"contoso": [23, 24, 25, 26, 27, 28, 29, 66, 67, 68, 158, 172]},
           "AB-100": {"contoso": [6, 7, 37, 73], "fabrikam": [5, 67, 69, 86, 93]},
           # 104, 133, 161, 246, 258, 312 and 320 came without the link: 104 and 161 repeat the Contoso case (same pictures) in their own text
           "AZ-700": {"litware": [26, 54, 106, 133, 182, 188, 226, 258, 277, 312, 335], "proseware": list(range(42, 53)), "contoso": [104, 161, 246, 266, 320, 352, 360, 387]},
           # 13, 42, 57 and 61 came without the link; 60 repeats the Contoso case in its own text. "contoso" is the MS Level Up case.
           "GH-600": {"contoso-ltd": [7, 8, 19, 42, 57, 60], "litware": [13, 15, 18, 30, 44, 53, 54, 61]}}
CASE_TITLE = {"litware": "Litware, Inc.", "fabrikam": "Fabrikam, Inc.", "contoso": "Contoso, Ltd.", "contoso-ltd": "Contoso, Ltd.", "adatum": "ADatum Corporation", "proseware": "Proseware, Inc."}
# Drag-and-drop that asks for an order; the rest are matching, or "pick these N" (UNORDERED).
SEQUENCE = {"AZ-305": {51, 233, 251}, "AZ-104": {18, 42, 110, 119, 139, 210, 253, 275, 284, 327, 350, 357, 362, 466, 526, 568}, "AI-103": {106, 110, 132, 141, 151},
            "AI-200": {5, 8, 37, 40, 62, 63, 67, 70, 83, 99, 102, 108, 117},
            "AZ-700": {12, 27, 33, 38, 39, 51, 53, 64, 65, 85, 106, 120, 138, 147, 149, 170, 183, 188, 202, 218, 280, 295, 332, 340, 363}, "GH-300": {124}, "GH-600": {53}}
UNORDERED = {"AZ-104": {223, 360}}
SLOT_LABELS = {("AZ-305", 6): ["First service (receives the events)", "Second service (writes to Azure Cosmos DB)"],
               ("AZ-104", 16): ["Blank 1", "Blank 2", "Blank 3"], ("AI-103", 40): ["Blank 1", "Blank 2"], ("AI-103", 77): ["Blank 1", "Blank 2"], ("AI-200", 60): ["Blank 1", "Blank 2"], ("AZ-700", 219): ["Blank 1", "Blank 2"],
               ("GH-600", 58): ["Blank 1", "Blank 2"], ("GH-600", 77): ["Blank 1"]}
NO_PICTURE = {("GH-600", n) for n in (13, 36, 57, 58)}      # it's already in the case study, or it's the answer area that the code sample replaces
TEMPLATE = {("GH-600", 1): [("    permissions:\n      {{p2}}\n", "    permissions:\n      {{p2}}   # for the generated files\n      {{p3}}   # for the pull request\n"), ("        {{p3}}\n        run", "        run")],
            ("GH-600", 51): [("  risk_reviewer:\n    runs-on: ubuntu-latest\n    steps:\n      - name: Run spec analyzer executor\n        run: ./executors/spec_analyzer.sh\n", "")],
            ("GH-600", 77): [('{"role": "system", "content": "Create an', '...\n  messages=[\n    {"role": "system", "content": "Create an'), ("plan.output_text},", "plan.output_text},\n    ...")]}
STEM = {("AZ-104", 79): "You implement the planned changes for cont2.\n\nWhat is the maximum number of additional access policies that you can create for cont2?",
        ("AZ-700", 104): "You are implementing the virtual network requirements for Vnet6.\n\nWhat is the minimum number of subnets and service endpoints that you should create?",
        ("AZ-700", 161): "Which virtual machines can VM1 and VM4 ping successfully before NSG10 and NSG11 are created?",
        ("GH-600", 11): "You have a GitHub repository that uses the following GitHub Copilot CLI command in a Bash script.\n\n```\n#!/usr/bin/env bash\nset -euo pipefail\n"
                        "PROMPT=\"Update dependencies, run tests, and open a pull request if changes are needed.\"\ncopilot --autopilot --yolo --max-autopilot-continues 10 -p \"$PROMPT\"\n```\n\n"
                        "For each of the following statements, select Yes if the statement is true. Otherwise, select No.",
        ("GH-600", 17): "You have a GitHub Copilot coding agent named CodeAgent. The .agent.md file of CodeAgent contains the following YAML frontmatter.\n\n```\n---\nname: CodeAgent\n"
                        "description: Performs repository analysis and code review tasks.\ntools: ['edit', 'execute', 'read', 'search']\n---\n```\n\n"
                        "You need to issue a GitHub Copilot CLI command that preserves execution velocity for read-only tasks by eliminating approval prompts for low-risk tools. The solution must ensure that "
                        "high-risk tools that can make changes remain available but still require explicit user approval before running.\n\nWhich command should you run?",
        ("GH-600", 42): "You are reviewing the logs of the multi-agent workflow used in repo2.\n\nFor each of the following statements, select Yes if the statement is true. Otherwise, select No.",
        ("GH-600", 60): "After App1 is upgraded to meet the technical requirements, you need to validate the output.\n\n"
                        "For each of the following statements, select Yes if the statement is true. Otherwise, select No.",
        ("GH-600", 73): "You have a custom agent profile named `test-agent.agent.md` with the following YAML frontmatter:\n\n```\n01  ---\n02  name: test-agent\n03  description: Custom agent description\n"
                        "04  tools: ['tool-a', 'tool-b']\n05  ---\n```\n\nIn the same repository, you have an MCP configuration file called `mcp.json`.\n\nYou need to make the GitHub Model Context Protocol (MCP) "
                        "server available for testing the agent. The solution must allow only the Copilot toolset.\n\nWhat should you do?",
        # asks for two resources and offers one of them (the local network gateway isn't among the options)
        ("AZ-700", 198): "You have an Azure virtual network and an on-premises datacenter.\n\nYou plan to establish a Site-to-Site VPN connection between the datacenter and the virtual network.\n\n"
                         "Which resource should be included in the plan?",
        # the two lab simulations: the task without the lab's sign-in text, the fields to fill in as drop-downs
        ("AZ-700", 254): "You are preparing to connect the on-premises network to VNET4 by using a Site-to-Site VPN. The VPN's on-premises endpoint will be created on a firewall named Firewall1.\n\n"
                         "The on-premises network has this configuration:\n\n- Internal address range: 10.10.0.0/16\n- Firewall1 internal IP address: 10.10.1.1\n- Firewall1 public IP address: 131.107.50.60\n\n"
                         "BGP is not used.\n\nYou must create the object that supplies the on-premises network's IP addressing configuration to the Site-to-Site VPN. "
                         "You don't need to create a virtual network gateway to finish this task.\n\nWhat should you create, and how should you configure it?",
        ("AZ-700", 273): "You have two virtual networks named VNET1 and VNET2 and a private DNS zone named contosoazure.\n\nYou must ensure that virtual machines on VNET1 and VNET2 are automatically included in the zone. "
                         "The solution must let virtual machines on VNET1 and VNET2 resolve the names of virtual machines on either virtual network.\n\nWhat should you add to the zone, and which setting should you enable?"}
SOURCE_NOTE = {("GH-600", 1): "The source shows the third gap on a step, where a workflow can't have permissions. It now sits under the job's permissions, with a comment on each line.",
               ("GH-600", 23): "The stem said rollout-bot.agent.md and every option rollout-bot.md. The stem now matches the options.",
               ("GH-600", 36): "The stem never named the language, so npm test and python -m unittest both fitted. It now says Node.js.",
               ("GH-600", 11): "The command was a picture with a line break missing. It's text now.",
               ("GH-600", 77): "The source has only part of the script and one of its gaps. The question now asks for that gap.",
               ("AZ-700", 198): "The source asks for two resources but offers only one of them, so the stem now asks for one.",
               ("AZ-700", 235): "The source asks for three actions but its key has two, and only two are needed. The stem now asks for two.",
               ("AZ-700", 254): "Was a lab simulation. The task and the values are the source's, the drop-downs (and their other choices) are ours.",
               ("AZ-700", 273): "Was a lab simulation. The task and the answer are the source's, the drop-downs (and their other choices) are ours."}
# "The answer is a picture": transcribed by hand from the images.
_YN = lambda *t: {"type": "matching", "choices": [("yes", "Yes"), ("no", "No")], "prompts": [(x, "no") for x in t]}
_PICK = lambda right, *o: {"type": "multi-select", "choices": list(o), "right": right}
ANSWER_AREA = {("AZ-104", 196): _YN("Admin1 can assign Attribute1 to Group1.", "Admin2 can assign Attribute1 to User1.", "Admin3 can assign Attribute1 to Group2."),
    ("AZ-104", 201): {"type": "dropdown", "blanks": [(k, a, ["Every hour", "Every 4 hours", "Every 6 hours", "Every 12 hours", "Daily"]) for k, a in (("cont1:", "Daily"), ("share1:", "Every hour"))]},
    ("AZ-104", 335): _PICK((2, 3), "Allowed resource types: Service", "Allowed resource types: Container", "Allowed resource types: Object", "Allowed permissions: Read",
                           "Allowed permissions: Write", "Allowed permissions: List", "Allowed permissions: Create", "Blob versioning permissions: Enables deletion of versions"),
    ("AZ-104", 342): _PICK((0, 4), "Users can register applications", "Restrict non-admin users from creating tenants", "Users can create security groups", "Guest user access restrictions",
                           "Restrict access to Azure AD administration portal", "Allow users to connect their work or school account with LinkedIn", "Show keep user signed in"),
    ("AZ-104", 407): _PICK((0, 5), "Edit properties", "Reset password", "Revoke sessions", "Manage view", "Account status: Edit", "B2B collaboration: Reset redemption status"),
    ("AZ-104", 482): {"type": "dropdown", "blanks": [("Account kind:", "StorageV2 (general purpose v2)", ["BlobStorage", "BlockBlobStorage", "Storage (general purpose v1)", "StorageV2 (general purpose v2)"]),
                                                     ("Destination:", "Storage2", ["Storage1", "Storage2", "Storage3", "Storage4"])]},
    ("AZ-700", 254): {"type": "dropdown", "blanks": [("Object to create:", "Local network gateway", ["Connection", "Local network gateway", "Virtual network gateway"]),
                                                     ("Endpoint IP address:", "131.107.50.60", ["10.10.0.0", "10.10.1.1", "131.107.50.60"]),
                                                     ("Address space:", "10.10.0.0/16", ["10.10.0.0/16", "10.10.1.1/32", "131.107.50.60/32"])]},
    ("AZ-700", 273): {"type": "dropdown", "blanks": [("Add to the zone:", "A virtual network link for VNET1 and one for VNET2", ["A virtual network link for VNET1 only", "A virtual network link for VNET1 and one for VNET2", "An A record for every virtual machine"]),
                                                     ("Enable on every link:", "Auto registration", ["Auto registration", "Fallback to internet", "Nothing, the default settings are enough"])]}}
_LOST = "It depends on a case study that the extraction doesn't include, so it can't be answered fairly. Add the case text to use it."
HELD = {"GH-600": {"S2-20": "The portal shows a matching question without its Column A, over checkboxes. The stem "
                            "can't be recovered, so it can't be answered fairly."},
        "AZ-104": {f"J-{n}": _LOST for n in (84, 117, 188, 244, 250, 283, 358, 509, 568)}}
# Answers the MS Level Up portal itself confirmed on a results screen.
PORTAL_SETS = {("AZ-305", 5), ("GH-600", 1), ("AZ-700", 1), ("GH-300", 1)}      # the last two: all answers confirmed after the set
PORTAL_Q = {("AI-200", 1, 1), ("AI-200", 2, 7), ("AI-200", 2, 30), ("AZ-104", 1, 8), ("AZ-305", 3, 42),
            ("AZ-305", 4, 40), ("GH-600", 2, 20)}

SCENARIO_102 = {}
# The scrape put these four under the scenario before them. Their own explanations name the right one: a CSV file with
# 500 external users who each need a guest account.
GUESTS = ("AZ-104", (430, 432, 433, 434), "You have a Microsoft Entra tenant.\n\nYou have a CSV file that contains the names and email addresses of 500 external users.\n\n"
          "You need to create a guest user account in the tenant for each of the 500 external users.")
# Code samples with blank lines or labels of their own: show the whole sample and number the gaps.
SHOW_CODE = {("AI-103", n) for n in (12, 56, 66, 68, 114, 150)} | {("AZ-104", 508), ("AI-200", 77), ("AI-200", 131), ("AZ-700", 5), ("AZ-700", 294), ("AZ-700", 330)}
LABELS = {("AZ-104", 507): ["User1 can _____ LB1.", "User1 can _____ the resource group."],
          ("AZ-104", 229): ["The average CPU percentage is calculated _____ per day", "ASP1 must be _____ to optimize CPU usage"]}
# Requirements the portal shows as a list and the transcript as loose lines: {question: how many lines after the first "...:"}
BULLETS = {("GH-300", n): k for n, k in {11: 3, 12: 3, 15: 5, 17: 4, 20: 4, 36: 3, 45: 4, 49: 5, 50: 3, 51: 5, 54: 5}.items()}
def bullets(s, count):
    parts = s.split("\n\n"); i = next(k for k, p in enumerate(parts) if p.rstrip().endswith(":")) + 1
    return "\n\n".join(parts[:i] + ["\n".join("- " + p for p in parts[i:i + count])] + parts[i + count:])
COMMAND = re.compile(r"^(kubectl .+)$", re.M)
ALIAS = {}          # image file -> the copy that is kept ("" = a blank placeholder), filled by scan_images()
def scan_images(code):
    import hashlib
    from PIL import Image
    ALIAS.clear(); seen = {}
    for p in sorted((RAW / code / "assets").glob("*")):
        w, h = Image.open(p).size
        ALIAS[p.name] = "" if w * h < 900 else seen.setdefault(hashlib.md5(p.read_bytes()).hexdigest(), p.name)

def _img(m):
    keep = ALIAS.get(m.group(2), m.group(2))
    return f"{m.group(1)}{keep})" if keep else ""

def tidy(s):
    s = re.sub(r"[ \t]+\n", "\n", s.replace("\r", "").replace("\u00a0", " "))
    s = re.sub(r"(!\[[^\]]*\]\(assets/)([^)]+)\)", _img, s)
    s = re.sub(r"^\s*(?:HOTSPOT|DRAG DROP)\b\s*[-–—]?\s*", "", s)
    s = re.sub(r"^✑\s*", "- ", s, flags=re.M)
    return re.sub(r"\n{3,}", "\n\n", s).strip()

def ab100(s):        # footnote marks the portal left in the text: "approval.6", "AI adoption.1 CHG", a last line "12"
    s = re.sub(r"(?<=[a-z?\"”])([.?][\"”]?)\s?(\d{1,2})(?=\s|$)", r"\1", s)
    return re.sub(r"\n+\s*\d{1,2}\s*$", "", s).strip()

def q_md(code, setno, q):
    """An MS Level Up record -> the bank's question format."""
    fix = (lambda s: tidy(ab100(s))) if code == "AB-100" else tidy
    stem = q["stem"]
    i = stem.find("Column A:")
    if i > 0:
        stem = stem[:i]
    stem = re.sub(r"\*\*Text:?\*\*:?", "", stem).replace("Ltd..", "Ltd.").replace("Corp..", "Corp.")
    if (code, q["n"]) in BULLETS: stem = bullets(stem, BULLETS[code, q["n"]])
    if code == "GH-300": stem = COMMAND.sub(r"```\n\1\n```", stem)
    out = {"_ref": f"S{setno}-{q['n']}", "_set": setno, "source": "levelup", "stem": fix(stem)}
    portal = (code, setno) in PORTAL_SETS or (code, setno, q["n"]) in PORTAL_Q
    out["key_source"] = "portal" if portal else "own"
    if q["kind"] == "match":
        q["choices"] = list(dict.fromkeys(q["choices"]))         # AZ-700 Q49 lists one choice twice: nobody could tell which copy is right
        ch = [{"id": f"c{k+1}", "text": fix(t)} for k, t in enumerate(q["choices"])]
        back = {**{norm(c): x["id"] for c, x in zip(q["choices"], ch)}, **{c: x["id"] for c, x in zip(q["choices"], ch)}}      # exact text wins
        out.update(type="matching", choices=ch, prompts=[
            {"id": f"p{k+1}", "text": fix(t), "answer": back.get(q["pairs"][t]) or back[norm(q["pairs"][t])]} for k, t in enumerate(q["items"])])
    else:
        ok = {norm(c) for c in q["correct"]}
        ch = [{"id": f"c{k+1}", "text": fix(re.sub(r"^\.\s+", "", t)), "correct": norm(t) in ok}
              for k, t in enumerate(q["options"])]
        out.update(type={"truefalse": "yes-no", "multi": "multi-select"}.get(q["kind"], "single-select"),
                   choices=ch, correct_count=sum(c["correct"] for c in ch))
    if q["case"]:
        t = q["case"]
        out["case"] = ("chg" if "CHG" in t else "zava-retail" if "Zava Retail" in t else
                       "zava-global" if "Zava Global" in t else "zava" if "ZAVA" in t else "contoso")
    out["_notes"] = [f"{a}: {b}" for a, b in q["notes"] if a not in ("Typo (sic)",)]
    return out

def q_json(code, q):
    """A record of the scraped .json bank -> the bank's question format."""
    n, d = q["number"], dict(q["definition"])
    stem = STEM.get((code, n), d["stemRaw"])
    if (code, n) in NO_PICTURE: stem = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", stem)
    if code == "GH-600":
        stem = stem.replace("\\{", "{").replace("\\}", "}")
        if n == 23: stem = stem.replace("rollout-bot.agent.md", "rollout-bot.md")
        if n == 36: stem = stem.replace("You manage a GitHub repository that uses GitHub Actions for continuous integration on pull requests.", "You manage a GitHub repository that uses GitHub Actions for continuous integration on pull requests. The repository contains a Node.js app.")
        if n == 77: stem += "\n\nHow should you complete the planning call?"
        if n == 37: d["statements"] = [dict(x, text=re.sub(r"^\[Statement_\d\] ", "", x["text"])) for x in sorted(d["statements"], key=lambda x: x["text"])]
    for a, b in TEMPLATE.get((code, n), []):
        if a not in d["template"]: raise ValueError(f"{code} #{n}: template text not found: {a!r}")
        d["template"] = d["template"].replace(a, b)
    area = ANSWER_AREA.get((code, n))
    if area:                                         # its last picture is the empty answer area: the options replace it
        q = dict(q, type=area["type"])
        if (code, n) != ("AZ-104", 407): stem = re.sub(r"!\[[^\]]*\]\([^)]*\)\s*$", "", stem.strip())
        if area["type"] == "dropdown": d.update(template="", blanks=[{"id": f"b{i}", "label": l, "answer": a, "options": o} for i, (l, a, o) in enumerate(area["blanks"])])
    grp = d.get("group")
    if (code, n) == ("AB-100", 102): grp = SCENARIO_102      # the scrape dropped it here and kept it on 103 and 104
    if code == GUESTS[0] and n in GUESTS[1]: grp = dict(grp, content=GUESTS[2])
    if grp and code == "AI-200":                     # bullets typed as characters, and a query with a blank line after every line
        body = re.sub(r"^•\s*", "- ", grp["content"], flags=re.M)
        grp = dict(grp, content=re.sub(r"```.*?```", lambda m: re.sub(r"\n\s*\n", "\n", m.group(0)), body, flags=re.S))
    if grp and grp["type"] == "scenario":           # a Yes/No series must carry its scenario: questions are shuffled
        stem = grp["content"] + "\n\n" + stem
    out = {"_ref": f"J-{n}", "source": "exambank", "key_source": "exam-bank", "stem": re.sub(r"^#{1,6} (.+)$", r"**\1**", tidy(stem), flags=re.M),
           "_notes": ["Explanation in the source: " + re.sub(r"\s+", " ", d["explanation"])]}
    if (code, n) == ("AZ-700", 235): out["stem"] = out["stem"].replace("Which three actions", "Which two actions").replace("https:// www", "https://www")
    if (code, n) in SOURCE_NOTE: out["_notes"].insert(0, SOURCE_NOTE[code, n])
    if re.match(r"\s*HOTSPOT", d["stemRaw"]) or q["type"] in ("dropdown", "statements"):
        out["original_format"] = "hotspot"
    if q["type"] == "drag_drop":
        out["original_format"] = "drag-drop"
    for k, v in CASE_OF.get(code, {}).items():
        if n in v:
            out["case"] = k
    tpl = d["template"].replace("“", '"').replace("”", '"') if code == "AZ-700" else d["template"]
    if (code, n) in SHOW_CODE or (tpl and n not in SEQUENCE.get(code, ()) and (q["type"] == "drag_drop" or "\n\n" not in tpl and not re.match(r"^\w[^\n]*\.$", tpl)) \
            and not all(b["label"].strip() for b in d["blanks"] or [{"label": ""}])):        # code with gaps: show it, number the gaps
        ids = [b["id"] for b in d["blanks"]] or [s["id"] for s in d["slots"]]
        for i, b in enumerate(ids): tpl = tpl.replace("{{%s}}" % b, f"[blank {i+1}]")
        out["stem"] += "\n\n```\n" + tpl.replace("$$", "$").strip() + "\n```"
        d["blanks"] = [dict(b, label=f"Blank {i+1}") for i, b in enumerate(d["blanks"])]
    if (code, n) in LABELS: d["blanks"] = [dict(b, label=l) for b, l in zip(d["blanks"], LABELS[code, n])]
    if area and "prompts" in area:
        out.update(type="matching", choices=[{"id": a, "text": b} for a, b in area["choices"]], prompts=[{"id": f"p{i+1}", "text": t, "answer": a} for i, (t, a) in enumerate(area["prompts"])])
    elif area and "right" in area:
        out.update(type="multi-select", choices=[{"id": f"c{i+1}", "text": t, "correct": i in area["right"]} for i, t in enumerate(area["choices"])], correct_count=len(area["right"]))
    elif n in UNORDERED.get(code, ()):
        ok = {norm(tidy(s["answer"])) for s in d["slots"]}
        out.update(type="multi-select", choices=[{"id": f"c{i+1}", "text": tidy(t), "correct": norm(tidy(t)) in ok} for i, t in enumerate(d["items"])], correct_count=len(ok))
    elif q["type"] == "multiple_choice":
        ch = [{"id": f"c{i+1}", "text": tidy(c["text"]), "correct": c["label"] in d["answers"]}
              for i, c in enumerate(d["choices"])]
        yn = {norm(c["text"]) for c in ch} == {"yes", "no"}
        cnt = sum(c["correct"] for c in ch)
        out.update(type="yes-no" if yn else "multi-select" if cnt > 1 else "single-select", choices=ch, correct_count=cnt)
    elif q["type"] == "dropdown":
        parts = re.split(r"\n+", d["template"]) if d["template"] else []
        ch, pr = [], []
        for b, bl in enumerate(d["blanks"]):
            label = bl["label"].strip() or re.sub(r"\{\{.*?\}\}", "_____", next(p for p in parts if bl["id"] in p))
            ids = {}
            for o in bl["options"]:
                cid = f"p{b+1}{chr(97 + len(ids))}"
                ids[o.strip()] = cid                     # exact text: "text=[comment]" and "text=comment" are two options
                ch.append({"id": cid, "text": tidy(o).replace("$${{", "${{") if code == "GH-600" else tidy(o), "for": f"p{b+1}"})
            pr.append({"id": f"p{b+1}", "text": tidy(label), "answer": ids[bl["answer"].strip()]})
        out.update(type="matching", choices=ch, prompts=pr)
    elif q["type"] == "statements":
        ch = [{"id": norm(c), "text": c} for c in d["columns"]]
        out.update(type="matching", choices=ch, prompts=[
            {"id": f"p{i+1}", "text": tidy(s["text"]), "answer": norm(s["answer"])} for i, s in enumerate(d["statements"])])
    elif q["type"] == "drag_drop":
        ch = [{"id": f"c{i+1}", "text": tidy(t).replace("$${{", "${{") if code == "GH-600" else tidy(t)} for i, t in enumerate(d["items"])]
        ids = {**{norm(c["text"]): c for c in ch}, **{c["text"]: c for c in ch}}      # exact text wins over the loose match
        pick = lambda a: ids.get(tidy(a)) or ids[norm(tidy(a))]
        slots = sorted(d["slots"], key=lambda s: s["index"])
        if n in SEQUENCE.get(code, ()):
            for i, s in enumerate(slots):
                pick(s["answer"])["position"] = i + 1
            ch.sort(key=lambda c: c.get("position", 99))
            out.update(type="ordering", choices=ch)
        else:
            lab = SLOT_LABELS.get((code, n)) or [s["label"].strip() or f"Blank {i+1}" for i, s in enumerate(slots)]
            out.update(type="matching", choices=ch, prompts=[
                {"id": f"p{i+1}", "text": tidy(l), "answer": pick(s["answer"])["id"]}
                for i, (l, s) in enumerate(zip(lab, slots))])
    else:
        out.update(type="held", choices=[])             # answer in a picture and not transcribed: merged or held
    return out

def signature(q):
    return norm(q["stem"]), tuple(sorted(norm(c["text"]) for c in q["choices"])), \
           tuple(sorted(norm(p["text"]) for p in q.get("prompts", [])))

def md_cases(code):
    out = {}
    for p in sorted((RAW / code).glob("*.md")):
        t = p.read_text(encoding="utf-8-sig").replace("\r", "")
        if code == "GH-600" and p.stem.endswith("_1"):
            for m in re.finditer(r"### CASE STUDY \d – (\w+) \(used by.*?\n+```\nCASE STUDY \d – \w+\n(.*?)\n```", t, re.S):
                out[m.group(1).lower()] = {"title": m.group(1), "body": tidy(m.group(2))}
        for m in re.finditer(r"^## Shared case study: (.+?)\n(.*?)\n---", t, re.S | re.M):
            key = {"CHG": "chg", "Zava Global Services": "zava-global", "Zava Retail": "zava-retail", "Contoso Global Engineering": "contoso"}[m.group(1)]
            b = m.group(2)
            if code == "GH-300": b = bullets(b.strip(), 8)
            b = re.sub(r"^The screenshot for .*?\n\n|^\*\*Typo.*$", "", b.strip() + "\n\n", flags=re.M | re.S if 0 else re.M)
            b = re.sub(r"^(The screenshot for 19/60.*)$", "", b, flags=re.M)
            b = re.sub(r"^(Customer Background|Technology Background|Key Challenges|Architecture and Governance Requirements|"
                       r"Challenges)(?=\s*$| Zava)[ ]*", r"### \1\n\n", b, flags=re.M)
            title = {"chg": "Contoso HealthServices Group (CHG)"}.get(key, m.group(1))
            out[key] = {"title": title, "body": tidy(ab100(b) if code == "AB-100" else b)}
    return out

def build(code):
    qs = []
    for p in sorted((RAW / code).glob("*.md")):
        m = re.search(r"_(\d)\.md$", p.name)
        setno = int(m.group(1)) if m else 1
        qs += [q_md(code, setno, q) for q in parse_md(p, p.stem)[0]]
    cases = md_cases(code)
    if code in JSON_BANK:
        scan_images(code)
        raw = json.loads((RAW / code / JSON_BANK[code]).read_text(encoding="utf-8"))["questions"]
        if code == "AB-100": SCENARIO_102.update(next(q["definition"]["group"] for q in raw if q["number"] == 103))
        qs += [q_json(code, q) for q in raw]
        for k, ns in CASE_OF.get(code, {}).items():
            g = next(q["definition"]["group"] for q in raw if q["number"] in ns and (q["definition"].get("group") or {}).get("type") == "case_study")
            body = tidy(re.sub(r"!\[Scenario Image\]\(assets/q025-[^)]*\)", "", g["content"]))      # AI-200: the answer area of bank #128, not part of the case
            if k == "adatum":                         # this one came without heading marks
                body = re.sub(r"^(Overview|Existing Environment|Azure Environment|Azure Key Vault|Microsoft Entra Environment|Planned Changes|Technical Requirements)$", r"### \1", body, flags=re.M)
            if code == "GH-600": body = re.sub(r"^##(#?) ", r"###\1 ", body, flags=re.M)      # one level down, like the other cases
            if code == "AZ-700": body = re.sub(r"^\*\*(.+)\*\*$", lambda m: "### " + m.group(1).replace(". ", ": "), body, flags=re.M)      # Proseware: bold lines as headings
            cases[k] = {"title": CASE_TITLE[k], "body": body}
    byref = {q["_ref"]: q for q in qs}
    kept, sig, log = [], {}, []
    manual = {m: k for k, ms in MERGE.get(code, {}).items() for m in ms}
    for q in qs:                                     # 1. exact: same text and same options in any order
        first = sig.setdefault(signature(q), q)
        if first is not q:
            manual.setdefault(q["_ref"], first["_ref"])
    def root(r):
        while r in manual: r = manual[r]
        return r
    groups = defaultdict(list)
    for q in qs:
        groups[root(q["_ref"])].append(q)
    for r, members in groups.items():                # 2. keep one, remember the rest
        q = byref[r]
        def answer(x):
            if x["type"] == "matching":
                t = {c["id"]: norm(c["text"]) for c in x["choices"]}
                return sorted((norm(p["text"]), t[p["answer"]]) for p in x["prompts"])
            return sorted(norm(c["text"]) for c in x["choices"] if c.get("correct") or c.get("position"))
        best = next((m for m in members if m["key_source"] == "portal"), q)
        if best is not q and answer(best) != answer(q) and len(best["choices"]) == len(q["choices"]):
            log.append(f"{code} {r}: portal key from {best['_ref']} replaces the own answer")
            ok = answer(best)
            for c in q["choices"]:
                c["correct"] = norm(c["text"]) in ok
            q["correct_count"] = sum(c["correct"] for c in q["choices"])
        q["key_source"] = best["key_source"]
        for m in members:
            if m is not q and signature(m)[1:] == signature(q)[1:] and answer(m) != answer(q):
                log.append(f"{code} {r}: {m['_ref']} was keyed differently: {answer(m)}")
                q["_notes"].append(f"Another copy ({m['_ref']}) was keyed: {answer(m)}")
            if m is not q:
                q["_notes"] += [x for x in m["_notes"] if x not in q["_notes"] and not x.startswith("Explanation")]
        q["origin"] = [label(code, m["_ref"]) for m in members]
        kept.append(q)
    held, out = [], []
    for q in kept:
        why = HELD.get(code, {}).get(q["_ref"])
        if why:
            held.append({"origin": q["origin"], "stem": q["stem"], "choices": [c["text"] for c in q["choices"]], "why": why})
            continue
        n = len(out) + 1
        rec = {"id": f"{code.replace('-', '')}-{n:03d}", "number": n}
        for k in ("type", "source", "original_format", "case", "stem", "choices", "prompts", "correct_count",
                  "key_source", "origin", "_notes"):
            if q.get(k):
                rec[k] = q[k]
        out.append(rec)
    used = {q.get("case") for q in out}
    s = SUBJECTS[code]
    src = [{"key": "levelup", "label": "MS Level Up", "note": "Practice sets from the MS Level Up portal"}]
    if code in JSON_BANK:
        src.append({"key": "exambank", "label": "Exam bank", "note": f"Imported from the second {code} question bank"})
    return {"schema": 1, **s, "version": 1, "updated": "2026-12-23", "sources": src,
            "cases": {k: v for k, v in cases.items() if k in used}, "questions": out, "held": held}, len(qs), log

def label(code, ref):
    a, n = ref.split("-")
    if a == "J":
        return f"Exam bank #{n}"
    return f"MS Level Up{' set ' + a[1] if code in ('AI-200', 'AZ-305', 'GH-600') else ''} Q{n}"

if __name__ == "__main__":
    dest = Path(sys.argv[1]); dest.mkdir(parents=True, exist_ok=True)
    for code in ORDER:
        bank, before, log = build(code)
        (dest / f"{code}.json").write_text(json.dumps(bank, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"{code}: {before} -> {len(bank['questions'])} questions, {len(bank['held'])} held, cases {list(bank['cases'])}")
        for l in log: print("   ", l)
