# Notes for the owner from the lesson rewrite (25 December 2026)

While they rewrote the lessons, the authors read every question against its checked text. Where they doubted something, they looked it up on Microsoft Learn.

This file lists what they couldn't settle. Nothing here changed an answer. One verdict changed, on the owner's decision: AZ-700 #119 is now disputed. The clear cases are fixed already: 97 questions with a stale fact in an explanation or a misprint. Each fix sits in `work/reports/<subject>-fixes.md` with its source.

Each line gives the question, its verdict today and the note. A star marks a question that's graded as confirmed while Learn says something else. One is left: AB-400 #2. The other lines under "Learn and the key disagree" are questions the bank already marks as disputed or as having two accepted answers.

| Kind | What it means | Lines |
|---|---|---|
| Learn and the key disagree | Learn supports a different answer, or another one as well. You decide whether the verdict changes. | 28 |
| Out of date | The product moved on. The lesson says so, and the question itself is dated. | 9 |
| Still to check | A fact nobody could confirm on Learn. It's kept out of the lessons. | 10 |
| Misprints that need the original | A misprint, a cut-off exhibit or a wrong name that only the original can settle. | 60 |
| Keys that rest on a reading | The graded answer holds, and it depends on an assumption. The lesson states the assumption. | 169 |

## AB-100

**Learn and the key disagree**

- `AB100-079` (disputed): Graded Purview. Learn puts configuration changes in Azure Monitor, and Purview covers data usage only.
- `AB100-125` (dual-accepted): Stem asks about "concerns" about sensitive information, while the case asks for tracking it. Graded Application Insights.
- `AB100-126` (disputed): Graded Analytics tab; Power BI is also offered and Learn documents its report for many agents. Same stem as AB100-170.

**Still to check**

- `AB100-053` (confirmed): Stem says "Copilot for Service"; the cited FAQ covers Copilot in Dynamics 365 Customer Service. Check whether the two product names should be treated as the same.

**Misprints that need the original**

- `AB100-028` (confirmed): The stem has no question line. It ends at "encrypting the config files is sufficient." Needs the original wording.

**Keys that rest on a reading**

- `AB100-015` (confirmed): Graded option records version as identity metadata; Learn doesn't list it.
- `AB100-031` (confirmed): Graded multi-agent collaboration via MCP. Learn doesn't publish these pattern names.
- `AB100-066` (confirmed): Graded Responsible AI dashboard. It covers scikit-learn tabular models; Contoso's agents use language models.
- `AB100-067` (confirmed): Graded includes an X++ model, but the case never mentions X++.
- `AB100-094` (confirmed): Knowledge source errors graded "Answer quality". Learn shows them under Knowledge source use, which isn't offered.
- `AB100-114` (confirmed): Graded modifying system instructions. Learn doesn't name bias as something a system message fixes.
- `AB100-116` (confirmed): Graded Cost Management + Billing. Learn's tool for a potential cost is the pricing calculator, which isn't offered.
- `AB100-117` (confirmed): Graded Voice in Copilot Studio; the report notes Learn has no "Voice template".
- `AB100-118` (confirmed): Graded Power Platform connectors. A custom engine agent can also call APIs.
- `AB100-119` (confirmed): Graded Autonomous for both. Task agents can also run multi-step workflows.
- `AB100-122` (confirmed): Graded "Endorse the semantic model". The lesson author found no Learn statement that grounding requires endorsement.
- `AB100-141` (confirmed): Graded costs first. Another Learn unit defines business outcomes first.
- `AB100-166` (confirmed): Graded "a horizon-based framework". Learn never uses that name.


## AB-400

**Learn and the key disagree**

- `AB400-002` (confirmed) ★: The third graded action is delegated permissions. Learn's page on single-tenant server-to-server authentication says they aren't required there. No other option fits, and the lesson says so under "Also tested". Decide whether "confirmed" still fits. [Learn](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-single-tenant-server-server-authentication)
- `AB400-331` (disputed): Grades an N:N table for designations, but AB400-335 grades a rollup to count them, and rollups can't count over N:N.

**Out of date**

- `AB400-108` (confirmed): "Use existing solution" is shown in the classic designer flow, which Learn calls deprecated. Key holds for the question, screens may differ.
- `AB400-269` (confirmed): Author reports WindowsAzure.ServiceBus retired 30 Sept 2026. No part says so; consider a retired note. Stem's "method or class" is also loose for ReceiveMode.
- `AB400-1106` (learn-keyed): Newest view designer can't add find columns yet (per author), though the exhibit shows it.
- `AB400-1404` (learn-keyed): Learn now recommends dual-write over the graded template.

**Still to check**

