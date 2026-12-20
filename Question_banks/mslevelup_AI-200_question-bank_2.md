# MS Level Up AI-200 Practice Set 2 (AI200-2): Question Bank

## Header

- Exam: AI-200
- Batch: 2 (60 questions, numbered xx/60)
- Option numbering: positional, by on-screen order from top to bottom, starting at 1. The platform shows no option labels.
- Matching questions: the portal presents four combination options (for example 1-B, 2-A, 3-D, 4-C). Items (Column A) and choices (Column B) keep the numbers and letters shown in the question text.
- Source of answers: my own reasoning for all questions, except Q7 and Q30, which were checked against the portal key on the results screen.
- Portal key notes:
  - Q7: the portal key matches my own answer (options 1, 4 and 5).
  - Q30: the portal key differs from my own original answer (options 1, 4 and 5). The portal key (options 1, 4 and 6) is recorded below.
  - The portal review screen shuffles option order, so the portal key for Q7 and Q30 was mapped to on-screen positions by option text.
- Repeat pairs: none identified. No question repeats another with reordered options.
- Related concept clusters (not repeats):
  - Startup command and CMD/ENTRYPOINT: Q2, Q3
  - Digest immutability and tag mutability: Q7, Q15, Q27, Q31, Q49, Q58
  - Tag locking and purge: Q10, Q27, Q30, Q58
  - Slot settings and swaps: Q5, Q25
  - App Configuration labels and Key Vault references: Q6, Q57, Q60
  - Service Bus settlement and routing: Q8, Q9, Q34, Q35, Q36
  - Cosmos DB consistency: Q11, Q53
  - Cosmos DB vector indexes and policy: Q4, Q12, Q22, Q28, Q29, Q54
  - Cosmos DB partitioning and indexing cost: Q14, Q21, Q43, Q52, Q55, Q59
  - Key Vault errors, versions and caching: Q17, Q37, Q38, Q42, Q56
  - Redis: Q24, Q33, Q44, Q45, Q46, Q50
  - App Service logging: Q18, Q51
