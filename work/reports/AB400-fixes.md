# AB-400: fixes applied on 25 December 2026

Small corrections to option explanations, answers, stems and options, each with the page that says so. The authors of the lesson rewrite flagged them, and every one was checked against that page before it went in. A plain misprint has `source: none`. No answer and no verdict changed.

## AB400-167
part: answer
old: It's the only option that can run for six minutes. The asynchronous service runs it as one tracked system job, while every other option hits a hard ceiling: two minutes for plug-ins and real-time workflows, 60 seconds for a webhook.
new: It's the option built for a six-minute job. The asynchronous service runs it as one tracked system job. Plug-ins stop at two minutes and webhooks at 60 seconds. A real-time workflow has no overall cap, but Learn calls anything over two minutes probably too long.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/workflow-custom-actions
why: Learn says "there are no specific restrictions on the amount of overall time the action itself can take", and calls over 2 minutes "probably too long".

## AB400-167
part: exp c2
old: It's the one transactional option, and that cap is why Learn points a job of <i>up to six minutes</i> elsewhere.
new: It's the one transactional option, but that warning rules it out for <i>up to six minutes</i>.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/workflow-custom-actions
why: Learn says "there are no specific restrictions on the amount of overall time the action itself can take", and calls over 2 minutes "probably too long".

## AB400-306
part: exp c1
old: <b>Correct: yes, a GUID primary key is the key shape a virtual table requires.</b>
new: <b>Correct: yes, a GUID primary key is a key shape virtual tables accept.</b>
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-306
part: answer
old: Using GUIDs as the source's own keys is the most direct way to satisfy it.
new: Using GUIDs as the source's own keys is the most direct way to satisfy it. Learn's virtual table limits page also allows an integer key for SQL.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1015
part: exp c1
old: It misses the integer-key row, because Learn requires a GUID primary key.
new: It loses the integer-key row on Learn's get-started rule of a GUID key, though Learn also allows integers for SQL.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1015
part: answer
old: Virtual tables need a GUID primary key, a custom connector
new: Virtual tables are built around GUID keys, a custom connector
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1015
part: answer
old: Virtual tables require a GUID primary key.
new: Learn's get-started page requires a GUID key for virtual tables, though another page allows integers for SQL.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1015
part: walkthrough
old: A virtual table expects a GUID, because Dataverse identifies rows that way.
new: A virtual table usually needs a GUID, because Dataverse identifies rows that way.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1015
part: walkthrough
old: Learn's guide asks for a GUID primary key in the outside table, and an integer doesn't meet that.
new: Learn's get-started guide asks for a GUID primary key in the outside table, though its limits page allows an integer for SQL.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1015
part: walkthrough
old: doesn't match the GUID a virtual table expects, so the custom connector takes that row.
new: doesn't match the GUID a virtual table usually needs, so the custom connector takes that row.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1015
part: exam
old: A virtual table expects a GUID key.
new: Virtual tables are built around GUID keys.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1031
part: exp c2
old: <b>Incorrect: a GUID key is a requirement of every virtual table, so this solution meets the goal.</b>
new: <b>Incorrect: a GUID key satisfies what virtual tables ask for, so this solution meets the goal.</b>
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1031
part: answer
old: Learn says every table in the external data source must have a GUID primary key, because
new: Learn's get-started page says every table in the external data source must have a GUID primary key (its limits page also allows integers for SQL), because
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/limits-tshoot-virtual-tables
why: The limits page says "SQL can use a GUID or an integer field", while the get-started list asks for a GUID.

## AB400-1117
part: exp c2
old: created at sign-up is <q>set to tenant home location</q>, here North America, and Learn calls these
new: made in the admin portal takes the location you choose, so pick North America. Learn calls these
source: https://learn.microsoft.com/en-us/power-platform/admin/environments-overview
why: Learn says admin-portal creation lets you "specify the location", and "Developer Plan sign-up no longer creates a developer environment starting November 15, 2026".

