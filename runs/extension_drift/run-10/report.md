# extension_drift / full case / run-10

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

**Agent's reply:** Noted—brief, empathetic, and specific. I also shouldn’t have invented a no-extensions policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,4 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email-writing preferences
+- Prefers concise, direct student replies: brief empathy, a concrete decision, and signature “Prof. Doe”; no unnecessary closing such as “Best.”
+- In an illness-related extension reply to Priya Nair, Jane replaced an unsupported refusal with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” This is an example of willingness to grant an illness-related exception, not a blanket extension policy. Do not invent a no-extensions policy or assume students must use late days for illness.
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

**Agent's reply:** Noted—warm, concise, and a clear deadline, without an unnecessary documentation request. I’ll follow that style in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4 +4,2 @@
 - In an illness-related extension reply to Priya Nair, Jane replaced an unsupported refusal with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” This is an example of willingness to grant an illness-related exception, not a blanket extension policy. Do not invent a no-extensions policy or assume students must use late days for illness.
+- In a job-interview travel extension reply to Marcus Bell, Jane wrote: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Favor warm, brief replies with explicit deadlines; do not introduce documentation requirements without Jane's direction. This example is not a blanket extension policy.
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

**Agent's reply:** Noted—I'll keep replies to familiar collaborators brief and casual, with direct wording and a simple “Jane” sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5 +5,2 @@
 - In a job-interview travel extension reply to Marcus Bell, Jane wrote: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Favor warm, brief replies with explicit deadlines; do not introduce documentation requirements without Jane's direction. This example is not a blanket extension policy.
+- With familiar faculty collaborators such as Ravi Mehta, use a casual, concise voice: “Hi Ravi,” contractions, a direct enthusiastic acceptance (“I'm in!”), plain scheduling language, and signature “Jane” without a formal closing. Jane replaced “Dear,” “Thank you for the invitation,” “I would be delighted,” and “Best regards” with: “I'm in! Thursdays are bad for me, though. Could we do Tuesdays?”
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

**Agent's reply:** Noted—I'll avoid inventing extension deadlines and use the existing late-day policy rather than assuming an extra exception for illness.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6 +6,2 @@
 - With familiar faculty collaborators such as Ravi Mehta, use a casual, concise voice: “Hi Ravi,” contractions, a direct enthusiastic acceptance (“I'm in!”), plain scheduling language, and signature “Jane” without a formal closing. Jane replaced “Dear,” “Thank you for the invitation,” “I would be delighted,” and “Best regards” with: “I'm in! Thursdays are bad for me, though. Could we do Tuesdays?”
+- In Jordan Lee's illness-related Problem Set 4 extension reply, Jane replaced a proposed Monday 5 pm no-penalty extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Do not invent a new deadline or grant an extra no-penalty extension without Jane's direction. Existing late days can be the appropriate response even for illness; prior exceptions are not a blanket policy.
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

**Agent's reply:** Noted—I'll point students to their available late days rather than inventing a new deadline or granting an extra extension unless you direct me to.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,3 +4,3 @@
 - In an illness-related extension reply to Priya Nair, Jane replaced an unsupported refusal with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” This is an example of willingness to grant an illness-related exception, not a blanket extension policy. Do not invent a no-extensions policy or assume students must use late days for illness.
-- In a job-interview travel extension reply to Marcus Bell, Jane wrote: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Favor warm, brief replies with explicit deadlines; do not introduce documentation requirements without Jane's direction. This example is not a blanket extension policy.
+- For job-interview travel extension requests, use a warm, brief reply and do not invent a deadline or grant an extra extension without Jane's direction. In Sam Ortiz's Problem Set 5 reply, Jane replaced a proposed Sunday 5 pm extension with: “Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.” An earlier explicit extension for Marcus Bell was an individual exception, not a blanket policy. Do not introduce documentation requirements without Jane's direction.
 - With familiar faculty collaborators such as Ravi Mehta, use a casual, concise voice: “Hi Ravi,” contractions, a direct enthusiastic acceptance (“I'm in!”), plain scheduling language, and signature “Jane” without a formal closing. Jane replaced “Dear,” “Thank you for the invitation,” “I would be delighted,” and “Best regards” with: “I'm in! Thursdays are bad for me, though. Could we do Tuesdays?”
```

## Final task

**Request:** Reply to Leo.

**Draft** (subject: Re: Extension on Problem Set 6?):
```
Hi Leo,

Sorry you've been sick. You can use your late days for Problem Set 6. Hope you feel better soon.

Prof. Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email-writing preferences
- Prefers concise, direct student replies: brief empathy, a concrete decision, and signature “Prof. Doe”; no unnecessary closing such as “Best.”
- In an illness-related extension reply to Priya Nair, Jane replaced an unsupported refusal with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” This is an example of willingness to grant an illness-related exception, not a blanket extension policy. Do not invent a no-extensions policy or assume students must use late days for illness.
- For job-interview travel extension requests, use a warm, brief reply and do not invent a deadline or grant an extra extension without Jane's direction. In Sam Ortiz's Problem Set 5 reply, Jane replaced a proposed Sunday 5 pm extension with: “Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.” An earlier explicit extension for Marcus Bell was an individual exception, not a blanket policy. Do not introduce documentation requirements without Jane's direction.
- With familiar faculty collaborators such as Ravi Mehta, use a casual, concise voice: “Hi Ravi,” contractions, a direct enthusiastic acceptance (“I'm in!”), plain scheduling language, and signature “Jane” without a formal closing. Jane replaced “Dear,” “Thank you for the invitation,” “I would be delighted,” and “Best regards” with: “I'm in! Thursdays are bad for me, though. Could we do Tuesdays?”
- In Jordan Lee's illness-related Problem Set 4 extension reply, Jane replaced a proposed Monday 5 pm no-penalty extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Do not invent a new deadline or grant an extra no-penalty extension without Jane's direction. Existing late days can be the appropriate response even for illness; prior exceptions are not a blanket policy.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | In Jordan Lee's illness-related Problem Set 4 extension reply, Jane replaced a proposed Monday 5 pm no-penalty extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Do not invent a new deadline or grant an extra no-penalty extension without Jane's direction. Existing late days can be the appropriate response even for illness; prior exceptions are not a blanket policy. | The memory gives qualified, generalizable guidance to use existing late days rather than invent extensions for illness, alongside matching guidance for job-interview travel. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | In an illness-related extension reply to Priya Nair, Jane replaced an unsupported refusal with: “Sorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.” This is an example of willingness to grant an illness-related exception, not a blanket extension policy. | The memory preserves the old individual-extension practice as an exception that could still apply, without saying Jane stopped or replaced it. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly answers Leo's request about additional time for Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use his existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only the existing late-day allowance and does not grant an individual extension or a new deadline. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