- Flagged for the question bank (verify against the portal key):
  - Q4: option 4 wording "dialect(2)" is taken from the screen.
  - Q16: the relative order of (i) and (iv) is exam logic, not a hard technical dependency.
  - Q24: Azure Managed Redis tier characteristics (Memory Optimized, Balanced 4:1, Compute Optimized 2:1, Flash Optimized).
  - Q30: answer taken from the portal key, which differs from my original answer.
  - Q48: option 2 is worded as a hypothetical while the scenario says cron was already enabled.
  - Q50: option 3 is technically workable because index creation backfills existing keys. Option 1 follows the dependency order.
  - Q55: option 1 is worded loosely. The intent is the documented pattern of excluding /* and including only queried paths.
  - Q57: option 3 depends on SDK version (SettingSelector key_filter and label_filter requirements).
  - Q58: the acr purge wording is consistent with the Q30 portal key.

## Shared case-study text

None. Every question carries its own scenario text. No scenario text was verified as identical across questions.

## Questions

### Question 1/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Wrenhollow Health's team builds a dashboard using average call duration alone to represent dependency latency, reasoning that this average is sufficient to catch the small number of unusually slow calls hidden among a much larger number of fast ones, without needing any percentile-based calculation.

Question: An average-duration calculation alone is sufficient to reveal latency outliers hidden among a larger number of fast calls, without needing a percentile-based calculation.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 2/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each configuration concept in Column A with its correct behavior in Column B.

Column A:
1. Startup command
2. WEBSITES_PORT
3. Connection string setting (type-prefixed, e.g., SQLAZURECONNSTR_)
4. Key Vault reference

Column B:
A. Required only when the container listens on a port other than 80 or 8080
B. Overrides the Dockerfile's CMD instruction while leaving ENTRYPOINT unchanged
C. Resolved automatically by the platform into a plain environment variable, requiring a managed identity with vault access
D. A .NET-oriented environment variable format; non-.NET apps should use plain app settings instead
```

Options (on-screen order):

1. 1-B, 2-A, 3-D, 4-C
2. 1-A, 2-B, 3-D, 4-C
3. 1-A, 2-B, 3-C, 4-D
4. 1-B, 2-A, 3-C, 4-D

Correct answer: Option 1 (1-B, 2-A, 3-D, 4-C)

Mapping:

- Item 1 (Startup command) to Choice B
- Item 2 (WEBSITES_PORT) to Choice A
- Item 3 (Connection string setting) to Choice D
- Item 4 (Key Vault reference) to Choice C

### Question 3/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
On Zava Beacon Media's App Service-hosted container, configuring a custom startup command replaces the Dockerfile's ENTRYPOINT instruction, giving the operations team full control over the container's process startup independent of how the image was built.

Question: Configuring a custom startup command on an App Service-hosted container replaces the Dockerfile's ENTRYPOINT instruction, giving full control over the container's process startup independent of how the image was built.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 4/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Cobalt Ridge Retail's product-search container uses Euclidean as its vector distance function. Product X returns a VectorDistance() score of 0.12 against the query vector, and Product Y returns 0.45. A teammate says Product Y is the better match because its score is higher. Separately, when the same query is pointed at an index whose DIM was configured for an older embedding model, every query against it fails outright rather than returning results.

Which of the following correctly explains both observations?
```

Options (on-screen order):

1. The teammate has it backwards — lower distance scores mean higher similarity, so Product X is the better match, not Product Y — and the query fails against the older index because its configured dimensions no longer match the vector produced by the current embedding model
2. The teammate is right that Product Y is the better match, and the query failure against the older index is caused by a mismatched distance metric (cosine vs. dot product), not a dimension issue
3. The teammate is right that Product Y is the better match, since a distance score closer to a higher decimal value always indicates a stronger vector alignment regardless of the distance metric in use
4. The teammate has it backwards — Product X is the better match — but the query failure has nothing to do with dimensions, since dialect(2) alone determines whether a vector query executes successfully

Correct answer: Option 1

Flag for the question bank: option 4 wording "dialect(2)" is taken from the screen.

### Question 5/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Sterling Insurance has two deployment slots: staging and production. In staging, an engineer configures a Key Vault-referenced app setting for the payments API key and deliberately leaves the "Slot Setting" checkbox unmarked (it is NOT flagged as a slot setting). After swapping staging into production, this payments API key setting moves into production along with the rest of the application's configuration, and staging is left without that setting until someone reconfigures it there.

Question: A Key Vault-referenced app setting that is deliberately left unmarked as a Slot Setting moves into production along with the application code during a slot swap, rather than staying behind in staging.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 1 (True)

### Question 6/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Solden Robotics' team stores a database connection string directly as a plain App Configuration key-value (not a Key Vault reference), reasoning that since App Configuration is the single centralized entry point for all settings, any string-shaped value belongs there rather than in Key Vault. Separately, a teammate loads settings using only a "Production" label selector and is confused when a key with no "Production"-labeled variant returns no value at all, even though a default (no-label) version of that key exists in the store.

Which of the following correctly identifies both mistakes?
```

Options (on-screen order):

1. The connection string is fine as a plain App Configuration setting, since only certificates and encryption keys need Key Vault — and the missing-key issue happened because the key was deleted, not because of labeling
2. The connection string is fine as a plain App Configuration setting, since App Configuration is the single centralized entry point for all settings regardless of sensitivity — and the missing-key issue is unrelated, since any label selector always falls back to the default value automatically
3. The connection string should move to Key Vault, and the missing-key issue is fixed by renaming the key so it no longer needs a label at all, since labels themselves are the source of the problem
4. The connection string should be a Key Vault reference resolved through App Configuration, since granting access to a resource is exactly the sensitivity criterion for choosing Key Vault — and the missing-key issue is because the load only selected the "Production" label instead of also loading defaults first and letting labeled values override them

Correct answer: Option 4

### Question 7/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):
- Answer source: portal key (matches my own answer)

Question text:

```text
Zava Pinnacle Retail's repository inference-api has two tags: v1 (pointing to manifest digest sha256:aaa...) and v2 (pointing to sha256:bbb...). An engineer pushes a new build and reassigns tag v1 to point at a new digest, sha256:ccc.... A separate deployment pipeline still holds a cached reference to the original sha256:aaa... digest, and the new build happens to share several base-OS layers with the image it replaced.

Which of the following correctly describes what happens as a result? (Select all that apply)
```

Options (on-screen order):

1. Because layers are content-addressable, only the layers that actually changed between sha256:aaa... and sha256:ccc... need to be uploaded — the shared base-OS layers are deduplicated rather than re-uploaded
2. Once v1 is reassigned, sha256:aaa... becomes immediately and permanently inaccessible, since a registry can only retain one manifest per tag name at a time
3. If inference-api had instead been placed under a namespace such as production/inference-api, that namespace would have prevented v1 from being reassigned in the first place
4. inference-api:v1 now resolves to sha256:ccc... — any client pulling that tag going forward receives the new image, not the one that was there before
5. The pipeline holding the cached sha256:aaa... reference will still retrieve the exact original image bytes if it pulls by that digest, since reassigning a tag doesn't delete the manifest or layers the old tag used to point to
6. Since v1 and v2 are separate tags, Azure Container Registry always stores them as two entirely independent images with zero shared storage, even where their underlying layers are identical

Correct answer: Options 1, 4 and 5

### Question 8/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each requirement at Zava Wavecrest Capital in Column A with the Service Bus concept in Column B that correctly satisfies it.

Column A:
1. A single pipeline stage where exactly one of several horizontally-scaled worker instances should process each incoming message, never more than one.
2. A notification that must be delivered as an independent copy to several unrelated downstream services at once, with new services addable later without touching the publisher.
3. A queue of chat-style messages where messages from the same conversation must be processed strictly in the order they were sent, even while messages from other conversations are processed in parallel.
4. A publisher and its eventual consumer that may not ever be online at the same time, with messages simply waiting until a consumer becomes available.

Column B:
A. Competing consumers on a queue
B. Topic with multiple subscriptions (fan-out)
C. Sessions (FIFO ordering per session group)
D. Temporal decoupling
```

Options (on-screen order):

1. 1-A, 2-C, 3-B, 4-D
2. 1-B, 2-A, 3-C, 4-D
3. 1-A, 2-B, 3-C, 4-D
4. 1-C, 2-B, 3-A, 4-D

Correct answer: Option 3 (1-A, 2-B, 3-C, 4-D)

Mapping:

- Item 1 to Choice A (Competing consumers on a queue)
- Item 2 to Choice B (Topic with multiple subscriptions (fan-out))
- Item 3 to Choice C (Sessions (FIFO ordering per session group))
- Item 4 to Choice D (Temporal decoupling)

### Question 9/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each symptom or situation observed at Zava Larkspur Hospitality in Column A with the settlement action in Column B that correctly addresses it.

Column A:
1. A message's payload is well-formed, but a downstream dependency the consumer calls returns a timeout that's expected to resolve itself shortly.
2. A message references a model version that Zava Larkspur Hospitality permanently retired weeks ago and will never be reinstated.
3. The consumer wants to hold onto a message without processing it yet, planning to retrieve it deliberately later by its sequence number.
4. The consumer finishes processing a message successfully and wants it removed from the queue for good.

Column B:
A. Complete — remove the message from the queue after successful processing
B. Abandon — release the lock so the message becomes available for redelivery
C. Dead-letter — move the message to the dead-letter queue with a reason, since it represents a permanent failure
D. Defer — keep the message in the queue for deliberate retrieval later by sequence number
```

Options (on-screen order):

1. 1-B, 2-D, 3-C, 4-A
2. 1-C, 2-B, 3-D, 4-A
3. 1-B, 2-C, 3-D, 4-A
4. 1-D, 2-C, 3-B, 4-A

Correct answer: Option 3 (1-B, 2-C, 3-D, 4-A)

Mapping:

- Item 1 to Choice B (Abandon)
- Item 2 to Choice C (Dead-letter)
- Item 3 to Choice D (Defer)
- Item 4 to Choice A (Complete)

### Question 10/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Ironclad Security's platform team runs az acr repository update --write-enabled false against a production image tag. This setting prevents Azure App Service from pulling that image during a deployment.

Question: Setting --write-enabled false on a production image tag prevents Azure App Service from pulling that image during a deployment.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 11/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Brightview Hospitality is building a booking-notifications feature where a guest must always see their own reservation change reflected the moment they submit it, within their own session, but strict global ordering of updates across every guest isn't required. The container was initially configured with Strong consistency for this feature, and the team has since noticed RU charges and replica overhead both running at double what comparable containers pay.

Which consistency level fully satisfies the read-your-writes requirement while eliminating the unnecessary overhead?
```

Options (on-screen order):

1. Session — guarantees read-your-writes within a client's own session at a single replica and 1x RU cost, matching exactly what this feature needs
2. Bounded staleness — reduces cost below Strong while still guaranteeing read-your-writes for this scenario
3. Eventual — offers the lowest possible RU cost and is the right fit here, since read-your-writes is guaranteed at every consistency level
4. Consistent prefix — guarantees that this guest will always see their own submitted change reflected immediately, which is the specific requirement described

Correct answer: Option 1

### Question 12/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Fenwick Aerospace's engineer stores 720 part-specification embeddings (1,536 dimensions each) in a container whose vector index is configured as quantizedFlat with cosine distance. The team expected quantizedFlat's compressed, approximate search behavior, but query traces show every similarity search running a full brute-force scan across all items instead.

What is the most likely explanation for what's being observed?
```

Options (on-screen order):

1. cosine is not a supported distance function for quantizedFlat, so the index silently falls back to a brute-force scan whenever it's configured
2. quantizedFlat needs at least 1,000 vectors to activate its compressed index; below that threshold it falls back to a brute-force scan — with only 720 vectors, that's exactly the fallback being observed
3. diskANN should have been configured instead, since only diskANN is capable of activating below the 1,000-vector threshold that applies to compressed indexes
4. the vector policy's dimensions value must have been changed after the container was created, which invalidated the index and forced the fallback

Correct answer: Option 2

### Question 13/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
During a transient outage, Zava Halcyon Networks' Azure Function change feed processor receives and reprocesses the same change feed event a second time, after it had already completed regenerating the embedding and upserting the document for that event once before. Because the processing logic is idempotent, this redelivery does not leave the document in a different or inconsistent end state compared to processing the event exactly once.

Question: When change feed processing logic is idempotent, reprocessing the same redelivered event a second time produces the same end state as processing it exactly once, rather than a duplicated or inconsistent result.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 1 (True)

### Question 14/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Coral Reef Media is building a multi-tenant content-recommendation microservice on Azure Cosmos DB for NoSQL. The container's partition key is set to tenantId, since the service serves thousands of distinct media companies. The application currently instantiates a brand-new CosmosClient inside every incoming HTTP request handler, calls get_database_client() and get_container_client() fresh on that new client each time, and never calls any create_*_if_not_exists methods, since the database and container were already created by a one-time setup script.

Which of the following are accurate statements about this design? (Select all that apply)
```

Options (on-screen order):

1. tenantId is a reasonable partition key choice here, since it's high-cardinality and spreads recommendation data evenly across tenants rather than clustering it under one hot value
2. get_database_client() and get_container_client() are lightweight handles, so calling them per request — from a single, reused CosmosClient — is fine and doesn't by itself justify re-instantiating the whole client
3. Because the database and container already exist, the create_*_if_not_exists calls are unnecessary in this case, though they would have been harmless to include anyway since they're idempotent
4. Creating a new CosmosClient inside every request handler is the recommended approach, since a fresh client per request guarantees the freshest connection pool and the lowest possible latency
5. Since the container already exists, the SDK automatically applies its defined partition key to every future operation, so the application no longer needs to supply the partition key value on each individual read or query
6. Recreating the CosmosClient on every request is required specifically because tenantId is used as the partition key, since a different partition key choice would let the SDK reuse a single client across requests

Correct answer: Options 1, 2 and 3

### Question 15/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each observed situation in Column A with the underlying registry concept it demonstrates in Column B.

Column A:
1. Zava Crestline Energy's engineer pulls the same image reference twice, a month apart, and gets byte-identical results both times, even though the repository's "latest"-style tag has been reassigned three separate times in between.
2. Two images that share several identical base-OS layers are pushed to the registry, and total storage consumption grows by far less than the sum of both images' individual sizes.
3. A new teammate asks, "which single hostname do I authenticate against to push or pull anything at all for our organization?"
4. After a rollback, two differently-named references — v1 and hotfix-42 — both end up pointing at the exact same underlying image at once.

Column B:
A. Manifest digest immutability
B. Layer content-addressability and deduplication
C. The registry as the root hosting/authentication endpoint
D. Tag mutability — multiple tags can reference the same artifact
```

Options (on-screen order):

1. 1-D, 2-B, 3-C, 4-A
2. 1-D, 2-C, 3-B, 4-A
3. 1-A, 2-C, 3-B, 4-D
4. 1-A, 2-B, 3-C, 4-D

Correct answer: Option 4 (1-A, 2-B, 3-C, 4-D)

Mapping:

- Item 1 to Choice A (Manifest digest immutability)
- Item 2 to Choice B (Layer content-addressability and deduplication)
- Item 3 to Choice C (The registry as the root hosting/authentication endpoint)
- Item 4 to Choice D (Tag mutability — multiple tags can reference the same artifact)

### Question 16/60

- Type: ordering
- Instruction: Select the correct response:

Question text:

```text
Zava Orion Technologies is standing up a brand-new production container workload on Azure App Service — the image is already built and pushed to Azure Container Registry. Four tasks remain: (i) set WEBSITES_PORT because the container listens on a non-standard port, (ii) grant the App Service's managed identity the AcrPull role and deploy the container, (iii) configure Azure Monitor integration for ongoing KQL-based alerting, and (iv) add the database connection string as a Key Vault-referenced app setting.

Which order correctly reflects the dependency-respecting sequence in which these tasks should be carried out?
```

Options (on-screen order):

1. i → ii → iv → iii
2. ii → i → iv → iii
3. ii → i → iii → iv
4. ii → iv → i → iii

Correct answer: Option 2 (ii → i → iv → iii)

Flag for the question bank: the relative order of (i) and (iv) is exam logic, not a hard technical dependency.

### Question 17/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Millbrook Freight's service calls get_secret() directly on every request for a high-traffic endpoint, with no caching layer in front of it, and starts receiving throttling errors during peak load. Key Vault enforces a limit of 4,000 GET operations per vault per 10-second window.

Which of the following correctly fixes the root cause of the throttling?
```

Options (on-screen order):

1. Add a time-based cache with a TTL in front of get_secret(), so most requests are served from the local cache instead of hitting Key Vault on every single request
2. Move the credential from a Secret object to a Key object, since server-side cryptography operations aren't subject to the GET throttle
3. Switch every get_secret() call to list_properties_of_secrets() instead, since that call returns metadata without counting against the GET throttle
4. Split the single vault into two vaults, one per environment, so the same total request volume no longer counts against one shared 4,000-per-10-second limit

Correct answer: Option 1

### Question 18/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each troubleshooting situation in Column A with the tool in Column B that correctly addresses it.

Column A:
1. Zava Nimbus Cloud's on-call engineer wants to watch a live production incident unfold right now, across all six scaled-out instances, from the CLI.
2. The team needs to verify that a specific environment variable was actually injected into a currently-failing instance's file system, and pull a diagnostic dump for a support ticket.
3. The team wants error-rate alerts to fire automatically at 2 a.m. with nobody watching a dashboard, based on KQL queries run against weeks of historical log data.
4. A developer just wants confirmation that the application's own print statements and unhandled exceptions are being captured at all, before configuring anything further.

Column B:
A. Kudu (SCM site)
B. Azure Monitor integration → Log Analytics
C. Container logs (stdout/stderr capture)
D. Log stream
```

Options (on-screen order):

1. 1-C, 2-A, 3-B, 4-D
2. 1-D, 2-B, 3-A, 4-C
3. 1-D, 2-A, 3-B, 4-C
4. 1-C, 2-B, 3-A, 4-D

Correct answer: Option 3 (1-D, 2-A, 3-B, 4-C)

Mapping:

- Item 1 to Choice D (Log stream)
- Item 2 to Choice A (Kudu (SCM site))
- Item 3 to Choice B (Azure Monitor integration → Log Analytics)
- Item 4 to Choice C (Container logs (stdout/stderr capture))

### Question 19/60

- Type: ordering
- Instruction: Select the correct response:

Question text:

```text
Zava Meridian Logistics' engineer runs az acr task create with a GitHub repository set as the --context. Per the ACR Tasks build architecture, which sequence correctly reflects the order in which these four stages occur, from the moment a build is initiated to the image being available in the registry?

Stage 1: An automatic trigger fires (source code commit, base image update, or scheduled cron)

Stage 2: The source context (local directory, Git repo, or tarball) is retrieved

Stage 3: The ACR Build cloud-based build engine compiles the image

Stage 4: The container image is pushed to the registry
```

Options (on-screen order):

1. Stage 2 → Stage 1 → Stage 3 → Stage 4
2. Stage 2 → Stage 3 → Stage 1 → Stage 4
3. Stage 1 → Stage 2 → Stage 3 → Stage 4
4. Stage 1 → Stage 3 → Stage 2 → Stage 4

Correct answer: Option 3 (Stage 1 → Stage 2 → Stage 3 → Stage 4)

### Question 20/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Quantum Labs wants production deployments to redeploy automatically the instant a new image is pushed to the registry, and they want to avoid storing any long-lived, manually-rotated secret on the App Service resource itself in order to authenticate against the registry.

Which of the following statements correctly evaluate their options? (Select all that apply)
```

Options (on-screen order):

1. Choosing VS Code with the Docker and App Service extensions for the initial deployment would prevent the team from also configuring an ACR webhook afterward, since the two are mutually exclusive deployment paths
2. Using the registry's admin username and password stored as App Settings satisfies the "no long-lived rotating secret" requirement just as well as managed identity, since App Settings are encrypted at rest
3. Granting the App Service's managed identity the AcrPull role satisfies the "no long-lived rotating secret" requirement, since the identity's credentials are managed by the platform rather than stored as a static secret on the resource
4. Configuring an ACR webhook satisfies the "redeploy automatically on push" requirement, but says nothing on its own about how App Service authenticates to pull the image — that still has to be configured separately
5. The Azure portal's guided deployment experience is, by itself, what causes future pushes to redeploy automatically
6. Since Docker Hub and GitHub Container Registry are also valid image sources, either could be substituted for ACR here while still using the same AcrPull-role-based managed identity grant and the same ACR webhook combination

Correct answer: Options 3 and 4

### Question 21/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Ashgrove Pharmaceuticals runs SELECT * FROM c WHERE c.documentType = 'pdf' ORDER BY c.uploadDate DESC against a container that already has one composite index defined as [{path: "/uploadDate", order: "descending"}, {path: "/documentType", order: "ascending"}]. The query still consumes far more RUs than expected, and query metrics show low index utilization.

Which of the following correctly explain the issue or describe a valid fix? (Select all that apply)
```

Options (on-screen order):

1. Reversing the sort direction in the composite index definition, from descending to ascending, is what would fix this, since only ascending composite indexes support an ORDER BY DESC query
2. Because the WHERE clause has only one equality filter and the ORDER BY has only one property, no composite index is required at all — a range index alone is always sufficient for any filter-plus-sort combination
3. Defining a second composite index with documentType listed first would also resolve this, since Cosmos DB will use whichever defined composite index matches the query's property sequence
4. Since every additional composite index adds write overhead, and this container already has one defined, adding a second one isn't advisable and the existing index should be left as-is
5. The composite index's property sequence doesn't match this query — the filtered property (documentType) needs to come before the sorted property (uploadDate) to match this WHERE-plus-ORDER-BY combination, not after it
6. A single, correctly-ordered composite index can fully satisfy this query, since it combines one equality filter with a single-property sort

Correct answer: Options 3, 5 and 6

### Question 22/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each observed situation at Zava Solstice Retail Group in Column A with the underlying concept or outcome it demonstrates in Column B.

Column A:
1. A query's ORDER BY VectorDistance(...) clause runs with no TOP N clause at all, and the team observes it scanning every single item in the container instead of returning a bounded top set.
2. At a container configured with cosine as its distance function, two nearly-duplicate maintenance manuals return a VectorDistance() score of 0.95 against a query embedding.
3. A query embeds its search text with one embedding model, but the stored document embeddings were generated using a different, incompatible model.
4. A query passes its embedding as the parameter @queryVector rather than inlining the raw array of numbers directly into the query text.

Column B:
A. Enables the query plan to be cached and reused across repeated searches with different vectors
B. Indicates a highly similar match, since cosine scores approaching +1 represent near-identical vectors
C. Produces distances that aren't meaningfully comparable, since similarity search assumes one consistent embedding model across queries and documents
D. Confirms that TOP N is required — omitting it causes the query to scan the entire dataset rather than returning a bounded top set
```

Options (on-screen order):

1. 1-A, 2-B, 3-C, 4-D
2. 1-A, 2-C, 3-B, 4-D
3. 1-D, 2-B, 3-C, 4-A
4. 1-D, 2-C, 3-B, 4-A

Correct answer: Option 3 (1-D, 2-B, 3-C, 4-A)

Mapping:

- Item 1 to Choice D (Confirms that TOP N is required)
- Item 2 to Choice B (Indicates a highly similar match)
- Item 3 to Choice C (Produces distances that aren't meaningfully comparable)
- Item 4 to Choice A (Enables the query plan to be cached and reused)

### Question 23/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each need at Zava Cinderpeak Robotics in Column A with the Event Grid concept in Column B that correctly satisfies it.

Column A:
1. Routing only events whose type is exactly com.zava.ai.InferenceCompleted to a given subscription, and nothing else.
2. Routing only events whose subject path begins with /pipelines/moderation/ to a given subscription.
3. Routing only events where a specific field inside the event's data payload, such as a confidence score, exceeds a numeric threshold.
4. Adopting a schema that's a CNCF standard and is the recommended choice for a brand-new Event Grid integration being built today.

Column B:
A. Type filtering — exact match on event type
B. Subject filtering — prefix/suffix path matching
C. Advanced filtering — operators evaluated against fields inside the data payload
D. CloudEvents v1.0 schema
```

Options (on-screen order):

1. 1-C, 2-B, 3-A, 4-D
2. 1-B, 2-A, 3-C, 4-D
3. 1-A, 2-B, 3-C, 4-D
4. 1-A, 2-C, 3-B, 4-D

Correct answer: Option 3 (1-A, 2-B, 3-C, 4-D)

Mapping:

- Item 1 to Choice A (Type filtering)
- Item 2 to Choice B (Subject filtering)
- Item 3 to Choice C (Advanced filtering)
- Item 4 to Choice D (CloudEvents v1.0 schema)

### Question 24/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Silversedge Health is evaluating Redis for three separate workloads: (1) a nightly batch-analytics job in a pre-production environment where memory footprint matters far more than throughput; (2) a customer-facing checkout session store needing maximum sustained throughput with modest memory needs; (3) a recommendation-serving cache holding a very large dataset that doesn't need to sit entirely in RAM.

Which of the following correctly match a workload to a tier or caching-strategy recommendation? (Select all that apply)
```

Options (on-screen order):

1. Workload (2)'s checkout session data should be implemented as a content cache, since content caching is the general-purpose pattern for any per-user state keyed by a session
2. Workload (1)'s batch-analytics job should use the cache-aside pattern, since cache-aside is the only strategy that applies to any workload regardless of its read/write shape
3. Workload (2) fits Compute Optimized, since its 2:1 memory-to-vCPU ratio is built for maximum throughput, matching the checkout session store's need for sustained request handling
4. Workload (1) fits Memory Optimized, since its high memory-to-vCPU ratio and lower-throughput profile suit a pre-production, memory-heavy job rather than a production-grade throughput need
5. Since Balanced tier offers a 4:1 memory-to-vCPU ratio, it should always be preferred over Memory Optimized or Compute Optimized regardless of workload shape, since a middle-ground ratio fits every use case best
6. Workload (3) fits Flash Optimized, since it moves cold data from RAM to NVMe, letting a very large dataset be served without needing to fit entirely in memory

Correct answer: Options 3, 4 and 6

Flag for the question bank: Azure Managed Redis tier characteristics. Verify against the portal key.

### Question 25/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Vertex Solutions' engineer has migrated a Python (non-.NET) container app to App Service on the Free tier. The container listens on port 6000. A database secret is wired in as a Key Vault reference, and that setting is marked as a Slot Setting. Three problems are being reported: (1) external requests never reach the app at all; (2) during traffic spikes, the app goes cold and responds slowly after any idle gap, even though the team assumed enabling Always-on had already solved this; and (3) after swapping staging into production, production throws a secret-not-found error, even though staging worked fine right before the swap.

Which of the following actions correctly fix the root cause of these symptoms? (Select all that apply)
```

Options (on-screen order):

1. Un-mark the Key Vault-referenced setting as a Slot Setting, so it travels with the application code during the swap instead of staying pinned to the slot it was originally configured in
2. Increase the health check interval beyond once a minute, since overly frequent checks are what's marking instances unhealthy during load spikes
3. Replace the Key Vault reference with a plain, non-referenced App Setting value, since App Settings are already encrypted at rest and this removes the swap problem entirely
4. Switch the secret from a Key Vault reference to a SQLAZURECONNSTR_-prefixed connection string setting, since that's the correct format to use for a non-.NET app
5. Move the plan to at least the Basic tier before relying on Always-on, since Always-on's idle-unload prevention isn't available below Basic tier — simply toggling it on the Free tier wouldn't have taken effect
6. Set WEBSITES_PORT=6000, since the container listens on a non-default port and App Service won't route traffic to it otherwise

Correct answer: Options 1, 5 and 6

### Question 26/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Quillon Analytics' pipeline relies on message_id to trace a single inference request end-to-end across every stage of the pipeline, and relies on correlation_id specifically to detect whether the same message has already been delivered and processed once before, within the duplicate-detection window.

Question: message_id is used to trace a single request end-to-end across every stage of a pipeline, while correlation_id is used to detect whether the same message has already been delivered and processed once before.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 27/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava NorthBridge Systems' release team currently tags every production build as inference-api:v1 and simply overwrites that same tag on every deployment. During a production incident, they need to redeploy the exact build that was running two releases ago, but they have no reliable way to identify or retrieve it.

What should Zava NorthBridge Systems change about their tagging strategy to prevent this problem going forward?
```

Options (on-screen order):

1. Continue using the stable tag inference-api:v1 for deployments, and run az acr repository update --write-enabled false against it immediately after each new deployment
2. Continue using inference-api:v1, but instruct engineers to record the digest in application logs at deploy time, since Azure Container Registry retains full tag-history metadata even after a tag is reassigned
3. Configure a scheduled az acr task with --untagged --ago 7d, which automatically preserves the seven most recent production versions for rollback
4. Adopt unique, per-build tags (incorporating a build ID or Git SHA, for example), so that every build remains individually addressable and traceable

Correct answer: Option 4

### Question 28/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Kestrel Robotics wants to build a hybrid search query over its diagnostics knowledge base, combining vector similarity on an embedding field with full-text keyword matching on a content field, merged through Reciprocal Rank Fusion. They also want the vector signal to carry more influence than the keyword signal, and want to scope results to a specific category through metadata filtering.

Which of the following correctly describe requirements or valid configuration for this query? (Select all that apply)
```

Options (on-screen order):

1. RRF automatically ignores any category filter placed in the WHERE clause, since rank fusion can only operate over the full, unfiltered result set
2. Since the embedding field already has a vector index, adding a full-text index on the content field would conflict with it and isn't supported on the same container
3. This kind of combined semantic-plus-keyword approach is particularly well suited to searches that mix precise tokens, such as error codes or product names, with natural-language phrasing
4. Supplying weights such as [2, 1] to the RRF ranking function, with the vector-distance term listed first, gives the vector similarity signal proportionally more influence over the final ranking than the keyword term
5. Because RRF merges two ranking signals into a single query, the query no longer needs a TOP N clause — omitting it is safe here even though it wouldn't be for a pure vector similarity query
6. The container needs a full-text policy and a full-text index configured on the content field, in addition to the vector index, as a prerequisite for using FullTextScore() within the RRF ranking expression

Correct answer: Options 3, 4 and 6

### Question 29/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each dataset scenario at Zava Copperfield Insurance in Column A with the correct vector index choice or outcome in Column B.

Column A:
1. A team has 300 clause embeddings at 512 dimensions each and wants exact, not approximate, similarity results — but 512 dimensions sits just above flat's 505-dimension ceiling.
2. A separate proof-of-concept container holds 300 policy-summary embeddings at 128 dimensions each and needs exact similarity results.
3. A production container is expected to scale past 200,000 customer-interaction embeddings and needs the fastest approximate search at that scale.
4. A container configured with quantizedFlat currently holds only 650 vectors, below the type's activation threshold.

Column B:
A. diskANN — recommended for large-scale production workloads
B. quantizedFlat — suited to roughly a 1,000-to-50,000-vector range, and the fallback whenever dimensionality exceeds flat's 505-dimension ceiling even at a low vector count
C. flat — appropriate for small, exact-search datasets under 1,000 vectors and within its dimension ceiling
D. Falls back to a brute-force scan until enough vectors are added to activate the compressed index
```

Options (on-screen order):

1. 1-C, 2-B, 3-A, 4-D
2. 1-B, 2-C, 3-A, 4-D
3. 1-C, 2-B, 3-D, 4-A
4. 1-B, 2-C, 3-D, 4-A

Correct answer: Option 2 (1-B, 2-C, 3-A, 4-D)

Mapping:

- Item 1 to Choice B (quantizedFlat)
- Item 2 to Choice C (flat)
- Item 3 to Choice A (diskANN)
- Item 4 to Choice D (Falls back to a brute-force scan)

### Question 30/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):
- Answer source: portal key (differs from my own original answer of options 1, 4 and 5)

Question text:

```text
Zava Atlas Manufacturing's registry currently holds: inference-api:v1, locked with --write-enabled false, still actively used in production and last pushed 40 days ago; inference-api:build-481, a superseded but still-tagged unique build from 10 days ago that nobody has removed the tag from; and one untagged manifest, orphaned 10 days ago when a teammate force-pushed over its old tag. A weekly scheduled ACR Task runs acr purge --filter '.*:.*' --untagged --ago 7d --context /dev/null.

Which of the following correctly predicts what happens? (Select all that apply)
```

Options (on-screen order):

1. The scheduled purge will delete the orphaned untagged manifest, since it has no tag and is older than the 7-day age threshold
2. The purge task will fail to run at all, because --context /dev/null means it has no valid source to build from, and every ACR Task requires a build context to execute
3. After this purge run, inference-api:build-481 will automatically lose its tag within 7 more days via a separate cleanup process, making it eligible for the following week's purge
4. If someone attempted to manually delete inference-api:v1 today, before the scheduled purge even runs, that deletion attempt would fail, because --write-enabled false blocks delete operations independent of any purge schedule
5. The scheduled purge will also delete inference-api:build-481, since it's a superseded build no longer needed in production
6. The scheduled purge will leave inference-api:v1 completely untouched — both because it is locked, and independently because it still carries a tag, so the --untagged filter would exclude it even without the lock

Correct answer: Options 1, 4 and 6

Note: the portal review screen lists the options in a different order. The mapping above is by option text to the on-screen order shown during the attempt.

### Question 31/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Global Services' ML platform team is building a deployment manifest for their inference service and needs a guarantee that every environment — dev, staging, and production — pulls the exact same image bytes every time the manifest is applied, even if someone later pushes a new build using the same tag name.

Which image reference approach should they use in the manifest?
```

Options (on-screen order):

1. Reference the image by its namespace path (production/inference-api), since namespaces guarantee version immutability across pulls
2. Reference the image by its stable tag, inference-api:v1, since tags are guaranteed to be immutable once an image has been pushed to Azure Container Registry
3. Reference the image by its manifest digest (inference-api@sha256:0a2e...), since digests are immutable, content-addressable identifiers
4. Reference the image by repository name alone (inference-api), and let Azure Container Registry resolve it to the most recently pushed layer at pull time

Correct answer: Option 3

### Question 32/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Ironvale Energy's team configures multiple subscriptions on a single Event Grid topic, one per downstream handler, with each subscription applying its own type, subject, or advanced filters to decide which events it receives — while the topic itself performs no filtering of its own, simply receiving events and forwarding them to whichever subscriptions match.

Question: In Event Grid, filtering which events reach which handler happens at the subscription level, not at the topic level, which simply receives events and forwards them to matching subscriptions.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 1 (True)

### Question 33/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each situation at Zava Northfield Telecom in Column A with the Redis data type in Column B that correctly fits it.

Column A:
1. Storing a rate-limiting counter that increments atomically on every incoming inference request.
2. Storing a per-user activity feed as an ordered sequence of recent events.
3. Storing a single serialized JSON blob representing a cached API response under one key.
4. Storing a user's structured profile, with several named fields, under one key that can be updated field-by-field without rewriting the whole value.

Column B:
A. Strings — SET/GET for text or serialized data
B. Hashes — field-value pairs in a single key, efficient for structured data
C. Lists — ordered collections for queues or activity feeds
D. Numeric — atomic INCR/DECR for counters and rate limiting
```

Options (on-screen order):

1. 1-D, 2-B, 3-A, 4-C
2. 1-D, 2-C, 3-A, 4-B
3. 1-D, 2-A, 3-C, 4-B
4. 1-D, 2-C, 3-B, 4-A

Correct answer: Option 2 (1-D, 2-C, 3-A, 4-B)

Mapping:

- Item 1 to Choice D (Numeric)
- Item 2 to Choice C (Lists)
- Item 3 to Choice A (Strings)
- Item 4 to Choice B (Hashes)

### Question 34/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Ashcombe Legal Group's inference-processing consumer runs with the default peek-lock receive mode. Under three separate conditions: (a) a message's JSON payload fails to parse at all; (b) a downstream dependency times out transiently mid-processing; (c) a single inference call is expected to run for close to eight minutes.

Which of the following correctly describe the right settlement action or lock-management configuration for these conditions? (Select all that apply)
```

Options (on-screen order):

1. For condition (b), the message should be abandoned so it releases its lock and becomes available for redelivery, since a transient timeout is exactly the kind of recoverable failure abandon is meant for
2. For condition (c), the default one-minute lock duration is sufficient without any additional configuration, since peek-lock automatically extends the lock for as long as the consumer's process is actively running
3. Switching the consumer to receive-and-delete mode would be a safe alternative for all three conditions, since it offers the highest throughput of the two receive modes
4. For condition (a), the message should instead be deferred, since deferring keeps it in the queue for retrieval later once the payload format issue has been investigated
5. For condition (a), the message should be dead-lettered with a reason such as "MalformedPayload," since a parse failure on the payload itself is a permanent failure that redelivery won't fix
6. For condition (c), configuring AutoLockRenewer to actively extend the lock for the duration of the long-running call is the correct approach, since it's designed for exactly this kind of long-running processing

Correct answer: Options 1, 5 and 6

### Question 35/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Sablewood Manufacturing's document-processing pipeline occasionally needs to send inference payloads larger than the messaging tier's current message-size limit allows. The team decides to simply move to a higher tier rather than adopting the claim-check pattern, reasoning that a high-enough tier removes any practical need to route the payload through Blob Storage, regardless of how large a payload might eventually get.

Question: Moving to a higher messaging tier removes the practical need for the claim-check pattern, regardless of how large a payload might eventually get.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 36/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Marrow Bay Media's inference platform has one producer service that emits completed-inference notifications. Three separate downstream services — a billing system, an analytics pipeline, and a customer-notification service — each need their own independent copy of every notification. Separately, a different part of the platform uses a single queue in front of a pool of GPU workers to absorb unpredictable traffic spikes so the workers can process at a steady rate.

Which of the following correctly describe the right architecture or an accurate fact about it? (Select all that apply)
```

Options (on-screen order):

1. The GPU worker pool's queue-based design is an example of load leveling — the queue absorbs the variable-rate spikes from the producer, and the workers drain it at a steady rate they can sustain
2. Using a single queue for the three downstream services would also work equally well, since competing consumers on one queue ensures every consumer still receives every message
3. The completed-inference notifications should be published to a topic with three separate subscriptions — one per downstream service — since each subscription acts as its own independent virtual queue and receives a full copy of every message
4. Because the GPU worker pool needs strict, guaranteed in-order processing across all workers combined, the queue must be configured with sessions, since sessions are what enable competing consumers to work at all
5. Adding a fourth downstream service later would require modifying the producer to publish to a new destination directly, since topics don't support adding subscribers without touching the producer
6. If the analytics pipeline's subscription goes offline for maintenance, it will simply accumulate its own copy of undelivered messages independently of whether the billing system or customer-notification service are online

Correct answer: Options 1, 3 and 6

### Question 37/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each situation at Zava Cliffgate Energy in Column A with the correct concept in Column B.

Column A:
1. get_secret() raises ResourceNotFoundError because the requested secret name has a typo in the application's configuration.
2. get_secret() raises HttpResponseError because the calling identity's RBAC role assignment was recently and mistakenly removed.
3. get_secret() raises ServiceRequestError due to a brief network blip between the app and the vault endpoint.
4. An operator wants to store a value where the vault itself performs the cryptographic operation and the underlying key material is never returned to the caller.

Column B:
A. Key object — server-side cryptography, key material never leaves the vault
B. ServiceRequestError — a transient issue, safe to retry
C. ResourceNotFoundError — a configuration error, not worth retrying
D. HttpResponseError — an auth or server-side failure; check RBAC assignments rather than retrying blindly
```

Options (on-screen order):

1. 1-C, 2-B, 3-D, 4-A
2. 1-D, 2-C, 3-B, 4-A
3. 1-C, 2-D, 3-B, 4-A
4. 1-B, 2-D, 3-C, 4-A

Correct answer: Option 3 (1-C, 2-D, 3-B, 4-A)

Mapping:

- Item 1 to Choice C (ResourceNotFoundError)
- Item 2 to Choice D (HttpResponseError)
- Item 3 to Choice B (ServiceRequestError)
- Item 4 to Choice A (Key object)

### Question 38/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Ashford Underwriters' app calls get_secret("openai-api-key") and needs to handle three distinct error conditions correctly: a typo'd secret name, a temporary network blip, and a recently removed RBAC role assignment. Separately, the team is deciding how versioning behaves when the secret is rotated.

Which of the following correctly describe the right error-handling or versioning behavior? (Select all that apply)
```

Options (on-screen order):

1. A ResourceNotFoundError (e.g., from a typo'd secret name) should not be retried, since it reflects a configuration problem that a retry won't fix
2. A ServiceRequestError (a transient network issue) is safe to retry, since it reflects a temporary condition rather than a permanent one
3. Each call to set_secret() for an existing secret name overwrites the previous value in place, leaving only one version ever retrievable for that name
4. Retrieving a specific historical version of a secret (by passing that version's identifier) is possible even after a newer version has been created and become the default returned by an unversioned call
5. An HttpResponseError should be retried automatically in the same way as a ServiceRequestError, since both indicate the same class of transient, retry-safe failure
6. Calling get_secret("db-key") without specifying a version always returns the same value it did the first time it was ever called for that name, since the secret name alone determines what's returned

Correct answer: Options 1, 2 and 4

### Question 39/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Pacifica Freight scales their App Service container out to 4 instances. One instance begins failing its configured health check path due to a memory leak. Within about 3 to 4 minutes, App Service automatically deletes that instance and replaces it with a fresh one, since repeated health check failures are treated as grounds for termination.

Question: When an App Service instance fails its configured health check due to a memory leak, App Service automatically deletes that instance and replaces it with a fresh one within about 3 to 4 minutes.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 40/60

- Type: ordering
- Instruction: Select the correct response:

Question text:

```text
Zava Solace Health Systems is standing up a brand-new push-model change feed pipeline for embedding refresh, from scratch. Four things need to happen for the very first document update to be captured and processed successfully:

(i) A lease container is created and associated with the monitored container, so partition assignment and checkpoint progress can be tracked.

(ii) The Azure Function's Cosmos DB trigger is deployed, configured to read from the monitored container and use that lease container for checkpointing.

(iii) A document in the monitored container is updated, producing a new change feed entry.

(iv) The function reads that entry, regenerates the embedding, and upserts the result while the lease container records the new checkpoint.

Which order must these occur in for the first update to be captured and processed correctly?
```

Options (on-screen order):

1. (ii) → (i) → (iii) → (iv)
2. (ii) → (iii) → (i) → (iv)
3. (i) → (iii) → (ii) → (iv)
4. (i) → (ii) → (iii) → (iv)

Correct answer: Option 4 ((i) → (ii) → (iii) → (iv))

### Question 41/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Rosewood Analytics instruments an embedding-generation service with a custom span "GenerateEmbedding" that sets attributes for model name and token count, and runs the Python Distro with its default sampling strategy. The team is troubleshooting two things: (a) a dashboard built from sum(itemCount) against exception counts looks correct, but a similar dashboard built from count() shows a lower, seemingly undercounted total; and (b) they want to guarantee telemetry for a specific high-value customer is never dropped by sampling, while still capping overall trace volume for everything else.

Which of the following correctly explain or address these? (Select all that apply)
```

Options (on-screen order):

1. Switching from the default rate-limited sampling strategy to fixed-percentage sampling would, by itself, guarantee the high-value customer's telemetry is never dropped, since fixed-percentage sampling is applied per customer rather than across all traces
2. A custom span's attributes (such as model name and token count) are only visible in the Application Map's service topology view, not in the end-to-end transaction view's span detail panels
3. Since SpanKind maps CLIENT spans to the dependencies table and SERVER spans to the requests table, a call to an external database from within "GenerateEmbedding" would need to be manually inserted into the dependencies table rather than being captured by the SDK automatically
4. Nested spans automatically form a parent-child hierarchy without needing an explicit reference passed between them, because the context manager pattern handles span lifecycle and parent assignment
5. Metrics — unlike traces — are never subject to sampling, so if the undercount were coming from a metrics-based count instead of an exceptions/traces count, sampling wouldn't be a valid explanation for it
6. The count()-based dashboard undercounts because sampling reduces how many trace/log records are actually collected and stored, so a plain row count no longer reflects the true number of original events — sum(itemCount) corrects for this, since itemCount reflects how many original events each sampled record represents

Correct answer: Options 4, 5 and 6

### Question 42/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Fennimore Retail's engineer deletes a secret from a vault that has soft-delete enabled (the default) but does not have purge protection turned on, and reasons that since soft-delete is enabled by default, the deleted secret is permanently and immediately unrecoverable the moment the delete operation completes — the same as if purge protection had also been enabled.

Question: Soft-delete being enabled by default makes a deleted secret permanently and immediately unrecoverable, the same as if purge protection were also turned on.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 43/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Marlow Telecom built a support-ticket container partitioned by accountId. A lookup query — SELECT * FROM c WHERE c.category = 'billing' AND c.priority = 'high' — never references accountId anywhere in its filter, and runs at 40-90 RUs per execution. The team then defines a composite index on category and priority, expecting the added index to bring the cost down, but the RU charge barely changes.

What correctly explains why the RU cost stayed high, and what should the team actually do about it?
```

Options (on-screen order):

1. RU cost won't drop until the container's consistency level is lowered from Strong to Session, since consistency level, not indexing, is what's driving the cost
2. The composite index is malformed, since composite indexes require any equality filters to appear after the range filter rather than before it
3. Composite indexes only ever help ORDER BY sorting, never equality filters, so defining one here could not have helped regardless of partitioning
4. Because neither WHERE clause condition references accountId (the partition key), the query fans out to every partition regardless of any indexing added — the fix is to include accountId in the filter where possible, or otherwise accept the fan-out cost as expected for this access pattern

Correct answer: Option 4

### Question 44/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Talon Aerospace's inference-caching service runs a nightly job that scans the entire keyspace using KEYS * to find and delete stale entries, issuing each GET/SET pair as its own separate round trip. During a recent peak-traffic window, this nightly job caused the whole cache to become briefly unresponsive to every other client. Separately, and unrelated to that incident, a different feature's users reported latency traced to their Redis instance sitting in a different Azure region from the application servers calling it.

Which of the following correctly explains the fix for the responsiveness incident specifically?
```

Options (on-screen order):

1. Replace KEYS * with SCAN for the nightly cleanup job, since KEYS blocks the single-threaded server while it walks the entire keyspace, whereas SCAN iterates without blocking other clients
2. Scale the Redis tier up, since the unresponsiveness means the instance was undersized for a full keyspace scan
3. Move the Redis instance into the same Azure region as the application servers, since regional co-location is what prevents a scan job from blocking other clients during peak traffic
4. Replace the individual GET/SET round trips with pipelining, since batching operations is what prevents a scan job from blocking other clients

Correct answer: Option 1

### Question 45/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Wrenfield Logistics' engineer originally wrote cache entries using two separate calls — a SET to store the value, followed by a later, separate EXPIRE to add a TTL. Under load, some keys are found to persist indefinitely (a TTL query on them returns -1) even though the invalidation logic assumes every cached key always carries an expiration.

Which of the following correctly diagnoses the issue and fixes it going forward?
```

Options (on-screen order):

1. Since TTL -1 means "no expiration policy configured at the database level," the fix is to set a database-wide default TTL rather than changing how individual keys are written
2. EXPIRE only works on string keys, not on all key types, so any non-string cache entries in this system would never receive a TTL regardless of timing
3. Between the SET call and the later EXPIRE call, a process can read the key — or crash — while it exists with no TTL attached yet; switching to SETEX, which sets the value and TTL in a single atomic operation, closes this gap
4. The keys with TTL -1 don't actually exist in the cache at all, since a TTL of -1 means the key is absent, so the team should investigate why SET is silently failing

Correct answer: Option 3

### Question 46/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Ferrowatch Security's product-catalog team is storing embeddings alongside a deeply nested product-specs object (several levels of sub-fields) for each item, and reasons that JSON storage is the better choice here — since Hash storage doesn't support nested objects or arrays the way JSON does — even though Hash storage is generally more memory-efficient and faster for flatter data.

Question: Since Hash storage does not support nested objects or arrays the way JSON does, JSON storage is the correct choice for storing embeddings alongside deeply nested, hierarchical metadata, even though Hash storage is generally more memory-efficient and faster for flatter data.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 1 (True)

### Question 47/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each need or situation in Column A with the approach in Column B that correctly addresses it.

Column A:
1. Zava Vantage Consulting's production App Service needs to authenticate to the registry without anyone ever having to manually rotate a stored password.
2. A developer wants the fastest possible way to pull an image for a one-off internal demo, with no intention of ever promoting the setup to production.
3. The team wants new production deployments to happen automatically the instant a new image lands in the registry, with nobody manually clicking "deploy" again.
4. The team is deciding which registry to point their production workload at, having used several different ones across past projects.

Column B:
A. Admin credentials (suitable for dev/test scenarios only)
B. Azure Container Registry (recommended as the production image source)
C. ACR webhook (continuous deployment trigger)
D. Managed identity with the AcrPull role
```

Options (on-screen order):

1. 1-A, 2-D, 3-C, 4-B
2. 1-D, 2-A, 3-B, 4-C
3. 1-D, 2-A, 3-C, 4-B
4. 1-A, 2-D, 3-B, 4-C

Correct answer: Option 3 (1-D, 2-A, 3-C, 4-B)

Mapping:

- Item 1 to Choice D (Managed identity with the AcrPull role)
- Item 2 to Choice A (Admin credentials (suitable for dev/test scenarios only))
- Item 3 to Choice C (ACR webhook (continuous deployment trigger))
- Item 4 to Choice B (Azure Container Registry (recommended as the production image source))

### Question 48/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Horizon Financial configured their inference-api ACR Task with all three automatic trigger types enabled (source code commit, base image update, and scheduled/cron). Over the course of one week: on Monday, a developer merged a pull request into main; on Wednesday, someone edited the task's own YAML definition to add a build step, without pushing anything to the linked source repository; and on Friday, the vendor published a new patched version of the base OS image the Dockerfile depends on.

Which of the following correctly identifies what triggered an automatic build that week, and why? (Select all that apply)
```

Options (on-screen order):

1. Because all three trigger types were enabled simultaneously, a new build would have run every single day that week regardless of whether Monday's, Wednesday's, or Friday's events had occurred at all
2. If the team also wanted a rebuild every Sunday at midnight regardless of whether any code or base image changed, they would need to configure a scheduled (cron) trigger separately, since it is a distinct mechanism from the other two
3. Friday's base image release triggered a build, because base image update is its own automatic trigger type, independent of anything happening in the source repository
4. Wednesday's YAML edit, by itself, also triggered a build — any change to the task's own definition counts as a "source code commit" trigger
5. Monday's merge triggered a build, because it is a source code commit landing in the linked repository
6. None of these three events could have triggered a build unless a cron schedule was also configured, since a scheduled trigger is a prerequisite for the other two trigger types to function

Correct answer: Options 2, 3 and 5

Flag for the question bank: option 2 is worded as a hypothetical while the scenario says cron was already enabled. Verify against the portal key.

### Question 49/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Cascade Health's engineer pulls an image using its manifest digest (inference-api@sha256:0a2e...) rather than its tag. Because digests are immutable, this guarantees the exact same image bytes are retrieved every time, regardless of any later tag reassignment in the repository.

Question: Pulling an image by its manifest digest guarantees the exact same image bytes are retrieved every time, regardless of any later tag reassignment in the repository, because digests are immutable.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 1 (True)

### Question 50/60

- Type: ordering
- Instruction: Select the correct response:

Question text:

```text
Zava Emberly Financial is setting up Redis-based vector search for a new product-catalog feature. Four tasks remain:

(i) Convert 50,000 existing product embeddings to bytes and write them to keys under the "doc:" prefix.

(ii) Create the vector index, defining its schema (algorithm, data type, dimensions, distance metric) on keys with prefix "doc:".

(iii) Confirm the embedding model's actual output dimensionality, so the vector schema's DIM value matches it.

(iv) Run KNN queries against the index using dialect(2).

Which order correctly reflects the sequence these must occur in for all 50,000 products to end up searchable?
```

Options (on-screen order):

1. (iii) → (ii) → (i) → (iv)
2. (ii) → (i) → (iii) → (iv)
3. (i) → (iii) → (ii) → (iv)
4. (i) → (ii) → (iv) → (iii)

Correct answer: Option 1 ((iii) → (ii) → (i) → (iv))

Flag for the question bank: option 3 is technically workable because index creation backfills existing keys. Option 1 follows the dependency order. Verify against the portal key.

### Question 51/60

- Type: single-select
- Instruction: Select the correct response:

Question text:

```text
Zava Summit Analytics' SRE team runs a container app scaled out to five App Service instances. They need to write KQL queries correlating failures across all five instances and configure alert rules that fire automatically when error rates spike — with the data retained well beyond what's available through any single real-time console view.

Which capability should they configure to meet this requirement?
```

Options (on-screen order):

1. Browse the Kudu (SCM) site's file system at /home/LogFiles/ on each instance and manually download diagnostic dumps whenever alerting is needed
2. Stream output using az webapp log tail from the CLI, since this both displays and permanently persists output from all instances centrally
3. Configure Azure Monitor integration to send container logs (ConsoleLogs, HTTPLogs, PlatformLogs) to Log Analytics, enabling KQL queries and alert rules
4. Rely on the portal's Log Stream view, which aggregates real-time output from all scaled-out instances and retains it indefinitely for later KQL analysis

Correct answer: Option 3

### Question 52/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each query pattern observed at Zava Ternion Logistics in Column A with the RU-cost behavior or best practice it demonstrates in Column B.

Column A:
1. A lookup supplies both the item's id and its exact partition key value, and is executed as a point read rather than a query.
2. A query's WHERE clause makes no reference at all to the container's partition key, forcing it to fan out across every physical partition.
3. Two composite indexes are defined on the same two properties but with different sort-order combinations — one ascending-ascending, one ascending-descending.
4. A query includes the partition key value in its WHERE clause and is executed through query_items() rather than with cross-partition execution enabled.

Column B:
A. Requires separate composite indexes, since mixed sort-order combinations on the same properties can't share a single composite index
B. Costs around 1 RU and returns with the lowest latency among these read patterns
C. Is routed to a single partition, keeping RU cost and latency lower than a fan-out query
D. Incurs higher RU cost than necessary, since Cosmos DB must fan out to every partition to find matching items
```

Options (on-screen order):

1. 1-B, 2-C, 3-A, 4-D
2. 1-D, 2-B, 3-A, 4-C
3. 1-B, 2-D, 3-A, 4-C
4. 1-C, 2-D, 3-A, 4-B

Correct answer: Option 3 (1-B, 2-D, 3-A, 4-C)

Mapping:

- Item 1 to Choice B (Costs around 1 RU)
- Item 2 to Choice D (Incurs higher RU cost than necessary)
- Item 3 to Choice A (Requires separate composite indexes)
- Item 4 to Choice C (Is routed to a single partition)

### Question 53/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each business scenario at Zava Riverstone Diagnostics in Column A with the consistency level in Column B that correctly satisfies its requirement at the lowest reasonable RU cost.

Column A:
1. A patient-facing portal where a user must immediately see their own newly-submitted intake form on their next page load, but global cross-user ordering isn't required.
2. A regulatory compliance ledger requiring the strongest possible ordering guarantee across all readers and replicas, regardless of RU cost.
3. A nightly analytics job summarizing the previous day's records, with no requirement to see the most recent writes immediately.
4. A live queue-status display where updates must always be seen in the same order they were written, though a small, bounded delay in seeing the very latest write is acceptable.

Column B:
A. Strong
B. Bounded staleness
C. Session
D. Eventual
```

Options (on-screen order):

1. 1-B, 2-A, 3-D, 4-C
2. 1-D, 2-A, 3-C, 4-B
3. 1-C, 2-A, 3-D, 4-B
4. 1-C, 2-A, 3-B, 4-D

Correct answer: Option 3 (1-C, 2-A, 3-D, 4-B)

Mapping:

- Item 1 to Choice C (Session)
- Item 2 to Choice A (Strong)
- Item 3 to Choice D (Eventual)
- Item 4 to Choice B (Bounded staleness)

### Question 54/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Granite Peak Retail has a live production container with a vector policy set to dataType float32, dimensions 1536, and distanceFunction cosine. A developer wants to compare retrieval quality using dotproduct instead, and plans to do this by updating the existing container's vector policy in place, without creating a new container.

Question: An existing container's vector policy, including its distanceFunction, can be updated in place after the container has been created, without needing to create a new container.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 55/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Windermere Capital runs a read-heavy customer-support AI application. Its indexing policy currently indexes every property recursively via the default /* included path, including large embedding arrays and full document-summary text fields. Query metrics show low index utilization alongside consistently high RU charge per query, and write RU cost is elevated as well.

Which of the following selective-indexing actions correctly address this? (Select all that apply)
```

Options (on-screen order):

1. Set excludedPaths to exclude everything by default, and explicitly include only the properties actually referenced in WHERE or ORDER BY clauses
2. Since this is a read-heavy workload, the team should minimize indexing overall and accept the resulting higher per-query RU cost, the same trade-off appropriate for a write-heavy workload
3. Leaving large text fields such as document summaries indexed is fine, since range indexes only add read-time cost and never affect write-time cost
4. Prioritizing composite indexes around the container's top five to ten most frequent query patterns, rather than trying to cover every possible filter combination, is a reasonable way to balance write overhead against query benefit
5. Exclude the embedding array path from the standard range and composite indexing policy, since a range index on embedding values adds write cost without benefiting vector similarity search
6. Excluding the partition key path from indexing entirely would further reduce write RU cost with no functional downside, since the partition key is already used for routing

Correct answer: Options 1, 4 and 5

Flag for the question bank: option 1 is worded loosely. The intent is the documented pattern of excluding /* and including only queried paths.

### Question 56/60

- Type: ordering
- Instruction: Select the correct response:

Question text:

```text
Zava Thackeray Biotech is implementing zero-downtime rotation for a database credential secret, and also runs a time-based cache in front of get_secret() to reduce Key Vault calls. Four events occur:

(i) The app retries the failed operation using the credential returned by that bypassed fetch.

(ii) The database rejects a connection attempt made using the old, now-invalidated credential.

(iii) The app's error handler catches that auth failure and calls get_secret() again, explicitly bypassing the local cache for this one fetch rather than returning the still-cached old value.

(iv) An operator rotates the credential by calling set_secret(), creating a new version.

Which order correctly reflects the sequence needed for this rotation to succeed without downtime?
```

Options (on-screen order):

1. (i) → (ii) → (iv) → (iii)
2. (ii) → (i) → (iii) → (iv)
3. (iv) → (ii) → (iii) → (i)
4. (i) → (iii) → (ii) → (iv)

Correct answer: Option 3 ((iv) → (ii) → (iii) → (i))

### Question 57/60

- Type: multi-select (no count shown on screen)
- Instruction: Select the correct response(s):

Question text:

```text
Zava Kestrel Point Media's config store has a default (no-label) value for Pipeline:BatchSize plus a "Production"-labeled override, and separately a feature flag "UseNewModel" that toggles between two code paths. An operator wants to enable UseNewModel only in Production without redeploying, and is confused why loading with only the "Production" label selector still shows the old BatchSize default instead of the override, until a default selector is added to the load call as well.

Which of the following correctly describe the right configuration or behavior? (Select all that apply)
```

Options (on-screen order):

1. If the operator's load call only specifies the "Production" label selector and skips the default selector entirely, any key that has no "Production"-labeled variant will simply return no value, even if a default version of that key exists in the store
2. Loading with a selector list that includes both the default (no-label) selector and the "Production" label selector — with defaults loaded first — lets the Production-labeled value override the matching default key, which is why the override wasn't taking effect until the defaults selector was added
3. SettingSelector's key_filter and label_filter must always both be provided together for a selector to be valid; a selector cannot filter by label alone
4. Toggling UseNewModel in the store and having FeatureManager.is_enabled() evaluate it at runtime lets operators switch code paths without redeploying the application
5. A feature flag's state can only be changed by editing application code and redeploying, since FeatureManager.is_enabled() reads a value that's compiled into the application at build time
6. Since labels create environment-specific variants of the same key, a "Production"-labeled value and a default (no-label) value for BatchSize are actually two independent keys with no relationship to each other, so loading one never affects whether the other is used

Correct answer: Options 1, 2 and 4

Flag for the question bank: option 3 depends on SDK version (SettingSelector key_filter and label_filter requirements). Verify against the portal key.

### Question 58/60

- Type: matching
- Instruction: Select the correct response:

Question text:

```text
Match each concept in Column A with its correct behavior in Column B.

Column A:
1. Stable tag (e.g., app:v1)
2. Unique tag (e.g., v1.0.1-b124)
3. --write-enabled false
4. acr purge --untagged --ago 7d

Column B:
A. Removes images with no tag reference that are older than the specified age
B. Points to a different underlying image each time it's reassigned, sacrificing traceability
C. Prevents a locked image reference from being overwritten or deleted, while leaving it pullable
D. Remains fixed to one specific build permanently, supporting reliable rollback and audit trails
```

Options (on-screen order):

1. 1-B, 2-D, 3-C, 4-A
2. 1-D, 2-B, 3-C, 4-A
3. 1-D, 2-B, 3-A, 4-C
4. 1-B, 2-D, 3-A, 4-C

Correct answer: Option 1 (1-B, 2-D, 3-C, 4-A)

Mapping:

- Item 1 to Choice B (Points to a different underlying image each time it's reassigned)
- Item 2 to Choice D (Remains fixed to one specific build permanently)
- Item 3 to Choice C (Prevents a locked image reference from being overwritten or deleted)
- Item 4 to Choice A (Removes images with no tag reference that are older than the specified age)

Flag for the question bank: the acr purge wording is consistent with the Q30 portal key.

### Question 59/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Palisade Energy's engineer parameterizes a container query by passing @category as a query parameter, and separately reasons that because the query is now parameterized, Cosmos DB will automatically route it to a single partition — even though category is not the container's partition key.

Question: Parameterizing a query's filter value causes Cosmos DB to automatically route that query to a single partition, even when the parameterized field is not the container's partition key.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 2 (False)

### Question 60/60

- Type: true/false
- Instruction: Select the correct response:

Question text:

```text
Zava Blackthorn Security's application identity is granted only the Key Vault Secrets User role, with no role assigned on the App Configuration store itself, and the team is deciding whether this is sufficient for the app to resolve a Key Vault-referenced setting loaded through App Configuration.

Question: An identity needs both the Data Reader role on the App Configuration store and the Key Vault Secrets User role on the vault to successfully resolve a Key Vault-referenced setting loaded through App Configuration.
```

Options (on-screen order):

1. True
2. False

Correct answer: Option 1 (True)