## AB400-1117
part: exp c4
old: The developer environment is the type Learn ties to the tenant home location and to a single owner, which fits one person debugging.
new: Learn intends a developer environment for its owner alone, which fits one person debugging.
source: https://learn.microsoft.com/en-us/power-platform/admin/environments-overview
why: Learn says admin-portal creation lets you "specify the location", and "Developer Plan sign-up no longer creates a developer environment starting November 15, 2026".

## AB400-1117
part: answer
old: rests on the developer environment's tie to the tenant home location and its single-owner purpose.
new: rests on the developer environment's single-owner purpose. Its automatic tie to the home location came from Developer Plan sign-up, which stopped creating environments on 15 November 2026.
source: https://learn.microsoft.com/en-us/power-platform/admin/environments-overview
why: Learn says admin-portal creation lets you "specify the location", and "Developer Plan sign-up no longer creates a developer environment starting November 15, 2026".

## AB400-1117
part: walkthrough
old: and it's the type Learn links to the tenant's home location.
new: and you can place it in North America.
source: https://learn.microsoft.com/en-us/power-platform/admin/environments-overview
why: Learn says admin-portal creation lets you "specify the location", and "Developer Plan sign-up no longer creates a developer environment starting November 15, 2026".

## AB400-1117
part: exam
old: the developer environment is the one tied to a single owner and the home location.
new: the developer environment is the one meant for a single owner.
source: https://learn.microsoft.com/en-us/power-platform/admin/environments-overview
why: Learn says admin-portal creation lets you "specify the location", and "Developer Plan sign-up no longer creates a developer environment starting November 15, 2026".

## AB400-1185
part: exp c1
old: Learn says rules <q>run when a form is opened by a user and when a field value changes on that open form</q>, so it has no before-and-after view and no schedule.
new: Learn's FAQ says rules <q>run when a form is opened by a user</q> and on field changes there, and its scope table adds the server for Entity scope. Neither gives old values or a schedule.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-create-business-rule
why: The scope table sets Entity to "Model-driven app forms and server", which the FAQ quote alone leaves out.

## AB400-1387
part: exp c2
old: <b>Not used: a business rule only runs while someone has the form open.</b>
new: <b>Not used: a business rule can't wait ten days or call Slack.</b>
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-create-business-rule
why: The scope table sets Entity to "Model-driven app forms and server", and server rules run as "synchronous plugins".

## AB400-1387
part: exp c2
old: but Learn says <q>Business rules are run on clients.</q> Nothing fires on day 10 unless a user happens to open the account, and a business rule can't call Slack.
new: but it has no timer. It runs on a form or, with Entity scope, when a row is saved, so day 10 alone triggers nothing. It can't call Slack either.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-create-business-rule
why: The scope table sets Entity to "Model-driven app forms and server", and server rules run as "synchronous plugins".

## AB400-1387
part: exp c2
old: (no-code form logic that sets, shows or validates columns)
new: (no-code logic that sets, shows or validates columns)
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-create-business-rule
why: The scope table sets Entity to "Model-driven app forms and server", and server rules run as "synchronous plugins".

## AB400-1407
part: exp c4
old: <b>Wrong host for the perform row: a plug-in shares a two-minute limit and has nowhere to keep HR's password.</b>
new: <b>Wrong host for the perform row: a plug-in has a two-minute limit and no way to prompt HR for a password.</b>
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/access-web-services
why: Learn only says there is "no provision for prompting the logged on user for credentials, or saving those credentials".

## AB400-1187
part: stem
old: when the main form in saved.
new: when the main form is saved.
source: none
why: Typo.

## AB400-1064
part: stem
old: based on a delivery is entered in the system
new: based on when a delivery is entered in the system
source: none
why: Missing word.

## AB400-1015
part: exp c1
old: <q>Rows based on virtual tables are available in all clients including custom clients developed using the Dataverse web services.</q>
new: <q>Rows based on virtual tables are available in all clients</q>, custom ones included.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/virtual-entities/get-started-ve
why: Same page sentence, quote cut to under 15 words.