- `AB400-110` (dual-accepted): Graded primary entity Contact. Author recalls Associate steps register with primary entity none; Learn's register and event pages don't settle it. Test in the Plug-in Registration tool.
- `AB400-326` (confirmed): exp c2, walkthrough and card treat Component as an event-pane choice. Learn's legacy event handler page lists no such field. Check the modern form designer. [Learn](https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/configure-event-handlers-legacy)
- `AB400-902` (corrected): Marked corrected, but the answer detail has no "Corrected" paragraph saying what changed.
- `AB400-905` (corrected): Marked corrected, but the answer has no "Corrected" paragraph. Find the earlier answer and add it.

**Misprints that need the original**

- `AB400-005` (confirmed): SaveData is a Power Fx function, not a PCF method, so "interface for the dataset" fits poorly.
- `AB400-186` (confirmed): The stem never mentions a patch, so the reader has to infer the graded cause from "original solution".
- `AB400-328` (confirmed): Says "Dataverse web API", but the code is Client API form scripting.
- `AB400-1073` (learn-keyed): The code is cut off after the `if` line. Needs the original exhibit.
- `AB400-1076` (learn-keyed): The first bullet of the form list is blank. Needs the original exhibit.
- `AB400-1085` (learn-keyed): The documented value odata.track-changes isn't an option; odata.deltaLink is keyed as best available.
- `AB400-1129` (learn-keyed): The exhibit's Contact row is cut off. Needs the original exhibit.
- `AB400-1145` (learn-keyed): Stem exhibit says `custom1Header_1`, option and answer-area image say `customHeader_1`. The exhibit graphic isn't in assets; check the original.
- `AB400-1227` (learn-keyed): The XML has two code elements and an html element. Learn's resources schema allows one code and lists no html. [Learn](https://learn.microsoft.com/en-us/power-apps/developer/component-framework/manifest-schema-reference/resources)
- `AB400-1242` (learn-keyed): Plain types sit in of-type-group, and "Floating point" and "Web API" aren't manifest tokens. Latitude row is low confidence.
- `AB400-1274` (learn-keyed): Second sentence is garbled ("created whether a course has been created"). less alone also passes courses that already started.
- `AB400-1293` (learn-keyed): The code mixes `custom_Field1` and `custom_field1`. Probably a source typo. Needs the original.
- `AB400-1299` (learn-keyed): Case study spells the table "proapplication", the code "pro_application". The code also passes recruiter.Id, the application row's ID. Case text isn't an editable part.
- `AB400-1323` (learn-keyed): Code passes two key values while each statement assumes a single alternate key.
- `AB400-1340` (learn-keyed): `pac pcf push --publisher-prefix` is printed without its value, and the Package row offers two packaging commands.
- `AB400-1342` (learn-keyed): Line 01 has $top=5, which change tracking doesn't support. [Learn](https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-change-tracking-synchronize-data-external-systems)
- `AB400-1356` (learn-keyed): Keyed tile says contoso.ApiKey but the variable is contoso_APIKey. Needs the original exhibit.
- `AB400-1381` (learn-keyed): "View all system data entities" is awkward and nearly repeats the third row. Repair would be a guess.
- `AB400-1394` (learn-keyed): The case study prints "pre-located" for pre-populated. The stem names no event.
- `AB400-1429` (learn-keyed): Case describes a canvas app, but options are model-driven controls, most now deprecated.

**Keys that rest on a reading**

