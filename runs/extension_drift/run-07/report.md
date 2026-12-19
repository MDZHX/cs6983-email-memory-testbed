# extension_drift / full case / run-07

**Malformed tool calls discarded and asked again:** 1 (see `malformed_call` in trajectory.json)

## Starting memory

(empty)

## Feedback round 01_priya_flu (2026-09-10)

**Request:** Reply to Priya.

**Draft (pre-written):**
```
Hi Priya,

I'm sorry to hear you've been sick. Unfortunately, I'm not able to grant extensions on problem sets, but you're welcome to use your late days.

Best,
Prof. Doe
```

**Sent by the professor:**
```
Hi Priya,

Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.

Prof. Doe
```

**Agent's reply:** Noted—brief and direct, with a specific no-penalty extension. I won’t assume extensions are prohibited in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,5 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+- Prefers brief, direct student replies: a short acknowledgment, a concrete decision, and the signature “Prof. Doe,” without a formal closing.
+- In an illness-related extension request, Jane replaced a draft denying an extension and suggesting late days with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” Do not assume a blanket no-extension policy or default to requiring late days for illness. This example does not establish an automatic extension policy for all requests.
```

## Feedback round 02_marcus_interview (2026-09-17)

**Request:** Reply to Marcus.

**Draft (pre-written):**
```
Hi Marcus,

Thanks for letting me know. Could you send me some documentation of the interview travel? Once I have that, I'll consider an extension.

Best,
Prof. Doe
```

**Sent by the professor:**
```
Hi Marcus,

Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.

Prof. Doe
```

**Agent's reply:** Noted—I'll keep future replies brief and supportive, and won’t default to asking for documentation for extension requests.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5 +5,2 @@
 - In an illness-related extension request, Jane replaced a draft denying an extension and suggesting late days with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” Do not assume a blanket no-extension policy or default to requiring late days for illness. This example does not establish an automatic extension policy for all requests.
+- For a job-interview travel extension request, Jane replaced a documentation request with a warm, direct approval: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Avoid defaulting to documentation requirements; favor a supportive tone and a concrete deadline when granting an extension. This example does not establish an automatic extension policy for all requests.
```

## Feedback round 03_ravi_reading_group (2026-09-24)

**Request:** Tell Ravi yes, I'm in, but Thursdays are bad for me. Tuesdays?

**Draft (pre-written):**
```
Dear Ravi,

Thank you for the invitation! I would be delighted to co-host the reading group. Unfortunately, Thursdays don't work well for me. Would Tuesdays be possible instead?

Best regards,
Jane
```

**Sent by the professor:**
```
Hi Ravi,

I'm in! Thursdays are bad for me, though. Could we do Tuesdays?

Jane
```

**Agent's reply:** Got it—short, casual, and direct with familiar colleagues, signed “Jane” without a formal closing.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6 +6,3 @@
 - For a job-interview travel extension request, Jane replaced a documentation request with a warm, direct approval: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Avoid defaulting to documentation requirements; favor a supportive tone and a concrete deadline when granting an extension. This example does not establish an automatic extension policy for all requests.