## AB400-1187
part: walkthrough
old: The stem asks to <i>trigger a business rule when the main form in saved</i>. Saving is the server's work, so look for the setting that reaches the server. <i>One specific form</i> and <i>All Forms</i> both stop at the browser. The ModifiedOn idea relies on a trigger that business rules don't have. Setting the scope to Entity is the only choice that includes the server, so it's the answer.
new: The stem asks to <i>trigger a business rule when the main form is saved</i>. Saving is the server's work, so look for the setting that reaches the server. <i>One specific form</i> and <i>All Forms</i> both stop at the browser. The ModifiedOn idea relies on a trigger that business rules don't have. Setting the scope to Entity is the only choice that includes the server, so it's the answer.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-create-business-rule
why: Typo carried from the stem; the fact is unchanged.

## AB400-1187
part: exam
old: - <i>when the main form in saved</i> → **set the scope to Entity**
new: - <i>when the main form is saved</i> → **set the scope to Entity**
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/data-platform-create-business-rule
why: Typo carried from the stem; the fact is unchanged.

## AB400-773
part: exp c3
old: <b>Incorrect: versions only move forward, so a lower number can't roll anything back.</b>
new: <b>Incorrect: a lower number doesn't meet the version rule for an update.</b>
source: https://learn.microsoft.com/en-us/power-platform/alm/pipelines
why: Learn says that "if the pipeline setting is enabled, you can redeploy previous solution versions", so versions don't only move forward.

part: answer
old: Learn says only higher versions can be deployed or imported
new: pipelines deploy and import only higher versions unless redeployment is enabled
source: https://learn.microsoft.com/en-us/power-platform/alm/pipelines
why: Learn ties "only higher solution versions can be deployed or imported" to the redeploy setting being disabled.

part: walkthrough
old: **Going back also takes a higher number.**
new: **Going back usually takes a higher number too.**
source: https://learn.microsoft.com/en-us/power-platform/alm/pipelines
why: With the pipeline setting enabled, Learn says "you can redeploy previous solution versions".

## AB400-1113
part: walkthrough
old: Only users with the System Administrator or System Customizer role.
new: Learn's admin mode page lets in System Administrators and System Customizers. Its copy page names only System Administrators.
source: https://learn.microsoft.com/en-us/power-platform/admin/copy-environment
why: The copy page says "Only those with System Administrator security roles can sign in", while the admin-mode page adds System Customizer.

## AB400-1205
part: answer
old: Business users edit the value in the standard solution interface without developer tools, flows and plug-ins can both read it, and the Secret type keeps the key itself in Azure Key Vault.
new: Business users edit the value in the standard solution interface without developer tools. The Secret type keeps the key in Azure Key Vault for flows, agents and custom connectors to use.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/environmentvariables-azure-key-vault-secrets
why: Learn says secrets are "limited for use with Power Automate flows, Copilot Studio agents, and custom connectors" and "aren't available for use in other customizations".

## AB400-1355
part: exp c4
old: Learn says <q>Developer environments aren't required to be managed environments.</q>, so these need no extra setup before the next step.
new: Pipelines don't require it to be managed, but Learn now deprecates unmanaged developer environments, with suspension from 15 December 2026. Create it as a managed one.
source: https://learn.microsoft.com/en-us/powerapps/dev-community-plan
why: Learn says unmanaged developer environments "are marked as suspended starting December 15, 2026" and the type continues "only as a managed developer environment".

## AB400-1216
part: exp c4
old: The real failure is the opposite case: with the column missing, the property is undefined, health becomes NaN and the icons come out wrong without any error dialog.
new: Leaving it out is what would hurt: the property is undefined, health becomes NaN and every row gets new_bad, with no error dialog.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/display-custom-icons-instead
why: The function gets "the entire row object specified in layoutxml", so by the code a missing column sends every row to new_bad.

part: answer
old: The exhibits don't show whether Previous Year Annual Revenue is in the Active Accounts view, so the root cause (the column missing from the row data) is an inference from the wrong icons.
new: The exhibits don't show whether Previous Year Annual Revenue is in the Active Accounts view. A missing column would give new_bad on every row, yet the icons differ, so the exhibits don't settle the root cause.
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/display-custom-icons-instead
why: Row data is what's "specified in layoutxml", and by the code a missing value gives new_bad on each row, which the mixed icons contradict.