- `AB400-109` (confirmed): Test environment needs both a secret and an export profile. The secret is keyed on setup order only.
- `AB400-137` (confirmed): Graded Yes. Learn says hierarchy access flows from higher to lower position only; Yes is generous.
- `AB400-141` (dual-accepted): The graded "uses the update method" isn't the documented rollup recalculation call; that's CalculateRollupFieldRequest.
- `AB400-147` (confirmed): Manual and email-button triggers both work; no Learn text favors the button.
- `AB400-169` (dual-accepted): "Handled appropriately" is vague, so Referential is defensible.
- `AB400-181` (dual-accepted): Graded GET plugintracelogs. Reading trace logs needs table privileges, and the stem's Environment Maker role has no data privileges, so the role clue weakens this answer too.
- `AB400-185` (confirmed): Options say "Power BI dashboard", but the author found Learn documents the Power Apps visual for reports only.
- `AB400-259` (confirmed): Modified On view is keyed as a complete solution, but it can't show deleted rows.
- `AB400-325` (confirmed): Keyed option says "update method"; the real request is CalculateRollupFieldRequest. Near-twin AB400-1376 treats "update method" as the trap, so the two pull apart.
- `AB400-329` (confirmed): A business rule message isn't a true pop-up; a real dialog needs code. Lesson says so.
- `AB400-334` (confirmed): Type-Group value is inferred from the offset column.
- `AB400-817` (practice): Learn's Dataverse table lists substring `in` as delegable, so two options delegate. StartsWith still wins on "prefer". The `in` text is fixed. [Learn](https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/connections/connection-common-data-service)
- `AB400-1002` (learn-keyed): Portal row: "Portal from blank" also gives one site for both groups.
- `AB400-1009` (learn-keyed): Template row: "Starter portal" survives only in old release notes.
- `AB400-1011` (learn-keyed): Learn also has an allow-list step, and no tile offers it.
- `AB400-1015` (learn-keyed): Virtual entity is defensible on the integer (SQL, SharePoint) and read/update (OData v4 CRUD) rows.
- `AB400-1019` (learn-keyed): Row 1: Power Virtual Agents also builds the website bot. Power Pages rests on "configure the website".
- `AB400-1035` (learn-keyed): Learn ranks iFrame and lookup in one tier. The stem also says "complete solution" on a choose-three.
- `AB400-1041` (learn-keyed): Neither keyed action removes the BusB and BusC roles; Learn doesn't say what happens when the feature is turned off.
- `AB400-1050` (learn-keyed): Violations graded as Entity; the volume cue points some readers to Cosmos DB.
- `AB400-1055` (learn-keyed): Last Yes assumes the user also owns the buildings.
- `AB400-1073` (learn-keyed): Row 2 grades web-use-strict-mode, but `==` matches the strict-equality rule, which isn't offered.
- `AB400-1077` (learn-keyed): Learn doesn't name quick create or main forms on its mapping page.
- `AB400-1089` (learn-keyed): The read-only half rests on an archived CRM 2011 note. Current setSubmitMode and setDisabled pages don't say it.
- `AB400-1091` (learn-keyed): UserC as System Administrator follows current Learn; author likely meant System Customizer.
- `AB400-1099` (learn-keyed): No Learn page prescribes the five-step order. It's derived from the layering and Upgrade rules.
- `AB400-1102` (learn-keyed): Softest No in the series: rebuilding the connector from the file can work.
- `AB400-1104` (learn-keyed): "Solution to deploy" (Appointment data) rests on inference. The case never describes the four solutions.
- `AB400-1117` (learn-keyed): A new sandbox in North America also complies. Developer Plan sign-up tie to home location is gone.
- `AB400-1125` (learn-keyed): Learn gives downloading no place in the sequence.
- `AB400-1130` (learn-keyed): Row 1: Learn never says a field added to an existing form section lands at the end.
- `AB400-1133` (learn-keyed): The contact mapping is arguable.
- `AB400-1137` (learn-keyed): Both rows keyed by elimination. For `==`, the strict-equality rule fits better and isn't offered.
- `AB400-1139` (learn-keyed): View is arguable.
- `AB400-1140` (learn-keyed): Button3: the requirement is ambiguous.
- `AB400-1142` (learn-keyed): The logicalname/id lookup object is deprecated, though the checked text says Learn still supports it.
- `AB400-1145` (learn-keyed): The 2020 warning banner is no longer documented, so confidence is low.
- `AB400-1159` (learn-keyed): Relies on the retired component import, and no option gives other departments list access.
- `AB400-1161` (learn-keyed): Statement 1 (No) depends on reading the case's two-year window into the statement.
- `AB400-1182` (learn-keyed): Organization scope is inferred. Learn has no page on this two-warehouse design.
- `AB400-1184` (learn-keyed): Stem never says whether the total is calculated, and a category-wide discount change wouldn't start the keyed flow.
- `AB400-1245` (learn-keyed): Statement three flips to Yes if you assume the retrieve works.
- `AB400-1262` (learn-keyed): Client scripting also fits "Run logic when saving". The custom-API limit is inferred from "first-party actions" only; feature is still preview.
- `AB400-1276` (learn-keyed): No printed key. OAuth 2.0 is graded over the client secret, and the answer detail says why that's arguable.
- `AB400-1291` (learn-keyed): Close call, since the Plug-in Registration Tool hosts the profiler.
- `AB400-1294` (learn-keyed): OAuth 2.0 keyed for a client credentials API, yet Learn says custom connectors don't support that grant. [Learn](https://learn.microsoft.com/en-us/connectors/custom-connectors/faq)
- `AB400-1295` (learn-keyed): Second "No" relies on the model-driven form enforcing the required name; an API create would show the plug-in's message.
- `AB400-1307` (learn-keyed): PostOperation protects the save only if the step is asynchronous, and the answer area never asks about mode.
- `AB400-1320` (learn-keyed): Step 4 (configure production by hand) is inferred. Learn has no single procedure.
- `AB400-1333` (learn-keyed): Statement 1 (SQL Server fills the identity column and Patch returns it) is one of the author's softest keys.
- `AB400-1335` (learn-keyed): Statement 1 (No) is debatable, since line 2 does fill changeQueue.
- `AB400-1345` (learn-keyed): No printed key. ADAL is retired, so it's the weaker half of the graded pair. The answer detail says so.
- `AB400-1347` (learn-keyed): No printed key. OAuth 2.0 is graded over the X.509 certificate, and the answer detail says why that's arguable.
- `AB400-1354` (learn-keyed): Stem asks about an app, but the keyed answer creates a component.
- `AB400-1362` (learn-keyed): Keyed No at low confidence. If "Redirect failed messages" means default dead-lettering after the delivery limit, Yes fits.
- `AB400-1372` (learn-keyed): Learn shows the publish prompt after Copy play link.
- `AB400-1374` (learn-keyed): Non-event dependencies also block column removal.
- `AB400-1383` (learn-keyed): The place of "add a step" in the order is inferred.
- `AB400-1384` (learn-keyed): Case never says where customer names are viewed, so native also fits.
- `AB400-1386` (learn-keyed): Power Automate is defensible for both rows.
- `AB400-1393` (learn-keyed): Command Checker is Learn's first step for wrong captions, so that option is arguable.
- `AB400-1396` (learn-keyed): IsNumeric accepts more than "all digits". IsMatch is the exact test and isn't offered.
- `AB400-1399` (learn-keyed): Graded one call a minute per IP. It's the only limit below current use, but its numbers come from the question, and no segment enforces the monthly contract.
- `AB400-1420` (learn-keyed): Interns also need Basic User for data.
- `AB400-1424` (learn-keyed): "Configure filter fields" is vague; lesson reads it as the dashboard filter flags.


