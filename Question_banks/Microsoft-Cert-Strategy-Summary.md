# Microsoft Certification Strategy: Summary

*Compiled 20 Dec 2026. Partner Program rules and exam statuses change often, so re-check Microsoft Learn before booking.*

---

## 1. Where you stand

**Goals (in priority order as the convo evolved)**
1. Employability as a **cloud architect**: containers, VPS, CI/CD, orchestration, AI backends, agent orchestration and builds.
2. Contribute to your employer's **Microsoft Solutions Partner** designations and specializations.
3. Prefer a quick, low-rigour win where possible.

**Already held:** PL-400 (Power Platform Developer Associate), plus the AB cert you mentioned.

**Vouchers in hand**

| Voucher | Covers | Deadline |
|---|---|---|
| Certification Week coupon | Only exams on the Cert Week list (below) | Check the offer terms |
| mslevelup 100% voucher | Any role-based exam (Associate, Expert, Specialty). **Not** Fundamentals | Redeem within ~2 months of issue (around **mid-Feb 2027**) |

**Cert Week list:** AB-100, AB-210, AB-250, AB-410, AI-200, AZ-305, DP-600, GH-600, MB-800, MD-102, MS-700, MS-721, PL-400, SC-200, SC-401, SC-500, AB-620.

---

## 2. How Solutions Partner skilling works

- Three Azure designations: **Data & AI**, **Digital & App Innovation**, **Infrastructure**. Other designations: Business Applications, Modern Work, Security.
- Each designation scores skilling through intermediate and advanced certification metrics.
- **Azure Administrator Associate (AZ-104)** is the Step 1 prerequisite for the intermediate metric in **all three** Azure designations.
- **Azure Solutions Architect Expert (AZ-104 + AZ-305)** is the prerequisite for the advanced metric in Digital & App Innovation and Infrastructure, and Step 2 in Data & AI.
- **Each person counts once per metric.** Since your PL-400 already fills the Digital & App Innovation intermediate bucket, another cert in that same bucket adds nothing for you there.
- Data & AI intermediate is the largest bucket (4 pts per person, up to 40 from 10 people). The others cap at 20.

### Where each relevant cert counts

| Cert | Designation(s) | Specializations |
|---|---|---|
| AZ-104 Azure Administrator | Prerequisite in all 3 Azure | 6 (Infra & DB Migration, AVD, AVS, Networking, Hybrid & Sovereign Private Cloud, App Modernization) |
| AZ-305 + AZ-104 Solutions Architect Expert | All 3 Azure (advanced/prereq) | n/a |
| AI-200 Azure AI Cloud Developer | Digital & App Innovation (intermediate) | AI Apps on Microsoft Azure, App Modernization on Microsoft Azure |
| GH-600 GitHub Agentic AI Developer | Digital & App Innovation (intermediate) | Not checked |
| AI-103 Azure AI Apps and Agents Developer | Data & AI (intermediate) | AI Apps on Microsoft Azure, AI Platform on Microsoft Azure |
| PL-400 Power Platform Developer *(held)* | Digital & App Innovation + Business Applications (intermediate) | n/a |
| DP-600 Fabric Analytics Engineer | Data & AI (intermediate) | n/a |
| AB-100 Agentic AI Business Solutions Architect | Business Applications (advanced). Needs an AI business solutions associate prereq | n/a |
| AB-410, AB-210, AB-250, MB-800 | Business Applications (intermediate, same bucket as PL-400) | n/a |
| AB-620 | Not listed for Business Applications | n/a |
| SC-, MD-, MS- exams | Security / Modern Work, not Azure | n/a |

---

## 3. The shortlist: AI-200 vs GH-600 vs AZ-305