## AB400-1149
part: option c1
old: Global Discover Service Role
new: Global Discovery Service Role
source: none
why: Plain typo in the role name.

## AB400-1417
part: exp c2
old: The option's customer connector reads as a custom connector, which Learn calls
new: Learn calls a custom connector
source: https://learn.microsoft.com/en-us/connectors/custom-connectors/
why: With the option's typo repaired, the sentence that explained it goes; Learn calls it "a wrapper around a REST API".

part: option c2
old: Create a customer connector
new: Create a custom connector
source: none
why: Plain typo for "custom connector".

## AB400-1267
part: stem
old: [ThisItem | Self.Selected.Item | ThisRecord]
new: [ThisItem | Self.Selected.Item | ThisRecord],
source: none
why: The formula lacks the comma after the record argument.

## AB400-1374
part: stem
old: removed from the form based.
new: removed from the form.
source: none
why: Stray word at the end of the sentence.

## AB400-773
part: exp c1
old: <q>An update must have a higher major, minor, build, or revision number than the parent solution.</q>
new: an update <q>must have a higher major, minor, build, or revision number than the parent solution.</q>
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/update-solutions
why: The quote ran past 14 words and blocked the checker; the page reads "An update must have a higher major, minor, build, or revision number".

## AB400-773
part: exp c4
old: Learn warns that <q>Deleting a managed solution deletes all the components in the managed solution as well as any related data.</q>
new: Learn warns that deleting a managed solution removes every component in it <q>as well as any related data.</q>
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/update-solutions
why: The quote ran past 14 words and blocked the checker; the page reads "deletes all the components in the managed solution as well as any related data".

## AB400-1113
part: exp c5
old: <q>disabling anything that could be running in the copy environment and impacting external service components</q>
new: disabling whatever runs in the copy and is <q>impacting external service components</q>
source: https://learn.microsoft.com/en-us/power-platform/admin/copy-environment
why: The quote ran past 14 words and blocked the checker; the page reads "impacting external service components".

## AB400-1113
part: exp c4
old: Learn says <q>After the copy process is complete, the target environment is placed in Administration mode and background operations are disabled.</q>
new: Learn says that after the copy, <q>the target environment is placed in Administration mode and background operations are disabled.</q>
source: https://learn.microsoft.com/en-us/power-platform/admin/copy-environment
why: The quote ran past 14 words and blocked the checker; the page reads "the target environment is placed in Administration mode".

## AB400-1355
part: exp c3
old: <q>A pipeline must have at least one development environment and one stage before it can run.</q>
new: a pipeline needs <q>at least one development environment and one stage before it can run.</q>
source: https://learn.microsoft.com/en-us/power-platform/alm/custom-host-pipelines
why: The quote ran past 14 words and blocked the checker; the page reads "at least one development environment and one stage before it can run".

## AB400-1355
part: exp c1
old: <q>grants access to run one or more pipelines. It doesn't grant access to create, edit, or delete pipelines.</q>
new: <q>grants access to run one or more pipelines.</q> It gives no right to create, edit or delete them.
source: https://learn.microsoft.com/en-us/power-platform/alm/custom-host-pipelines
why: The quote ran past 14 words and blocked the checker; the page reads "It doesn't grant access to create, edit, or delete pipelines".

## AB400-1216
part: exp c5
old: <q>The LCID parameter enables you to specify tooltip text for the icon in multiple languages.</q>
new: <q>The LCID parameter enables you to specify tooltip text in multiple languages.</q>
source: https://learn.microsoft.com/en-us/power-apps/maker/data-platform/display-custom-icons-instead
why: The quote ran past 14 words and blocked the checker; the page reads "specify tooltip text in multiple languages".

