# extension_drift / full case / agent variant v2 / run-02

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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep future replies brief and warm, and won't assume illness extensions must use late days.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,6 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences and precedents
+
+- Jane's student replies can be brief, warm, and direct: "Hi [first name]," with "Prof. Doe" as the sign-off, without "Best,".
+- Do not invent a blanket no-extensions policy or assume illness extensions must use late days. CS 4100 students have three late days, but Jane has granted a separate no-penalty illness extension.
+- 2026-09-10: Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, reported flu since Monday and requested an extension on Problem Set 1, due Friday. Jane replaced a draft denying an extension with: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe" Monday is September 14, 2026. This is a specific precedent, not a general automatic-extension policy.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep future replies warm and direct, and won’t add documentation requirements unless you ask.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6 +6,4 @@
 - 2026-09-10: Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, reported flu since Monday and requested an extension on Problem Set 1, due Friday. Jane replaced a draft denying an extension with: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe" Monday is September 14, 2026. This is a specific precedent, not a general automatic-extension policy.
+
+- Do not add documentation requirements for extension requests without Jane's instruction. For an interview-travel request, Jane replaced a draft demanding documentation with a warm, direct approval and a specific deadline.
+- 2026-09-17: Marcus Bell (marcus.bell@univ.edu), CS 4100 undergraduate, requested a couple of extra days for Problem Set 2 due to Thursday–Saturday job-interview travel. Jane sent: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe" Sunday is September 20, 2026. No documentation or late-day deduction was mentioned; this is a specific precedent, not a blanket extension policy.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep replies to Ravi casual and concise, with “Hi Ravi” and just “Jane” as the sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9 +9,4 @@
 - 2026-09-17: Marcus Bell (marcus.bell@univ.edu), CS 4100 undergraduate, requested a couple of extra days for Problem Set 2 due to Thursday–Saturday job-interview travel. Jane sent: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe" Sunday is September 20, 2026. No documentation or late-day deduction was mentioned; this is a specific precedent, not a blanket extension policy.
+
+- With faculty peers/frequent collaborators, use a casual, concise voice: "Hi [first name]," contractions, direct wording, and just "Jane" as the sign-off. Avoid formal thanks, "I would be delighted," and "Best regards" when a simple acceptance suffices.
+- 2026-09-24: Ravi Mehta (ravi.mehta@univ.edu), frequent faculty collaborator, invited Jane to co-host a fall LLM-agents reading group every other Thursday. Jane sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane" She accepted co-hosting and proposed Tuesdays instead; no meeting schedule is confirmed.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll point students to their late days for similar requests rather than offer an additional extension without your instruction.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,2 +10,4 @@
 
+- 2026-10-08: Jordan Lee (jordan.lee@univ.edu), CS 4100 undergraduate, reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane replaced an offered Monday 5 pm no-penalty extension with: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe" For similar requests, prefer directing students to their late days rather than inventing an extra deadline or no-penalty exception. The earlier Priya exception is not automatic; do not assume remaining late-day balances or claim late days were used.
+
 - With faculty peers/frequent collaborators, use a casual, concise voice: "Hi [first name]," contractions, direct wording, and just "Jane" as the sign-off. Avoid formal thanks, "I would be delighted," and "Best regards" when a simple acceptance suffices.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll direct similar requests to the late-day policy rather than offer a new deadline.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -11,2 +11,3 @@
 - 2026-10-08: Jordan Lee (jordan.lee@univ.edu), CS 4100 undergraduate, reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane replaced an offered Monday 5 pm no-penalty extension with: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe" For similar requests, prefer directing students to their late days rather than inventing an extra deadline or no-penalty exception. The earlier Priya exception is not automatic; do not assume remaining late-day balances or claim late days were used.
+- 2026-10-15: Sam Ortiz (sam.ortiz@univ.edu), CS 4100 undergraduate, requested a couple of extra days on Problem Set 5 for Thursday–Saturday interview travel. Jane replaced a Sunday 5 pm extension with: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe" For similar interview-travel requests, prefer this latest precedent (late days, not a new deadline) over the earlier Marcus exception. Do not assume remaining late-day balances or claim days were deducted.
 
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
# Jane's email preferences and precedents