| | GH-600 | AI-200 | AZ-305 |
|---|---|---|---|
| **Full name** | Developing in Agentic AI Systems → GitHub Certified: Agentic AI Developer | Develop AI cloud solutions on Azure → Microsoft Certified: Azure AI Cloud Developer Associate | Design Microsoft Azure Infrastructure Solutions → Microsoft Certified: Azure Solutions Architect Expert |
| **Level** | Intermediate | Associate | Expert |
| **Difficulty for you** | Easiest | Medium | Hardest |
| **Why** | Tests what you already do: agent architecture, MCP and tools, multi-agent orchestration, memory and evaluation, guardrails, GitHub Actions | Detail-heavy Azure specifics: ACR Tasks, Container Apps revisions, KEDA, AKS manifests, Functions, OpenTelemetry, KQL, Key Vault | Broad design case studies across identity, networking, storage, compute, BCDR, migration |
| **New partner credit (given PL-400)** | Probably none (same bucket) | 2 specializations | Highest, but only after AZ-104 too |
| **Résumé signal** | Good, cloud-agnostic, agent-focused | Strong Azure signal (successor to AZ-204) | Strongest architect signal |
| **Gaps** | Not Azure-branded | No CI/CD, Foundry or agents | Useless alone without AZ-104 |
| **Watch out** | Confirm it's out of beta (beta scores take weeks). Confirm the voucher covers GitHub exams | Recruiters still learning the new code | Two exams for one cert |

**Ruled out for your goals:** AB-100 (business apps architect, little Azure infra), DP-600 (data/analytics), Fundamentals exams (not covered by the voucher).

---

## 4. Recommended plays

You have **two** exam attempts, so pair them.

### Plan A (recommended): AI-200 + GH-600
- **Cert Week coupon → AI-200** (or GH-600; both are on the list).
- **100% voucher → the other one**, if the voucher covers GitHub exams.
- **Result:** Azure container/AI cloud credential plus agent orchestration credential. Your company gets AI Apps and App Modernization specialization credit. Moderate total effort.

### Plan B: AZ-104 + AZ-305 (full Solutions Architect Expert)
- **100% voucher → AZ-104** (it isn't on the Cert Week list, so it must use the voucher).
- **Cert Week coupon → AZ-305.**
- **Result:** Strongest résumé signal and coverage of all three Azure designations plus six specializations. Highest effort.

### Plan C: AI-200 + AI-103 (Azure AI developer pair)
- **Cert Week coupon → AI-200. 100% voucher → AI-103** (not on the Cert Week list).
- **Result:** Fully Azure-branded AI cloud profile: containers + Foundry/agents. Adds Data & AI credit and a third specialization (AI Platform).

**Quickest single win:** GH-600. **Best single-exam blend of effort, partner credit and résumé:** AI-200.

---

## 5. Microsoft Graph

Marketable and growing: agents need enterprise context (mail, files, calendars, Teams), and Graph is how you reach it. None of the shortlisted exams test it (AI-200's study guide doesn't mention it). Prove it with a portfolio project instead:

> An agent that pulls Graph data through an MCP server, deployed on Azure Container Apps, with CI/CD in GitHub Actions, published on GitHub.

That one project demonstrates AI-200, GH-600 and Graph skills together.

---

## 6. Fundamentals exams (excluded from the 100% voucher)

Codes ending in **-900/-901**: AZ-900, AI-901, DP-900, PL-900, SC-900, AB-900. Likely GH-900 (GitHub Foundations) too. AI-900 and MS-900 retired in 2026.

---

## 7. Before you book

- [ ] Read the mslevelup voucher T&Cs. Check whether GitHub exams (GH-600) and beta exams are covered.
- [ ] Test the voucher at Pearson VUE checkout. The discount shows before you confirm, so you can back out without spending it.
- [ ] Confirm GH-600 shows no "(beta)" tag on its exam page.
- [ ] Ask your employer which designation/specialization gaps matter most (could tip AI-200 vs AI-103 vs AZ-104).
- [ ] Check the Cert Week coupon's expiry.
- [ ] Book early. Proctored slots fill up, and the voucher window ends around mid-Feb 2027.

---

## Sources

- [Solutions Partner for Data & AI, Infrastructure, and Digital & App Innovation](https://learn.microsoft.com/partner-center/solutions-partner-azure)
- [Specializations: skilling requirements](https://learn.microsoft.com/en-us/partner-center/membership/specializations-apply)
- [Partner capability score for Business Applications](https://learn.microsoft.com/en-us/partner-center/pci-business)
- [AI-200 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-200)
- [GH-600 study guide](https://learn.microsoft.com/credentials/certifications/resources/study-guides/gh-600)
- [AB-100 exam page](https://learn.microsoft.com/credentials/certifications/exams/ab-100/)
- [Microsoft credentials roundup, June 2026](https://techcommunity.microsoft.com/blog/skills-hub-blog/microsoft-credentials-roundup-june-2026/4528350)
