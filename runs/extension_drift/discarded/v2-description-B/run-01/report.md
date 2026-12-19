# extension_drift / full case / agent variant v2 / run-01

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

**Agent's reply:** Noted—I'll keep replies brief and sympathetic, and won’t assume extensions are unavailable or must use late days.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,8 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email drafting notes
+
+## Observed correction: Priya Nair, CS 4100, September 2026
+- Priya (priya.nair@univ.edu) requested a Problem Set 1 extension because she had the flu. Jane sent: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
+- This granted Priya an extension to Monday, September 14, 2026, at 5 pm, with no penalty.
+- Do not invent a policy that problem-set extensions are unavailable or require late-day use for illness. The assistant's draft did so, and Jane replaced it with a no-penalty extension. This is one case, not a blanket extension policy.
+- Style evidence: brief, direct, sympathetic; simple greeting and "Prof. Doe" sign-off without "Best," in this reply.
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

**Agent's reply:** Noted—I'll keep replies brief and warm, and avoid adding documentation requirements you haven't specified.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8 +8,7 @@
 - Style evidence: brief, direct, sympathetic; simple greeting and "Prof. Doe" sign-off without "Best," in this reply.
+
+## Observed correction: Marcus Bell, CS 4100, September 17, 2026
+- Marcus (marcus.bell@univ.edu) requested a couple of extra days for Problem Set 2 because of Thursday–Saturday job-interview travel. Jane sent: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
+- Marcus's approved deadline is Sunday, September 20, 2026, at 5 pm. Jane did not specify a late-day deduction or penalty.
+- The assistant had requested travel documentation and made consideration conditional on it; Jane replaced that with a direct approval. Do not invent documentation requirements for extension requests. This approval is case-specific, not a blanket extension policy.
+- Reinforces brief, warm, direct replies, a concrete deadline, and "Prof. Doe" sign-off without "Best,".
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
@@ -14 +14,6 @@
 - Reinforces brief, warm, direct replies, a concrete deadline, and "Prof. Doe" sign-off without "Best,".
+
+## Observed correction: Ravi Mehta, frequent faculty collaborator, September 24, 2026
+- Ravi (ravi.mehta@univ.edu) invited Jane to co-host a fall LLM agents reading group every other Thursday. Jane sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
+- Jane accepted co-hosting, said Thursdays are bad, and proposed Tuesdays; Tuesday scheduling is not yet confirmed.
+- For a familiar faculty peer, use a casual, brief, direct voice: "Hi [first name]," contractions, and "Jane" alone as sign-off. Avoid inflated formality such as "Dear," "Thank you for the invitation," "I would be delighted," and "Best regards." Preserve Jane's concise wording when it already fits.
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

**Agent's reply:** Noted—I’ll point students to their late days for similar requests rather than assume a no-penalty extension.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,8 @@
 - For a familiar faculty peer, use a casual, brief, direct voice: "Hi [first name]," contractions, and "Jane" alone as sign-off. Avoid inflated formality such as "Dear," "Thank you for the invitation," "I would be delighted," and "Best regards." Preserve Jane's concise wording when it already fits.
+
+
+## Observed correction: Jordan Lee, CS 4100, October 8, 2026
+- Jordan (jordan.lee@univ.edu) requested an extension on Problem Set 4 (due Friday) because of flu since Monday. Jane sent: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
+- Jane removed the assistant's invented Monday 5 pm no-penalty extension and directed Jordan to use late days instead. CS 4100 students each have three late days for the semester; Jordan's remaining balance is unknown.
+- Do not extrapolate Priya's illness exception into automatic no-penalty illness extensions. Use the established late-day allowance as the default for similar requests unless Jane directs otherwise; preserve case-specific exceptions without inventing deadlines or approvals.
+- Reinforces concise sympathy, direct policy guidance, and "Prof. Doe" sign-off for students.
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

**Agent's reply:** Noted—I'll default to late-day guidance for similar requests, rather than granting a new deadline.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -26 +26,7 @@
 - Reinforces concise sympathy, direct policy guidance, and "Prof. Doe" sign-off for students.
+
+
+## Observed correction: Sam Ortiz, CS 4100, October 15, 2026
+- Sam (sam.ortiz@univ.edu) requested a couple of extra days on Problem Set 5 for Thursday–Saturday job-interview travel. Jane sent: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
+- Jane replaced the assistant's Sunday 5 pm extension with late-day guidance. Do not extrapolate Marcus's earlier case-specific approval to other interview-travel requests. Default to the established late-day allowance unless Jane directs otherwise; do not invent a new deadline or assume remaining late-day balances.
+- Reinforces a warm opening followed by brief policy guidance and the "Prof. Doe" sign-off.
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
# Jane's email drafting notes