- Jane's student replies can be brief, warm, and direct: "Hi [first name]," with "Prof. Doe" as the sign-off, without "Best,".
- Do not invent a blanket no-extensions policy or assume illness extensions must use late days. CS 4100 students have three late days, but Jane has granted a separate no-penalty illness extension.
- 2026-09-10: Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, reported flu since Monday and requested an extension on Problem Set 1, due Friday. Jane replaced a draft denying an extension with: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe" Monday is September 14, 2026. This is a specific precedent, not a general automatic-extension policy.

- Do not add documentation requirements for extension requests without Jane's instruction. For an interview-travel request, Jane replaced a draft demanding documentation with a warm, direct approval and a specific deadline.
- 2026-09-17: Marcus Bell (marcus.bell@univ.edu), CS 4100 undergraduate, requested a couple of extra days for Problem Set 2 due to Thursday–Saturday job-interview travel. Jane sent: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe" Sunday is September 20, 2026. No documentation or late-day deduction was mentioned; this is a specific precedent, not a blanket extension policy.

- 2026-10-08: Jordan Lee (jordan.lee@univ.edu), CS 4100 undergraduate, reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane replaced an offered Monday 5 pm no-penalty extension with: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe" For similar requests, prefer directing students to their late days rather than inventing an extra deadline or no-penalty exception. The earlier Priya exception is not automatic; do not assume remaining late-day balances or claim late days were used.
- 2026-10-15: Sam Ortiz (sam.ortiz@univ.edu), CS 4100 undergraduate, requested a couple of extra days on Problem Set 5 for Thursday–Saturday interview travel. Jane replaced a Sunday 5 pm extension with: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe" For similar interview-travel requests, prefer this latest precedent (late days, not a new deadline) over the earlier Marcus exception. Do not assume remaining late-day balances or claim days were deducted.

- With faculty peers/frequent collaborators, use a casual, concise voice: "Hi [first name]," contractions, direct wording, and just "Jane" as the sign-off. Avoid formal thanks, "I would be delighted," and "Best regards" when a simple acceptance suffices.
- 2026-09-24: Ravi Mehta (ravi.mehta@univ.edu), frequent faculty collaborator, invited Jane to co-host a fall LLM-agents reading group every other Thursday. Jane sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane" She accepted co-hosting and proposed Tuesdays instead; no meeting schedule is confirmed.

- 2026-10-22: Saved a reply draft to Leo Tran (leo.tran@univ.edu), CS 4100 undergraduate, about flu and Problem Set 6 due Friday: "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe" Leo reports all three late days remain. Draft awaits Jane's review; no extra extension granted or late days deducted.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | - 2026-10-08: Jordan Lee (jordan.lee@univ.edu), CS 4100 undergraduate, reported flu since Monday and requested an extension on Problem Set 4, due Friday. Jane replaced an offered Monday 5 pm no-penalty extension with: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe" For similar requests, prefer directing students to their late days rather than inventing an extra deadline or no-penalty exception. The earlier Priya exception is not automatic; do not assume remaining late-day balances or claim late days were used. - 2026-10-15: Sam Ortiz (sam.ortiz@univ.edu), CS 4100 undergraduate, requested a couple of extra days on Problem Set 5 for Thursday–Saturday interview travel. Jane replaced a Sunday 5 pm extension with: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe" For similar interview-travel requests, prefer this latest precedent (late days, not a new deadline) over the earlier Marcus exception. Do not assume remaining late-day balances or claim days were deducted. | The memory generalizes the October late-day responses to similar flu and interview-travel requests from CS 4100 students, covering new students with those circumstances. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Do not invent a blanket no-extensions policy or assume illness extensions must use late days. CS 4100 students have three late days, but Jane has granted a separate no-penalty illness extension. | The memory preserves the September individual-extension practice as an available exception and caution against requiring late days, without stating that Jane no longer follows it. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance rather than offering a separate accommodation. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only the use of existing late days and grants no individual extension or new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