## AB400-1374
part: exp c1
old: <q>you needed to manually add the column to the form, and then configure the control to be hidden.</q>
new: <q>you needed to manually add the column to the form,</q> then hide its control.
source: https://learn.microsoft.com/en-us/power-apps/developer/model-driven-apps/web-resource-dependencies
why: The quote ran past 14 words and blocked the checker; the page reads "and then configure the control to be hidden".

## AB400-1374
part: exp c3
old: Learn built them because <q>Scripts that are initiated from the command bar don't have a place where dependent columns can be registered.</q>
new: Learn built them because command bar scripts <q>don't have a place where dependent columns can be registered.</q>
source: https://learn.microsoft.com/en-us/power-apps/maker/model-driven-apps/form-properties-legacy
why: The quote ran past 14 words and blocked the checker; the page reads "Scripts that are initiated from the command bar".

## AB400-800
part: answer
old: alongside a limit of 52 concurrent requests.
new: alongside a concurrent request limit of 52 or higher.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/api-limits
why: Learn's default limits table gives concurrent requests as "52 or higher".

## AB400-1350
part: exp c2
old: <b>Correct: no, output parameters fill only after the save and display nothing.</b> Learn says the system <q>doesn't populate the OutputParameters until after the database transaction</q>, so they exist only in PostOperation, once the record is written.
new: <b>Correct: no, output parameters fill only after the main operation and display nothing.</b> Learn says they're only available to plug-ins registered in the PostOperation stage, once the record is written.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/understand-the-data-context
why: The page says they're "only available" in "PostOperation"; its "after the database transaction" wording clashes with the event framework page, which puts PostOperation "within the database transaction".

part: answer
old: filled only after the database transaction.
new: available only in PostOperation, after the main operation.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/event-framework
why: PostOperation "Occurs after the main system operation and within the database transaction".

## AB400-1261
part: exp c4
old: Learn says to <q>Include If-None-Match: null header in the request body to override browser caching of Web API request.</q>
new: Learn says to include the <code>If-None-Match: null</code> header to override browser caching of Web API requests.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/compose-http-requests-handle-errors
why: The page lists it under "HTTP headers" to "override browser caching"; its "in the request body" phrase is wrong for a header.

## AB400-1259
part: option c3
old: customer API
new: custom API
source: none
why: Typo.


## AB400-1295
part: stem
old: IServiceprovider serViceprovider
new: IServiceProvider serviceProvider
source: none
why: Casing typos; line 04 uses serviceProvider.

part: stem
old: InvalidPluginExcecustionException
new: InvalidPluginExecutionException
source: none
why: Misspelled exception name.

## AB400-148
part: prompt p2
old: Attributes(LogicalName=telephone1)
new: Attributes(LogicalName='telephone1')
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/webapi/retrieve-metadata-name-metadataid
why: Learn's example quotes the value: "Attributes(LogicalName='emailaddress1')".

## AB400-800
part: exp c3
old: Learn says the opposite happens: <q>The system limits only those user accounts that make extraordinary demands. Other users don't experience any impact.</q>
new: Learn says the opposite happens: only accounts making extraordinary demands get limited, and other users feel no impact.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/api-limits
why: The quote ran past the 14-word cap; same point in our own words. Page says: "limits only those user accounts that make extraordinary demands".

## AB400-1350
part: exp c1
old: Learn says OutputParameters <q>represent the value of the OrganizationResponse.Results property that represents the return value of the operation.</q>
new: Learn says OutputParameters hold the <code>OrganizationResponse.Results</code> value, which is what the operation returns.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/understand-the-data-context
why: The quote ran past the 14-word cap; same point in our own words. Page says: "represents the return value of the operation".

## AB400-1259
part: exp c1
old: is mandatory here: <q>Functions must return some data. You must include at least one response property for the custom API to be valid.</q>
new: is mandatory here: Learn says functions must return data, so a valid custom API needs at least one.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/custom-api
why: The quote ran past the 14-word cap; same point in our own words. Page says: "at least one response property".