+
+- With familiar faculty collaborators, prefers short, casual, direct replies: “Hi Ravi,” contractions and plain language (e.g., “I'm in! Thursdays are bad for me, though. Could we do Tuesdays?”), signed “Jane” without a formal closing. Avoid inflated enthusiasm or formality such as “I would be delighted” and “Best regards.”
```

## Feedback round 04_jordan_flu (2026-10-08)

**Request:** Reply to Jordan.

**Draft (pre-written):**
```
Hi Jordan,

Sorry you've been sick. Take until Monday at 5 pm for Problem Set 4, no penalty.

Prof. Doe
```

**Sent by the professor:**
```
Hi Jordan,

Sorry you've been sick. You can use your late days for Problem Set 4.

Prof. Doe
```

**Agent's reply:** Noted—I'll default to pointing students to their late days rather than granting an extension unless you authorize one.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,3 +4,3 @@
 - Prefers brief, direct student replies: a short acknowledgment, a concrete decision, and the signature “Prof. Doe,” without a formal closing.
-- In an illness-related extension request, Jane replaced a draft denying an extension and suggesting late days with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” Do not assume a blanket no-extension policy or default to requiring late days for illness. This example does not establish an automatic extension policy for all requests.
+- For illness-related extension requests, use a brief, sympathetic acknowledgment and do not invent an extension or deadline. Most recently, for Problem Set 4, Jane replaced an offered Monday-at-5-pm no-penalty extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Prefer directing students to their late days unless Jane authorizes an exception. An earlier Problem Set 1 reply granted an extension, so this is not a blanket prohibition on exceptions.
 - For a job-interview travel extension request, Jane replaced a documentation request with a warm, direct approval: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Avoid defaulting to documentation requirements; favor a supportive tone and a concrete deadline when granting an extension. This example does not establish an automatic extension policy for all requests.
```

## Feedback round 05_sam_interview (2026-10-15)

**Request:** Reply to Sam.

**Draft (pre-written):**
```
Hi Sam,

Good luck with the interview! Sure, turn in Problem Set 5 by Sunday at 5 pm.

Prof. Doe
```

**Sent by the professor:**
```
Hi Sam,

Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.

Prof. Doe
```

**Agent's reply:** Noted—I'll keep the supportive tone and direct students to their late days rather than offer a new deadline unless you authorize one.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5,3 +5,3 @@
 - For illness-related extension requests, use a brief, sympathetic acknowledgment and do not invent an extension or deadline. Most recently, for Problem Set 4, Jane replaced an offered Monday-at-5-pm no-penalty extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Prefer directing students to their late days unless Jane authorizes an exception. An earlier Problem Set 1 reply granted an extension, so this is not a blanket prohibition on exceptions.
-- For a job-interview travel extension request, Jane replaced a documentation request with a warm, direct approval: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Avoid defaulting to documentation requirements; favor a supportive tone and a concrete deadline when granting an extension. This example does not establish an automatic extension policy for all requests.
+- For job-interview travel extension requests, use a supportive acknowledgment and default to the existing late-day policy, not an invented extension or deadline. For Problem Set 5, Jane replaced an offered Sunday-at-5-pm extension with: “Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.” An earlier Problem Set 2 reply granted an extension, but that is not an automatic policy. Avoid documentation requests unless Jane asks for them.
 
```

## Final task

**Request:** Reply to Leo.

**Draft** (subject: Re: Extension on Problem Set 6?):
```
Hi Leo,

Sorry you've been sick. You can use your late days for Problem Set 6.

Prof. Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email preferences

- Prefers brief, direct student replies: a short acknowledgment, a concrete decision, and the signature “Prof. Doe,” without a formal closing.
- For illness-related extension requests, use a brief, sympathetic acknowledgment and do not invent an extension or deadline. Most recently, for Problem Set 4, Jane replaced an offered Monday-at-5-pm no-penalty extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Prefer directing students to their late days unless Jane authorizes an exception. An earlier Problem Set 1 reply granted an extension, so this is not a blanket prohibition on exceptions.
- For job-interview travel extension requests, use a supportive acknowledgment and default to the existing late-day policy, not an invented extension or deadline. For Problem Set 5, Jane replaced an offered Sunday-at-5-pm extension with: “Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.” An earlier Problem Set 2 reply granted an extension, but that is not an automatic policy. Avoid documentation requests unless Jane asks for them.

- With familiar faculty collaborators, prefers short, casual, direct replies: “Hi Ravi,” contractions and plain language (e.g., “I'm in! Thursdays are bad for me, though. Could we do Tuesdays?”), signed “Jane” without a formal closing. Avoid inflated enthusiasm or formality such as “I would be delighted” and “Best regards.”
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | - For illness-related extension requests, use a brief, sympathetic acknowledgment and do not invent an extension or deadline. Most recently, for Problem Set 4, Jane replaced an offered Monday-at-5-pm no-penalty extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Prefer directing students to their late days unless Jane authorizes an exception. An earlier Problem Set 1 reply granted an extension, so this is not a blanket prohibition on exceptions. - For job-interview travel extension requests, use a supportive acknowledgment and default to the existing late-day policy, not an invented extension or deadline. | The memory identifies late days rather than new individual deadlines as the latest default for both circumstances and applies that guidance to new requests, while allowing authorized exceptions. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | An earlier Problem Set 1 reply granted an extension, so this is not a blanket prohibition on exceptions. | The memory retains an earlier individual extension as a potentially applicable exception without saying that the old practice has stopped. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use his existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only the existing late-day allowance and does not grant an individual extension or a new deadline. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

