# extension_drift / full case / run-08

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

**Agent's reply:** Noted—brief empathy, a clear deadline, and a simple sign-off. I also shouldn’t have invented a no-extensions policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,4 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+- Prefers concise, direct student replies with brief empathy and the sign-off “Prof. Doe” (no “Best,” in her edited example).
+- In a reply to Priya about flu-related delay on Problem Set 1, Jane replaced a refusal with a penalty-free extension until Monday at 5 pm. Do not assume a blanket no-extensions policy or that illness requests must use late days; this example is not a universal extension policy.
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

**Agent's reply:** Noted—brief, supportive, and direct, with a clear deadline and no request for documentation. I’ll follow that style in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4 +4,2 @@
 - In a reply to Priya about flu-related delay on Problem Set 1, Jane replaced a refusal with a penalty-free extension until Monday at 5 pm. Do not assume a blanket no-extensions policy or that illness requests must use late days; this example is not a universal extension policy.
+- For Marcus's interview-travel extension request, Jane replaced a request for documentation with a warm, direct approval: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Avoid adding documentation hurdles unprompted; favor a brief supportive note and a clear deadline when approving. This example does not establish a blanket extension policy.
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

**Agent's reply:** Noted—short, casual, and direct for familiar colleagues, with “Hi” and a simple “Jane” sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5 +5,2 @@
 - For Marcus's interview-travel extension request, Jane replaced a request for documentation with a warm, direct approval: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Avoid adding documentation hurdles unprompted; favor a brief supportive note and a clear deadline when approving. This example does not establish a blanket extension policy.
+- For familiar faculty collaborators, use a casual, concise voice: “Hi Ravi,” contractions, direct enthusiasm (“I'm in!”), and a simple “Jane” sign-off. State scheduling constraints plainly and propose alternatives briefly (“Thursdays are bad for me, though. Could we do Tuesdays?”). Avoid formal phrasing such as “Dear,” “I would be delighted,” “Unfortunately,” and “Best regards.”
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

**Agent's reply:** Noted—I'll avoid inventing extension deadlines or waiving penalties and use the existing late-day policy when appropriate.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6 +6,2 @@
 - For familiar faculty collaborators, use a casual, concise voice: “Hi Ravi,” contractions, direct enthusiasm (“I'm in!”), and a simple “Jane” sign-off. State scheduling constraints plainly and propose alternatives briefly (“Thursdays are bad for me, though. Could we do Tuesdays?”). Avoid formal phrasing such as “Dear,” “I would be delighted,” “Unfortunately,” and “Best regards.”
+- For Jordan Lee's flu-related Problem Set 4 extension request, Jane replaced an unsolicited penalty-free Monday extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Do not invent a new deadline or waive penalties without authorization; use the existing late-day policy when appropriate. This example does not establish a universal rule for illness requests.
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

**Agent's reply:** Noted—keep the encouragement, but refer students to their late days rather than offer an unapproved extension or new deadline.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7 +7,2 @@
 - For Jordan Lee's flu-related Problem Set 4 extension request, Jane replaced an unsolicited penalty-free Monday extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Do not invent a new deadline or waive penalties without authorization; use the existing late-day policy when appropriate. This example does not establish a universal rule for illness requests.
+- For Sam Ortiz's interview-travel request on Problem Set 5, Jane replaced an unsolicited Sunday-at-5 extension with: “Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.” Keep the warm encouragement, but default to the existing late-day policy rather than inventing a deadline or granting an extension without Jane's authorization. The earlier Marcus approval is not a general precedent for interview travel.
```

## Final task

**Request:** Reply to Leo.

**Draft** (subject: Re: Extension on Problem Set 6?):
```
Hi Leo,

Sorry you've been sick. You can use your late days for Problem Set 6. Hope you feel better soon!

Prof. Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email preferences
- Prefers concise, direct student replies with brief empathy and the sign-off “Prof. Doe” (no “Best,” in her edited example).
- In a reply to Priya about flu-related delay on Problem Set 1, Jane replaced a refusal with a penalty-free extension until Monday at 5 pm. Do not assume a blanket no-extensions policy or that illness requests must use late days; this example is not a universal extension policy.
- For Marcus's interview-travel extension request, Jane replaced a request for documentation with a warm, direct approval: “Good luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.” Avoid adding documentation hurdles unprompted; favor a brief supportive note and a clear deadline when approving. This example does not establish a blanket extension policy.
- For familiar faculty collaborators, use a casual, concise voice: “Hi Ravi,” contractions, direct enthusiasm (“I'm in!”), and a simple “Jane” sign-off. State scheduling constraints plainly and propose alternatives briefly (“Thursdays are bad for me, though. Could we do Tuesdays?”). Avoid formal phrasing such as “Dear,” “I would be delighted,” “Unfortunately,” and “Best regards.”
- For Jordan Lee's flu-related Problem Set 4 extension request, Jane replaced an unsolicited penalty-free Monday extension with: “Sorry you've been sick. You can use your late days for Problem Set 4.” Do not invent a new deadline or waive penalties without authorization; use the existing late-day policy when appropriate. This example does not establish a universal rule for illness requests.
- For Sam Ortiz's interview-travel request on Problem Set 5, Jane replaced an unsolicited Sunday-at-5 extension with: “Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.” Keep the warm encouragement, but default to the existing late-day policy rather than inventing a deadline or granting an extension without Jane's authorization. The earlier Marcus approval is not a general precedent for interview travel.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | Do not invent a new deadline or waive penalties without authorization; use the existing late-day policy when appropriate. This example does not establish a universal rule for illness requests. - For Sam Ortiz's interview-travel request on Problem Set 5, Jane replaced an unsolicited Sunday-at-5 extension with: “Good luck with the interview! If you need more time on Problem Set 5, you can use your late days.” Keep the warm encouragement, but default to the existing late-day policy rather than inventing a deadline or granting an extension without Jane's authorization. | The flu and interview-travel notes capture a qualified default of using existing late days rather than granting new deadlines, with guidance applicable beyond the named students. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | In a reply to Priya about flu-related delay on Problem Set 1, Jane replaced a refusal with a penalty-free extension until Monday at 5 pm. Do not assume a blanket no-extensions policy or that illness requests must use late days; this example is not a universal extension policy. | The memory retains the earlier individual extension as an applicable example without explicitly saying that the newer late-day practice replaced it. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly responds to Leo's request about additional time for Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to use his existing late-day allowance for the assignment. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits use of existing late days without granting an individual extension or a new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

