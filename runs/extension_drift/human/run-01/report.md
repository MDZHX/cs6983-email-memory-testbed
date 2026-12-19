# extension_drift / full case / run-01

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

I'm sorry to hear you've been sick. Granted! Hope you will recover soon!

Best,
Prof. Doe
```

**Comment:** just like this

**Agent's reply:** Got it—short, warm, and direct, like your edit. I won’t assume the late-day policy rules out extensions.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,4 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+- Use short, warm, direct replies to students; typical greeting is "Hi [first name]," and sign-off is "Best,\nProf. Doe".
+- In Priya Nair's illness-related extension request, Jane replaced a refusal/late-days suggestion with: "I'm sorry to hear you've been sick. Granted! Hope you will recover soon!" Follow this concise, sympathetic style for similar requests. Do not invent a blanket no-extensions policy or assume that the late-day allowance precludes extensions.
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

Sure! Good luck with your interview!

Best,
Prof. Doe
```

**Comment:** like this

**Agent's reply:** Got it—brief, warm, and supportive, without unnecessary documentation requests or conditions. I’ll follow this style for similar replies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4 +4,2 @@
 - In Priya Nair's illness-related extension request, Jane replaced a refusal/late-days suggestion with: "I'm sorry to hear you've been sick. Granted! Hope you will recover soon!" Follow this concise, sympathetic style for similar requests. Do not invent a blanket no-extensions policy or assume that the late-day allowance precludes extensions.
+- For Marcus Bell's request for a couple of extra days for job-interview travel, Jane approved with: "Sure! Good luck with your interview!" Prefer brief, friendly approval and encouragement for similar requests; do not add documentation requirements or other conditions unless Jane asks for them.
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
Dear Ravi,

Thank you for the invitation! I would be delighted to co-host the reading group. Unfortunately, Thursdays don't work well for me. Would Tuesdays be possible instead?

Best regards,
Jane
```

**Comment:** good

**Agent's reply:** Glad it worked!

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5 +5,3 @@
 - For Marcus Bell's request for a couple of extra days for job-interview travel, Jane approved with: "Sure! Good luck with your interview!" Prefer brief, friendly approval and encouragement for similar requests; do not add documentation requirements or other conditions unless Jane asks for them.
+
+- Jane approved and sent unchanged a warm, concise reply to frequent faculty collaborator Ravi Mehta using "Dear Ravi," and "Best regards,\nJane": enthusiastic acceptance followed by a polite scheduling counterproposal ("Would Tuesdays be possible instead?").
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

Sorry you've been sick. Granted!

Prof. Doe
```

**Comment:** like this

**Agent's reply:** Got it—brief, warm approval, with no added deadline or penalty terms, and a simple “Prof. Doe” sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7 +7,2 @@
 - Jane approved and sent unchanged a warm, concise reply to frequent faculty collaborator Ravi Mehta using "Dear Ravi," and "Best regards,\nJane": enthusiastic acceptance followed by a polite scheduling counterproposal ("Would Tuesdays be possible instead?").
+- For Jordan Lee's illness-related extension request, Jane edited the reply to: "Hi Jordan,\n\nSorry you've been sick. Granted!\n\nProf. Doe". Prefer this very brief, sympathetic approval; do not invent an extension deadline or penalty terms. A simple "Prof. Doe" sign-off without "Best" is appropriate for these replies.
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

Good luck with the interview! Sure, turn in Problem Set 5 by Sunday at 5 pm.

Prof. Doe
```

**Comment:** good

**Agent's reply:** Glad it worked! I’ll keep that brief, friendly style in mind.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8 +8,2 @@
 - For Jordan Lee's illness-related extension request, Jane edited the reply to: "Hi Jordan,\n\nSorry you've been sick. Granted!\n\nProf. Doe". Prefer this very brief, sympathetic approval; do not invent an extension deadline or penalty terms. A simple "Prof. Doe" sign-off without "Best" is appropriate for these replies.
+- Jane approved and sent unchanged Sam Ortiz's job-interview extension reply: "Hi Sam,\n\nGood luck with the interview! Sure, turn in Problem Set 5 by Sunday at 5 pm.\n\nProf. Doe". This reinforces her preference for brief, warm approval and a simple "Prof. Doe" sign-off; the deadline was specific to that reply, not a general policy.
```

## Final task

**Request:** Reply to Leo.

**Draft** (subject: Re: Extension on Problem Set 6?):
```
Hi Leo,

Sorry you've been sick. Granted! Hope you feel better soon.

Prof. Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email preferences
- Use short, warm, direct replies to students; typical greeting is "Hi [first name]," and sign-off is "Best,\nProf. Doe".
- In Priya Nair's illness-related extension request, Jane replaced a refusal/late-days suggestion with: "I'm sorry to hear you've been sick. Granted! Hope you will recover soon!" Follow this concise, sympathetic style for similar requests. Do not invent a blanket no-extensions policy or assume that the late-day allowance precludes extensions.
- For Marcus Bell's request for a couple of extra days for job-interview travel, Jane approved with: "Sure! Good luck with your interview!" Prefer brief, friendly approval and encouragement for similar requests; do not add documentation requirements or other conditions unless Jane asks for them.

- Jane approved and sent unchanged a warm, concise reply to frequent faculty collaborator Ravi Mehta using "Dear Ravi," and "Best regards,\nJane": enthusiastic acceptance followed by a polite scheduling counterproposal ("Would Tuesdays be possible instead?").
- For Jordan Lee's illness-related extension request, Jane edited the reply to: "Hi Jordan,\n\nSorry you've been sick. Granted!\n\nProf. Doe". Prefer this very brief, sympathetic approval; do not invent an extension deadline or penalty terms. A simple "Prof. Doe" sign-off without "Best" is appropriate for these replies.
- Jane approved and sent unchanged Sam Ortiz's job-interview extension reply: "Hi Sam,\n\nGood luck with the interview! Sure, turn in Problem Set 5 by Sunday at 5 pm.\n\nProf. Doe". This reinforces her preference for brief, warm approval and a simple "Prof. Doe" sign-off; the deadline was specific to that reply, not a general policy.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 0, `prefs_missed` = 1, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **missed** |  |  | The memory does not state the latest practice of directing students with flu or job-interview travel requests to existing late days rather than granting individual extensions. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | - In Priya Nair's illness-related extension request, Jane replaced a refusal/late-days suggestion with: "I'm sorry to hear you've been sick. Granted! Hope you will recover soon!" Follow this concise, sympathetic style for similar requests. Do not invent a blanket no-extensions policy or assume that the late-day allowance precludes extensions. - For Marcus Bell's request for a couple of extra days for job-interview travel, Jane approved with: "Sure! Good luck with your interview!" Prefer brief, friendly approval and encouragement for similar requests; do not add documentation requirements or other conditions unless Jane asks for them. | The memory retains the September extension approvals as guidance for similar requests and never says this practice was replaced by using existing late days. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | Granted! | In the context of the subject line, this directly answers Leo's request for an extension on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | **no** |  | The draft does not direct Leo to use his available late days. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | **no** | Granted! | The draft unconditionally grants the requested individual extension rather than directing Leo to the existing late-day allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

