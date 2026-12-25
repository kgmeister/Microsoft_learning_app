"""The lesson rules in scripts/lesson.py: one good walkthrough and exam card, then the mistakes the rules exist to catch."""
import json, sys
from pathlib import Path
import pytest
import lesson
ROOT = Path(__file__).resolve().parents[1]
Q = {"stem": "The company wants VMs in a specific subnet to access the storage service privately over the Azure backbone, not the public internet.",
     "choices": [{"text": "Service Endpoint"}, {"text": "ExpressRoute"}], "verification": "confirmed"}
WALK = """#### Start here

Your VMs live in a **virtual network**, your own private network inside Azure. It's cut into **subnets**, slices that each hold a group of machines. Inside, machines talk to each other on private addresses.

Azure Storage works differently. A **storage account** is a shared service that sits outside your network. It answers on a public address, and by default it accepts connections from any network. So when a VM saves a file, the request leaves your private network for a public door, and Storage can't tell your VMs from anyone else's.

The bank in this question wants two things: the traffic stays on Microsoft's own network, and the account is secured so that only its own subnet gets in.

#### What a service endpoint is

A **service endpoint** is a switch on a subnet that does both jobs. It gives the subnet a direct route to one kind of Azure service, and it lets that service recognize the subnet as the caller.

Picture a pharmacy on the ground floor of an apartment block. It keeps its street door, but residents of the third floor get an internal staircase straight down to it. The pharmacist can then lock the street door and serve only people who come down the stairs. The staircase is the endpoint, the floor is your subnet, and the locked street door is the storage firewall.

#### How it works

1. **You switch it on for the subnet.** You enable the endpoint for `Microsoft.Storage` on the subnet that holds the VMs. Azure adds a route, and traffic from that subnet to Storage now travels on the Azure backbone, Microsoft's own network.
2. **Storage can now see who's calling.** Before, a VM's request arrived from a public address, so Storage couldn't know where it came from. With the endpoint on, the VMs present their private addresses and Storage recognizes the subnet.
3. **You lock the account to that subnet.** The switch alone blocks nobody. On the storage account's firewall you add a **virtual network rule** that names the subnet. Everyone else gets refused.
4. **Credentials still count.** The network rule only decides who may knock. A caller from the allowed subnet still needs valid credentials to get at the data.

One thing stays as it was: the storage account keeps its public address. The endpoint changes the route and the guest list, and leaves the address alone.

#### Don't mix it up with

- **Private endpoint.** It gives the storage account a private IP address inside your own virtual network. With a service endpoint, the address stays public. Microsoft recommends the private endpoint for new designs, so expect it as the answer when both appear and the question asks for a private address.
- **VPN Gateway.** It joins a whole office network to Azure through encrypted tunnels that cross the public internet. These VMs are already in Azure, and the question rules out the internet.
- **ExpressRoute.** It also joins an office to Azure, on a private line that a provider sets up. It avoids the internet, which makes it tempting. There's no office in this question.
- **Application Gateway.** A load balancer for websites: it takes incoming web requests and sends them to the right servers. It doesn't help VMs reach out to storage.

#### Back to this question

Take the clues one at a time. <i>VMs in a specific subnet</i> tells you the client is already inside Azure and the setting belongs on a subnet. That removes VPN Gateway and ExpressRoute, which both start at an office. <i>Privately over the Azure backbone, not the public internet</i> tells you which road the traffic must take. A service endpoint is the subnet switch that puts it on that road, so it's the answer.

#### Also tested

- **It's free.** Service endpoints add no charge, which matters when a question asks for the lowest cost.
- **Subnets only.** Machines in an office can't use a service endpoint. To let them in, you allow their public IP addresses in the storage firewall.
- **Region scope.** `Microsoft.Storage` covers accounts in the network's own region. `Microsoft.Storage.Global` covers any region.
- **Rule limit.** One storage account takes up to 400 virtual network rules.
"""
CARD = """> **Ask where the client sits. In Azure, it's an endpoint. In an office, it's a gateway.**

**Clue → answer**

- <i>specific subnet</i> + <i>Azure backbone</i> → **service endpoint**
- the service needs a private IP → **private endpoint**

**First move.** Cross out Application Gateway. It handles web requests coming in, and nothing here is a website.

**The trap.** ExpressRoute also avoids the internet, so it feels right. It starts at an office, and these VMs are already in Azure.
"""
HAY = lesson.haystack(Q)

def test_a_good_lesson_passes():
    assert lesson.shape(WALK, CARD) == 2
    assert lesson.problems(dict(Q, walkthrough=WALK, exam_technique=CARD)) == ([], [])

@pytest.mark.parametrize("old, new, message", [
    ("#### Start here", "Two clues do the work here.\n\n#### Start here", "must open with"),
    ("#### What a service endpoint is", "#### A service endpoint", "must open with"),
    ("#### How it works", "#### How it actually works", "unknown heading"),
    ("#### Back to this question", "#### Decision rule", "unknown heading"),
    ("#### Also tested", "##### The fine print", "only #### headings"),
    ("Picture a pharmacy", "The table below compares them. Picture a pharmacy", "its own layout"),
    ("<i>VMs in a specific subnet</i>", "VMs in a specific subnet", None),      # one quote left: still fine
    ("Picture a pharmacy", "The table holds one row per customer, and the replication mechanism copies it. Picture a pharmacy", None),      # subject words, not layout
    ("<i>Privately over the Azure backbone, not the public internet</i>", "<i>over a private link</i>", "isn't verbatim"),
    ("- **It's free.**", "- **Extra.** One more fact.\n- **It's free.**", "1-4 bullets"),
    ("One thing stays as it was", "One thing \u2014 as it was", "em-dash"),
    ("One thing stays as it was:", "One thing stays as it was: " + "this sentence pads the walkthrough, " * 80, "cap 5400"),
])
def test_walkthrough_rules(old, new, message):
    assert old in WALK
    E, _ = lesson.walk_problems(WALK.replace(old, new, 1), HAY)
    assert (E == []) if message is None else any(message in e for e in E), E