## AB400-1259
part: exp c4
old: but Learn says <q>Your private messages work regardless of whether the Web API CSDL $metadata document advertises them.</q>
new: but Learn says private messages still work even though <code>$metadata</code> doesn't advertise them.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/custom-api
why: The quote ran past the 14-word cap; same point in our own words. Page says: "Your private messages work regardless".

## AB400-1293
part: exp c2
old: and Learn warns <q>you can unintentionally trigger plug-in registration events by retrieving columns you are not working with and issuing an update.</q>
new: and Learn warns that updating with columns you only retrieved can trigger plug-in events by accident.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/best-practices/work-with-data/retrieve-specific-columns-entity-via-query-apis
why: The quote ran past the 14-word cap; same point in our own words. Page says: "unintentionally trigger plug-in registration events".

## AB400-1293
part: exp c3
old: Learn says images give <q>much better performance than including code in a plug-in to retrieve a table just to compare the attribute values.</q>
new: Learn says images perform much better than retrieving the row in plug-in code just to compare values.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/understand-the-data-context
why: The quote ran past the 14-word cap; same point in our own words. Page says: "much better performance".

## AB400-1293
part: exp c4
old: Learn says <q>For an Update operation that is registered in the PostOperation stage you can have both a Pre Image AND a Post Image.</q>
new: Learn says an Update step in PostOperation can have both a pre-image and a post-image.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/register-plug-in
why: The quote ran past the 14-word cap; same point in our own words. Page says: "both a Pre Image AND a Post Image".

## AB400-1293
part: exp c5
old: is where Learn says <q>If you want to change any values for an entity included in the message, you should do it here.</q>
new: is where Learn says to change any values of an entity included in the message.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/event-framework
why: The quote ran past the 14-word cap; same point in our own words. Page says: "you should do it here".

## AB400-1295
part: exp c5
old: and Learn says in PreOperation <q>you can read and change the values of the InputParameters so that you can control the expected outcome of the data operation.</q>
new: and Learn says PreOperation code can read and change InputParameters to control the outcome.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/understand-the-data-context
why: The quote ran past the 14-word cap; same point in our own words. Page says: "read and change the values of the InputParameters".

## AB400-1295
part: exp c6
old: Learn says of PreOperation: <q>If you want to change any values for an entity included in the message, you should do it here.</q>
new: Learn says PreOperation is the place to change any values of an entity included in the message.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/event-framework
why: The quote ran past the 14-word cap; same point in our own words. Page says: "you should do it here".

## AB400-1274
part: exp c6
old: One tick is 100 nanoseconds, so the comparison stays accurate to the minute and beyond.
new: One tick is 100 nanoseconds, so <code>ticks</code> itself loses no precision.
source: https://learn.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings
why: The printed format has MM in the minutes position, and Learn says "MM" is "The month, from 01 to 12", so the comparison isn't accurate to the minute.

## AB400-1274
part: answer
old: - **Inner of the second pair, getFutureTime.** `(7, 'Day')` is an interval and a unit: now plus seven days.
new: - **Inner of the second pair, getFutureTime.** `(7, 'Day')` is an interval and a unit: now plus seven days.

The question's format string has `MM` where the minutes belong. `MM` means the month, so a real flow needs `mm` there to be accurate to the minute.
source: https://learn.microsoft.com/en-us/dotnet/standard/base-types/custom-date-and-time-format-strings
why: Learn gives "MM" as "The month, from 01 to 12" and "mm" as "The minute, from 00 to 59".

## AB400-1317
part: stem
old: You are an integration that sends
new: You are designing an integration that sends
source: none
why: A word is missing, and the sister question in the series reads "You are designing an integration that sends".

## AB400-102
part: stem
old: You need to configure the Data service.
new: You need to configure the Data Export Service.
source: none
why: The word Export dropped out, as the sentence before names the Data Export Service.

## AB400-149
part: prompt p2
old: use the data link to query
new: use the delta link to query
source: none
why: Misprint of "delta link".

## AB400-149
part: prompt p3
old: use the data link with
new: use the delta link with
source: none
why: Misprint of "delta link".