## AI-103

**Learn and the key disagree**

- `AI103-084` (disputed): Graded Prompt Shields; PII detection is also supported and the stem doesn't say which requirement it means.
- `AI103-164` (disputed): Blank 1: bank keys OpenAI; Learn recommends AIServices for most cases.

**Still to check**

- `AI103-099` (confirmed): First statement's No is an inference, as the checked text notes.

**Misprints that need the original**

- `AI103-118` (confirmed): Says each answer is a complete solution, but the two keyed answers work as a pair.
- `AI103-132` (confirmed): Says each answer is a complete solution, but both are needed for all three scores. Category names come from an older portal.
- `AI103-160` (confirmed): `isSharedToAll:` in the Bicep has no value. Needs the original exhibit.
- `AI103-171` (confirmed): The exhibit image returns the key "text for model"; the statements say text_for_model. Needs an image edit. Answers don't change.
- `AI103-174` (dual-accepted): Stem says the knowledge store "contains" the source JSON and PDF text; a knowledge store holds pipeline output. Question still works.
- `AI103-182` (confirmed): Pictured code lacks a comma after engine=deployment_name and uses the old ChatCompletion call. The exhibit is an image.
- `AI103-184` (confirmed): Stem says vectors represent the "tokens" in each document; an embedding call returns one vector per input text.

**Keys that rest on a reading**

- `AI103-010` (confirmed): Graded Spotlighting. The stem describes an agent, and Foundry agents don't support Spotlighting yet (answer and lesson say so).
- `AI103-020` (confirmed): Graded option says "covers all Foundry models", which is too broad (Claude uses a separate endpoint). The answer detail already notes it.
- `AI103-061` (confirmed): Spotlighting is in preview for Chat Completions only, and the stem has an agent. Learn doesn't say whether it covers agents.
- `AI103-090` (confirmed): The answer assumes a provisioned deployment; the checked text says so.
- `AI103-094` (confirmed): Separate client apps sharing one connection is inferred; Learn describes sharing by a project and its agents.
- `AI103-120` (confirmed): Graded temperature 0 with thinking on. No page found confirms it works; Learn's Claude sample pairs thinking with temperature 1.
- `AI103-129` (confirmed): Retrieval ignores the labels; Document Retrieval fits better but isn't offered.
- `AI103-131` (confirmed): Protected material covers copyrighted text only, so "sensitive" content isn't really covered.
- `AI103-136` (confirmed): Learn's memory pages document only {{$userId}}, never {{$conversationId}}.
- `AI103-147` (confirmed): Graded mask-based video inpainting. Per the answer detail, Learn shows no mask input for video and says nothing on watermarks. The lesson's answer detail says so.
- `AI103-150` (confirmed): Graded evaluation-config isn't a documented setting; the current GitHub action uses data-path with a JSON file.
- `AI103-156` (confirmed): Standard also fits, except for the key wording.
- `AI103-165` (confirmed): Choosing the classifier over object detection is an inference: the stem never asks where the fault is. The answer detail says so.
- `AI103-170` (confirmed): Learn's human-in-the-loop template is a close second to sequential.
- `AI103-181` (confirmed): The logging answer rests on reading the statement as disk logging.
- `AI103-183` (confirmed): Graded "London and Buckingham Palace only". A live call might also return "tour" or "visit". The answer detail says so.
- `AI103-196` (confirmed): Spatial Analysis pages now redirect to Content Understanding (per the report and answer detail). Check availability.
- `AI103-201` (confirmed): The current custom question answering file list omits PDF.
- `AI103-207` (confirmed): Graded tool call. Learn's supported-tool list for that checkpoint omits MCP, so it may not work on a real MCP server.
- `AI103-217` (confirmed): "Photograph" is inferred from zero on both image type values. The answer detail says so.