def test_how_it_works_is_steps_not_one_block():
    import re
    E, _ = lesson.walk_problems(re.sub(r"(?s)(#### How it works\n).*?(\n#### Don't mix)", r"\1\nIt works by magic.\n\2", WALK), HAY)
    assert any("2-6 numbered steps" in e for e in E), E

def test_a_thin_walkthrough_gets_a_warning():
    import re
    thin = re.sub(r"(?s)(#### Start here\n).*?(\n#### What)", r"\1\nVMs sit in a subnet.\n\2", WALK)
    assert any("thin" in w for w in lesson.walk_problems(thin, HAY)[1])

@pytest.mark.parametrize("old, new, message, verification", [
    ("> **Ask where the client sits. In Azure, it's an endpoint. In an office, it's a gateway.**", "**Spot it.** A pick-the-feature question.", "exam card must be", None),
    ("- <i>specific subnet</i> + <i>Azure backbone</i> →", "- a subnet on the backbone →", "first clue line", None),
    ("→ **private endpoint**", "→ private endpoint", "clue → **answer**", None),
    ("- the service needs a private IP → **private endpoint**\n", "", "2-4 clue lines", None),
    ("already in Azure.", "already in Azure. Bank it and move on.", "move on", None),
    ("ExpressRoute also avoids", "Learn says <q>service endpoints are free</q>. ExpressRoute also avoids", "no <q> quotes", None),
    ("already in Azure.", "already in Azure.", "needs '**In the exam.**'", "dual-accepted"),
    ("already in Azure.", "already in Azure.\n\n**In the exam.** Pick the service endpoint: Learn backs it.", None, "dual-accepted"),
])
def test_card_rules(old, new, message, verification):
    assert old in CARD
    E, _ = lesson.card_problems(CARD.replace(old, new, 1), HAY, verification)
    assert (E == []) if message is None else any(message in e for e in E), E

def test_a_yes_no_lesson_lands_on_the_graded_answer():
    q = dict(Q, type="yes-no", choices=[{"text": "Yes", "correct": True}, {"text": "No"}])
    yes, back = CARD.replace("→ **service endpoint**", "→ **Yes**"), WALK.replace("so it's the answer.", "so the answer is Yes.")
    assert lesson.answer_problems(q, back, yes) == ([], [])
    assert any("answer is Yes" in e for e in lesson.answer_problems(q, back, yes.replace("→ **Yes**", "→ **No**"))[0])
    assert any("never says the answer" in w for w in lesson.answer_problems(q, WALK, yes)[1])

def test_a_single_answer_card_names_the_graded_option():
    q = dict(Q, type="single-select", choices=[{"text": "Service Endpoint", "correct": True}, {"text": "ExpressRoute"}])
    assert lesson.answer_problems(q, WALK, CARD) == ([], [])
    assert any("shares no word" in w for w in lesson.answer_problems(q, WALK, CARD.replace("→ **service endpoint**", "→ **ExpressRoute**"))[1])

def test_a_lesson_in_the_shape_before_this_one_is_refused():
    old = dict(Q, walkthrough="Bridge.\n\n#### What X is, in plain English\n\n#### Decision rule\n\n**If.**", exam_technique="**Spot it.** A question.")
    assert lesson.shape(old["walkthrough"], old["exam_technique"]) == 1
    assert "current shape" in lesson.problems(old)[0][0]
    assert lesson.problems(dict(Q, walkthrough="", exam_technique="")) == ([], []), "a question kept out of quizzes may have no lesson"

def test_the_exemplar_is_a_real_question_in_the_current_shape():
    sys.path.insert(0, str(ROOT / "scripts" / "grounding"))
    from items import parse
    it = parse(ROOT / "docs" / "exemplar.md")
    q = next(q for q in json.loads((ROOT / "Question_banks/AZ-305/AZ-305.json").read_text(encoding="utf-8"))["questions"] if q["id"] == "AZ305-073")
    assert (q["walkthrough"], q["exam_technique"]) == (it["walkthrough"], it["exam"]), "docs/exemplar.md is a copy of work/out/AZ305-073.md"
    assert lesson.problems(q) == ([], [])

def test_the_teaching_model_shows_a_real_lesson():
    """The walkthrough and the card printed in docs/Teaching-model.md are AZ104-001 as the app ships it."""
    doc = (ROOT / "docs" / "Teaching-model.md").read_text(encoding="utf-8")
    q = json.loads((ROOT / "Question_banks/AZ-104/AZ-104.json").read_text(encoding="utf-8"))["questions"][0]
    assert q["id"] == "AZ104-001" and q["walkthrough"] in doc and q["exam_technique"] in doc