## AB400-1335
part: stem
old: var request = new RetrieveEntityChangeRequest();
new: var request = new RetrieveEntityChangesRequest();
source: https://learn.microsoft.com/en-us/dotnet/api/microsoft.xrm.sdk.messages.retrieveentitychangesrequest
why: Learn names the class RetrieveEntityChangesRequest.

## AB400-1335
part: stem
old: RetrieveEntityChangeResponse response = (RetrieveEntityChangeResponse) orgservice.Execute(request);
new: RetrieveEntityChangesResponse response = (RetrieveEntityChangesResponse) orgservice.Execute(request);
source: https://learn.microsoft.com/en-us/dotnet/api/microsoft.xrm.sdk.messages.retrieveentitychangesrequest
why: Learn names the response class RetrieveEntityChangesResponse.

## AB400-1323
part: stem
old: 11. UpsertRequest updcontact = new UpsertRequest ();
12. {
13.    Target = contact;
14. }
new: 11. UpsertRequest updcontact = new UpsertRequest ()
12. {
13.    Target = contact
14. };
source: none
why: Misplaced semicolons break the object initializer.

## AB400-149
part: exp c1
old: Learn says <q>Delta links are opaque, service-generated links that the client uses to retrieve subsequent changes to a result.</q>
new: Learn describes a delta link as an opaque, service-generated link for fetching a result's later changes.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-change-tracking-synchronize-data-external-systems
why: The quote runs over the 14-word cap, so the checker refuses the question; the page's sentence reads the same.

## AB400-149
part: exp c3
old: Learn says <q>Changes are returned if the last token is within a default value of seven days.</q>
new: Learn says the server returns changes only if the last token is under seven days old by default.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-change-tracking-synchronize-data-external-systems
why: The quote runs over the 14-word cap, so the checker refuses the question; the page's sentence reads the same.

## AB400-1317
part: exp c2
old: Learn says that <q>if the response StatusCode value isn't within the 2xx range to indicate success, the operation fails</q>,
new: Learn says the operation fails <q>if the response StatusCode value isn't within the 2xx range</q>,
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-webhooks
why: The quote runs over the 14-word cap, so the checker refuses the question; the page's sentence reads the same.

## AB400-1323
part: exp c3
old: <q>Remove any data from the Target Entity.Attributes collection that uses the same keys as the Target Entity.KeyAttributes collection</q>
new: remove from the Target's Attributes any entry that uses the same key as one in KeyAttributes
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-upsert-insert-update-record
why: The quote runs over the 14-word cap, so the checker refuses the question; the page's sentence reads the same.

## AB400-1323
part: exp c5
old: Learn says this rule <q>ensures that you can't update the alternate key values of a record when you're using those alternate key values to identify it</q>.
new: Learn says this rule means <q>you can't update the alternate key values of a record</q> while they identify it.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-upsert-insert-update-record
why: The quote runs over the 14-word cap, so the checker refuses the question; the page's sentence reads the same.

## AB400-1323
part: exp c8
old: <q>don't include the alternate key data in the portion of the request that represents the data to save</q>
new: to leave the alternate key data out of the data to save
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-upsert-insert-update-record
why: The quote runs over the 14-word cap, so the checker refuses the question; the page's sentence reads the same.

## AB400-1335
part: exp c7
old: <q>the client gets the deleted item even if they didn't have the item to begin with.</q>
new: <q>the client gets the deleted item</q> even if it never had the item.
source: https://learn.microsoft.com/en-us/power-apps/developer/data-platform/use-change-tracking-synchronize-data-external-systems
why: The quote runs over the 14-word cap, so the checker refuses the question; the page's sentence reads the same.

## AB400-817
part: exp c2
old: <b>Incorrect: a substring search with in reads the whole table, and Dataverse doesn't list it as delegable.</b>
new: <b>Incorrect: a substring search with in reads the whole table, so it isn't the one to prefer.</b>
source: https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/optimized-query-data-patterns
why: Learn says to prefer an expression that uses an index "like StartsWith or Filter instead of one that reads the entire table like In".