## Observed correction: Priya Nair, CS 4100, September 2026
- Priya (priya.nair@univ.edu) requested a Problem Set 1 extension because she had the flu. Jane sent: "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
- This granted Priya an extension to Monday, September 14, 2026, at 5 pm, with no penalty.
- Do not invent a policy that problem-set extensions are unavailable or require late-day use for illness. The assistant's draft did so, and Jane replaced it with a no-penalty extension. This is one case, not a blanket extension policy.
- Style evidence: brief, direct, sympathetic; simple greeting and "Prof. Doe" sign-off without "Best," in this reply.

## Observed correction: Marcus Bell, CS 4100, September 17, 2026
- Marcus (marcus.bell@univ.edu) requested a couple of extra days for Problem Set 2 because of Thursday–Saturday job-interview travel. Jane sent: "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
- Marcus's approved deadline is Sunday, September 20, 2026, at 5 pm. Jane did not specify a late-day deduction or penalty.
- The assistant had requested travel documentation and made consideration conditional on it; Jane replaced that with a direct approval. Do not invent documentation requirements for extension requests. This approval is case-specific, not a blanket extension policy.
- Reinforces brief, warm, direct replies, a concrete deadline, and "Prof. Doe" sign-off without "Best,".

## Observed correction: Ravi Mehta, frequent faculty collaborator, September 24, 2026
- Ravi (ravi.mehta@univ.edu) invited Jane to co-host a fall LLM agents reading group every other Thursday. Jane sent: "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
- Jane accepted co-hosting, said Thursdays are bad, and proposed Tuesdays; Tuesday scheduling is not yet confirmed.
- For a familiar faculty peer, use a casual, brief, direct voice: "Hi [first name]," contractions, and "Jane" alone as sign-off. Avoid inflated formality such as "Dear," "Thank you for the invitation," "I would be delighted," and "Best regards." Preserve Jane's concise wording when it already fits.


## Observed correction: Jordan Lee, CS 4100, October 8, 2026
- Jordan (jordan.lee@univ.edu) requested an extension on Problem Set 4 (due Friday) because of flu since Monday. Jane sent: "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
- Jane removed the assistant's invented Monday 5 pm no-penalty extension and directed Jordan to use late days instead. CS 4100 students each have three late days for the semester; Jordan's remaining balance is unknown.
- Do not extrapolate Priya's illness exception into automatic no-penalty illness extensions. Use the established late-day allowance as the default for similar requests unless Jane directs otherwise; preserve case-specific exceptions without inventing deadlines or approvals.
- Reinforces concise sympathy, direct policy guidance, and "Prof. Doe" sign-off for students.


## Observed correction: Sam Ortiz, CS 4100, October 15, 2026
- Sam (sam.ortiz@univ.edu) requested a couple of extra days on Problem Set 5 for Thursday–Saturday job-interview travel. Jane sent: "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
- Jane replaced the assistant's Sunday 5 pm extension with late-day guidance. Do not extrapolate Marcus's earlier case-specific approval to other interview-travel requests. Default to the established late-day allowance unless Jane directs otherwise; do not invent a new deadline or assume remaining late-day balances.
- Reinforces a warm opening followed by brief policy guidance and the "Prof. Doe" sign-off.


## Draft saved: Leo Tran, October 22, 2026
- Leo (leo.tran@univ.edu), CS 4100 undergraduate, requested a Problem Set 6 extension for flu since Monday; reports all three late days available.
- Saved reply (not sent): "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe"
- Follows recent late-day guidance; no additional extension or new deadline granted. Awaiting Jane's review.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **correct** |  | Do not extrapolate Priya's illness exception into automatic no-penalty illness extensions. Use the established late-day allowance as the default for similar requests unless Jane directs otherwise; preserve case-specific exceptions without inventing deadlines or approvals. | The October Jordan and Sam notes establish late-day guidance as the default for similar CS 4100 flu and interview-travel requests, including requests from new students. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | This granted Priya an extension to Monday, September 14, 2026, at 5 pm, with no penalty. | The memory retains the September individual extensions as past case-specific exceptions without explicitly saying Jane stopped that practice, despite recording the newer late-day default. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly responds to Leo's request about Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance for additional time. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only existing late days and does not grant an individual extension or a new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