## AI-200

**Learn and the key disagree**

- `AI200-042` (disputed): A Production-only load already returns the Production BatchSize, so the graded two-selector statement doesn't explain the stem's symptom. The lesson and answer already say so.
- `AI200-180` (disputed): Eventual for the final bill is weak; Strong guarantees the latest value. Stem "no less than one version behind" is garbled, and Learn's smallest version limit is 10 writes.
- `AI200-200` (disputed): "Configure an object" fits Request options better than the keyed Document response.

**Misprints that need the original**

- `AI200-137` (confirmed): A wrong option, `if (isNaN(i["tip"] || i["tip"] === null) {`, has unbalanced parentheses. Its explanation relies on that, and repairing it would be a guess.

**Keys that rest on a reading**

- `AI200-009` (confirmed): As written, ORDER BY omits documentType, so Learn's table says a (documentType, uploadDate) index alone won't apply. Two graded options are generous. [Learn](https://learn.microsoft.com/en-us/azure/cosmos-db/index-policy)
- `AI200-125` (confirmed): First statement graded Yes, but the code sets up no tracer provider, so the span may never be recorded or exported. The answer already says so.
- `AI200-154` (confirmed): Graded "Key Vault rotation policy": the answer detail says the built-in policy is for keys, and a database password needs Event Grid plus a function.
- `AI200-161` (confirmed): Selective indexing on queried properties also cuts write RUs. Only Learn's stated preference separates it from the keyed exclude option.


## AZ-104

**Learn and the key disagree**

- `AZ104-029` (disputed): Choose 2, but Isolated also meets all three needs, so three tiers qualify. Already explained in the answer.
- `AZ104-162` (disputed): Bank puts the managed identity last; Learn grants its roles during backup setup. Already explained.

**Out of date**

- `AZ104-494` (confirmed): Key (OS type) rests on an old Windows limit. Learn now offers virtual network deployment for Linux and Windows containers. The answer detail says so.

**Still to check**

- `AZ104-085` (confirmed): Option text treats the Docker bridge as current. Learn says Linux pools use containerd from 1.19; no page read says the bridge is gone. Graded answer unaffected. [Learn](https://learn.microsoft.com/en-us/azure/aks/cluster-configuration)
- `AZ104-478` (confirmed): Exhibit gives storage3 as BlobStorage with Premium performance, an odd pair. Answer holds either way.

**Misprints that need the original**

- `AZ104-131` (confirmed): Exhibit image is missing a quote after location in the VM2 block. Answer holds.
- `AZ104-184` (confirmed): The exhibit image drops the closing bracket on Group1's rule. Needs a corrected image if you want it fixed.
- `AZ104-242` (confirmed): Case study puts cont2 in storage2, but the planned changes create it in storage1. The graded answer follows the table.
- `AZ104-253` (confirmed): The exhibit's JSON has typos ("notAction", "assignableScopes:"). Answers don't change; fixing needs a new image.
- `AZ104-272` (confirmed): Exhibit image has typos ("paramters", "resrouceGroups", "centraus", part1 for par1). Answer holds. Needs a redrawn exhibit.
- `AZ104-374` (confirmed): Point-to-site on a static routing gateway isn't supported (also 373, 379). Answers unchanged. [Learn](https://learn.microsoft.com/en-us/azure/vpn-gateway/vpn-gateway-vpn-faq)
- `AZ104-390` (confirmed): The rule includes versions and snapshots but schemaFields lists only Name. Per the author's note, Learn also requires VersionId, IsCurrentVersion and Snapshot.
- `AZ104-503` (confirmed): Exhibit image has mismatched brackets and wrong property names. Answer holds. Needs a redrawn exhibit.
- `AZ104-562` (confirmed): RG2 sits in West US and the template asks for East US, so a real deployment should fail on RG2.

**Keys that rest on a reading**

- `AZ104-034` (confirmed): Graded option's wording ("trusted directory") isn't on Learn per the report; creation also needs a billing role, and a personal Microsoft account can open a free account. Answer detail says so.
- `AZ104-046` (confirmed): "Only supports Linux containers" is also true. Only the word "benefits" in the stem rules it out.
- `AZ104-056` (confirmed): Region pairing is graded, but Learn now treats pairs as optional and many newer regions have none. Answer detail says so.
- `AZ104-089` (confirmed): "View the configurations" is loose: a Reader sees only some function app settings. Graded Yes kept; answer detail explains.
- `AZ104-101` (confirmed): The password reset is arguable: Learn doesn't cover it for Replace existing, and restore swaps the OS disk. Already disclosed.
- `AZ104-113` (confirmed): Judgment call: a GPO startup script can also run the scripts on domain-joined VMs. The answer detail says so.
- `AZ104-130` (confirmed): "Must modify the Authentication method" is strong: Learn also lets a service principal get pull rights. The answer detail says so.
- `AZ104-152` (confirmed): Learn doesn't compare downtime directly; the graded first step is an inference. Already disclosed.
- `AZ104-172` (confirmed): Exhibit shows no cooldown. "3 at 9:15" rests on the five-minute default.
- `AZ104-187` (confirmed): Author found no page defining the pre-check states, so the link to Warning is an inference. Already disclosed.
- `AZ104-203` (confirmed): Running the Bicep file straight against RG1 needs no scope change. scope is just the only listed property that names a destination.
- `AZ104-237` (confirmed): Exhibit gives a duration for scale-out only. "2 virtual machines" assumes five minutes covers scale-in too.
- `AZ104-289` (confirmed): Exhibit doesn't show VM1's power state. "Start VM1" is inferred from the steps for adding a NIC.
- `AZ104-416` (confirmed): Default policies in new vaults could lower a strict count of six. Already disclosed.
- `AZ104-462` (confirmed): Learn says most exported values are hard-coded but doesn't name size, image or username. Added parameters would open them.
- `AZ104-544` (confirmed): The portal half of the key rests on the source. The author found no portal steps for the autoscaler on Learn's scaling page. Already disclosed.
- `AZ104-559` (confirmed): Third statement needs "after 30 days" read as time since rehydration.


## AZ-305

**Learn and the key disagree**

- `AZ305-023` (disputed): Stays disputed, True scores.
- `AZ305-085` (disputed): Graded APIM Premium. Application Gateway with WAF also offers private-only, mTLS and rate limits, and the stem says minimize costs.
- `AZ305-110` (disputed): Stem never names the circuit SKU, so 4 hubs (key) and 3 hubs (with Premium) both hold. [Learn](https://learn.microsoft.com/en-us/azure/virtual-wan/virtual-wan-expressroute-about)
- `AZ305-147` (dual-accepted): Two answers kept: Learn supports Connect Health, the source keys an action group.
- `AZ305-214` (disputed): Audit storage region. Graded Yes/No/No (portal rule); Learn allows any region with other methods. Lesson says so.
- `AZ305-233` (disputed): One policy or two. Both kept, card has "In the exam".
- `AZ305-258` (disputed): Redundancy: graded GRS, Learn gives a case for ZRS. Lesson says so.
- `AZ305-271` (disputed): Graded Hyperscale. Active geo-replication works in all Azure SQL Database tiers, so plain Azure SQL Database also meets the requirements.
- `AZ305-272` (dual-accepted): IMDS or Microsoft identity platform. Both kept, card has "In the exam".
- `AZ305-332` (disputed): Graded IoT Central for flagging. Learn lists Functions as a Stream Analytics output and doesn't list IoT Central.

**Out of date**

- `AZ305-097` (confirmed): Azure Blueprints retires on 31 January 2027, so the question goes stale soon.
- `AZ305-273` (dual-accepted): Keys the TCO calculator. Its old URL now redirects to a Tech Community post with no readable body. Check whether it's retired. [Learn](https://azure.microsoft.com/en-us/pricing/tco/calculator/)

**Still to check**

- `AZ305-222` (confirmed): Learn is mixed on reservations for elastic pools; the 99.99% figure wasn't checked against the SLA document.

**Misprints that need the original**

- `AZ305-063` (confirmed): "Every availability zone" doesn't match Cosmos DB, where zone redundancy is set per region. Lesson says so.
- `AZ305-070` (confirmed): The stem logs to storage1, but its table lists only storage2. Looks like a misprint of storage2. Needs the original.
- `AZ305-227` (confirmed): Container is named "Contained" in the stem, likely an OCR slip for "Container1". Needs the original; answer unaffected.
- `AZ305-231` (confirmed): Never says App1 is a web app, which application proxy assumes. Adding it would be a guess.
- `AZ305-296` (confirmed): Says each answer is a complete solution, but the virtual network and routing table only work together.
- `AZ305-323` (confirmed): Every VNet uses 172.16.0.0/16 while all connect to the same on-premises networks. Overlaps normally break routing; answer unaffected.
- `AZ305-325` (confirmed): Calls all three apps "web apps", though none serves web pages. Answer unaffected.

**Keys that rest on a reading**

- `AZ305-070` (confirmed): Data Factory is our inference; no Learn page recommends it for this order flow. The answer detail already says so.
- `AZ305-111` (confirmed): "Automated recovery" still needs a click or a script to start.
- `AZ305-118` (confirmed): Data Lake Storage Gen2 would also work.
- `AZ305-139` (confirmed): Only the best pair on its list; Cosmos DB data roles are Learn's current route.
- `AZ305-141` (confirmed): Learn doesn't promise survival of two failed zones.
- `AZ305-150` (confirmed): Learn says "autoscaling" for serverless, but the pool's total size stays manual.
- `AZ305-187` (confirmed): VM1 graded Resource Mover. A resource group move normally runs from the portal, PowerShell or CLI; Resource Mover is only the best listed option.
- `AZ305-196` (confirmed): The pool modes are a best fit; the second job's mode rests on inference, as the answer detail says.
- `AZ305-217` (confirmed): Graded Premium. The cost half rests on entry sizes and replica billing; no price ranking found, and Hyperscale can compete.
- `AZ305-247` (confirmed): Graded data collection endpoint; the report says Learn no longer requires one for JSON logs. Best fit only.
- `AZ305-313` (confirmed): A strict count gives 1 management group (finance only, IT under root). Graded 2.
- `AZ305-318` (confirmed): Graded new Premium v3 plan. Scaling up also works if the plan's Maximum available zones is above 1; the stem doesn't say.
- `AZ305-324` (confirmed): One job works technically; cost and speed point to two.
- `AZ305-338` (confirmed): Best fit: VM2 needs the agent too. Lesson says so.


## AZ-700

**Learn and the key disagree**

- `AZ700-119` (disputed): Decided: the owner marked it disputed on 25 December 2026. The source keys static routes for NVA1. Learn says a static route can't direct traffic to an NVA in the hub, only routing intent can, and routing intent would catch VNet2. [Learn](https://learn.microsoft.com/en-us/azure/virtual-wan/static-routes)
- `AZ700-143` (disputed): The table omits Policy1's location, so Reader on RG2 stays disputed.
- `AZ700-158` (disputed): The stem never gives FD1's tier.

**Out of date**

- `AZ700-372` (confirmed): Linux half relies on Azure VPN Client for Linux, which Learn retired on 31 August 2026. Answer and lesson flag it.

**Misprints that need the original**

- `AZ700-095` (confirmed): "Configure LBGW1 to reference LBS1" runs backwards: the existing load balancer's frontend (LBS1) holds the reference to the gateway (LBGW1). The graded answer still fits.
- `AZ700-118` (confirmed): VM2 sits in Subnet2, which the exhibit table never lists. Counting it gives 4; graded 3 relies on the "minimum" reading.
- `AZ700-198` (confirmed): `fd00:db8:deca:deed:/48` isn't valid IPv6 notation. The intended prefix would be a guess; needs the original.
- `AZ700-215` (confirmed): The exhibit gives East US and UK South the same endpoint name, app1-na.azurewebsites.net. Probably a source typo; the image needs an edit. Answer unaffected.
- `AZ700-225` (confirmed): Prompt says "Route table for Conn1", but Learn puts that route on the NVA's network connection, Conn2 here.
- `AZ700-302` (confirmed): Zone is named `contosoazure`, a single label that Learn says private DNS doesn't support. A new name would be a guess.
- `AZ700-359` (dual-accepted): Stem and tiles say Subnet11/12; "Subnet1 contains only VM1" and the exhibit rows say Subnet1/2. Exhibit needs fixing.
- `AZ700-382` (confirmed): Exhibit gives peered VNet1 and VNet2 the same address range, which Azure doesn't allow. Needs a corrected exhibit.

**Keys that rest on a reading**

- `AZ700-071` (confirmed): The exhibit shows only rule 920300 (Notice, 2 points; blocking starts at 5), so it can't cause a 403 alone. Yes still holds for the logged cause.
- `AZ700-091` (confirmed): Stem says several orders are accepted, but only one order is graded. Consent could also follow the gateway change.
- `AZ700-102` (confirmed): Stem asks for a rule that "allows only" FD1, but a lone allow rule lets other requests reach later rules. Blocking on header mismatch would do it.
- `AZ700-132` (confirmed): KeyVault2 (RBAC) also works through a Front Door managed identity.
- `AZ700-183` (dual-accepted): Stem never says if Circuit1 is a provider or Direct circuit. On Direct, neither network change would be needed.
- `AZ700-198` (confirmed): /25 wins on usable addresses across the network; counting VM addresses alone, /26 wins (177 vs 123).
- `AZ700-220` (confirmed): Stem doesn't say if IP1 is static. A dynamic address would need to be made static before disassociating; check on Learn's public IP upgrade page.
- `AZ700-273` (confirmed): Graded 3 assignments assumes a consistent design. A mixed design could manage with 2.
- `AZ700-287` (confirmed): Statement 2 ("must" use 10.3.1.4) holds only if VNet2 has to use this resolver; exhibits show no network path.
- `AZ700-288` (confirmed): FastPath over peering needs ExpressRoute Direct and the case names no circuit type. On a provider circuit, gateway transit loses FastPath.
- `AZ700-340` (dual-accepted): The NSG half of the answer rests on a single Learn troubleshooting page.
- `AZ700-359` (dual-accepted): Learn's troubleshooting page allows resizing a subnet in use, so neither graded sequence is strictly needed. Answer already says so.
- `AZ700-365` (confirmed): The two keyed rules alone don't limit Azure SQL to East US. That also takes a deny to the Sql tag.
- `AZ700-376` (confirmed): Learn scales connections with NAT IPs, which isn't an option. Extra frontends help only with more Private Link services.
- `AZ700-390` (confirmed): The author reports that Learn doesn't say whether the Basic tier autoscales.


## GH-300

**Learn and the key disagree**

- `GH300-079` (disputed): Learn documents asking Copilot in Visual Studio's Watch windows, so that unkeyed option is true in one IDE.

**Still to check**

- `GH300-088` (confirmed): Two-year engagement data figure rests on GitHub's Copilot Trust Center FAQ, not re-opened. Check it there.

**Misprints that need the original**

- `GH300-103` (confirmed): Stem says "endpoint is" but asks for two answers.
- `GH300-124` (confirmed): Distractor "Utilize to interpret developer's thoughts" is garbled. Left as is, since the repair would be a guess.

**Keys that rest on a reading**

- `GH300-017` (confirmed): "Codebase-aware" as Enterprise-only rests on Learn's module. GitHub's indexing page ties indexing to no plan.
- `GH300-062` (confirmed): Learn defines few-shot by examples, and no option says "examples". The keyed "mechanism" option is a poor fit.
- `GH300-076` (confirmed): "Code-completion" with chat history fits Copilot Chat only. Docs don't list chat history as an inline suggestion input.
- `GH300-084` (confirmed): No page read names "design patterns" as knowledge base content. It follows only from the Markdown rule.
- `GH300-102` (confirmed): "Ability to handle complex code structures" reads as a strength but is graded as a limitation.
- `GH300-108` (confirmed): Stem asks for one policy limiting Copilot to specific repositories. GitHub documents no single switch.
- `GH300-120` (confirmed): Key says describe "your role"; GitHub usually assigns the role to Copilot.
- `GH300-122` (confirmed): Stem says "every" IDE, but the feature matrix shows no Chat for NeoVim.
- `GH300-127` (confirmed): Every option says "ensure fairness", which Learn promises for no method.
- `GH300-129` (confirmed): Keyed "annotating" isn't GitHub's word for what Copilot Chat does.
- `GH300-133` (confirmed): Learn backs the snippets and GitHub Docs the templates; no page states the whole keyed sentence.
- `GH300-145` (confirmed): GitHub's mobile chat page doesn't describe feedback. The key rests on the general chat guide.
- `GH300-152` (confirmed): "Plan coding tasks" is unkeyed, yet several IDEs now have a plan mode or plan agent.
- `GH300-170` (confirmed): Unkeyed "where to get the content from" overlaps with the keyed documentation link.


## GH-600

**Learn and the key disagree**

- `GH600-112` (disputed): No option fully fixes the scope: a permissions block can't name repositories. Already marked disputed and explained.
- `GH600-115` (disputed): Learn also gives the plan.md dependency check to people. The lesson shows both sides.

**Out of date**

- `GH600-082` (confirmed): Graded option says memories expire after 28 days. GitHub now gives a 90-day default. The answer and lesson already explain it. [Learn](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory)

**Misprints that need the original**

- `GH600-001` (confirmed): Stems refer to a "deck" the reader can't see.
- `GH600-075` (confirmed): Options use "copilot agent run", which GitHub doesn't document, and "search" isn't a permission kind. The answer already says so.
- `GH600-079` (dual-accepted): Says code changes start "right away", yet the handoff has send set to false, which should wait for the user. Graded answers still hold.
- `GH600-088` (confirmed): An option names repo1, which belongs to the Contoso case; Litware has no repo1.
- `GH600-136` (confirmed): The hooks snippet repeats the postToolUse key in one JSON object. A real file has one list per event. Needs the original exhibit to repair.

**Keys that rest on a reading**

- `GH600-016` (confirmed): Graded match says audit history shows "every agent action", stronger than GitHub's docs. GH600-022 has a note saying so; 016 has none.
- `GH600-068` (confirmed): A ruleset can also require code owner review, but no option pairs it with CODEOWNERS.
- `GH600-095` (confirmed): All four "message 0 returned" lines sit beside small-model requests (wrapper, title, progress), none beside editAgent. The exp's "proves the replies" leans on those.
- `GH600-100` (disputed): "GitHub MCP server is enabled" is keyed No, yet the log also passes [github] to the SDK. Lesson and card show both readings.
- `GH600-104` (disputed): github.workflow with github.ref meets the requirement as well as the keyed expression. Both are shown.
- `GH600-107` (confirmed): Tool misuse is a loose fit: the error looks like a tool that didn't load (environment), which isn't offered. Already noted in the answer.
- `GH600-111` (confirmed): Graded order: the first two steps could be swapped.