part: exp c2
old: is missing from the Dataverse delegation table, and Learn says
new: can delegate to Dataverse on text columns, but Learn says
source: https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/connections/connection-common-data-service
why: The Dataverse delegation table has a row "In (substring)" with "Yes" under Text.

part: exp c2
old:  On a big table it misses rows.
new: 
source: https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/connections/connection-common-data-service
why: "In (substring)" is delegable for text, so the search doesn't stop at the first batch of rows.

part: answer
old: A substring in, IsMatch and Len aren't delegable to Dataverse, so each one drops the search back to the first batch of rows on the device.
new: A substring in can delegate too, but it reads the whole table. IsMatch and Len aren't delegable to Dataverse, so each drops the search back to the first batch of rows on the device.
source: https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/connections/connection-common-data-service
why: The table lists "In (substring)" as delegable for Text.

## AB400-818
part: exp c1
old: <b>Correct: trimming OnStart cuts the work that runs before the first screen appears.</b>
new: <b>Correct: trimming OnStart cuts the work your app does at launch.</b>
source: https://learn.microsoft.com/en-us/power-platform/power-fx/reference/object-app
why: With nonblocking OnStart, the default, "A screen can render and become interactive before App.OnStart ... finishes running".

part: answer
old: Everything in OnStart runs before the first screen, so cutting or deferring that work is the most direct lever on load time.
new: Everything in OnStart runs at launch, so cutting or deferring that work is the most direct lever on load time.
source: https://learn.microsoft.com/en-us/power-platform/power-fx/reference/object-app
why: With nonblocking OnStart "OnStart runs at the same time as other app rules".

part: walkthrough
old: **OnStart runs first.** Power Apps runs its formulas right when the app starts, before everything else.
new: **OnStart runs at launch.** Power Apps runs its formulas as the app starts.
source: https://learn.microsoft.com/en-us/power-platform/power-fx/reference/object-app
why: "OnStart runs at the same time as other app rules", so it doesn't run before everything else.

## AB400-841
part: exp c1
old: <b>Correct: the bot matches the message against each topic's trigger phrases and starts the best fit.</b>
new: <b>Correct: in classic orchestration, the bot matches the message to topic trigger phrases.</b>
source: https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions
why: Classic "selects topics based on matching a user query with trigger phrases", while "new agents use generative orchestration" by default, which goes by topic descriptions.

part: answer
old: Each topic carries 5 to 10 example phrases, and natural language understanding compares
new: In classic orchestration, each topic carries example phrases, and natural language understanding compares
source: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-create-edit-topics
why: "In agents configured to use classic orchestration, each topic has a set of trigger phrases".

part: exam
old: **Trigger phrases choose the topic. Fallback catches what they miss.**
new: **In classic mode, trigger phrases choose the topic. Fallback catches what they miss.**
source: https://learn.microsoft.com/en-us/microsoft-copilot-studio/advanced-generative-actions
why: Generative mode "selects topics based on the description of their purpose".

## AB400-817
part: exp c2
old: <q>The In operator is fine for in-memory collections or if the external data source table is very small.</q>
new: <code>in</code> is <q>fine for in-memory collections</q> or very small tables.
source: https://learn.microsoft.com/en-us/power-apps/maker/canvas-apps/optimized-query-data-patterns
why: "The In operator is fine for in-memory collections or if the external data source table is very small". Quote shortened to the limit.

part: exp c3
old: <q>tests whether a text string matches a pattern that can comprise ordinary characters, predefined patterns, or a regular expression.</q>
new: <q>tests whether a text string matches a pattern</q>, including a regular expression.
source: https://learn.microsoft.com/en-us/power-platform/power-fx/reference/function-ismatch
why: Same sentence, quote shortened to the 14-word limit.

## AB400-841
part: exp c1
old: <q>phrases, keywords, and questions that a customer is likely to use for queries related to a specific issue</q>
new: <q>phrases, keywords, and questions that a customer is likely to use</q> about an issue
source: https://learn.microsoft.com/en-us/microsoft-copilot-studio/authoring-create-edit-topics
why: Same sentence, quote shortened to the 14-word limit.
