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

I'm sorry to hear you've been sick. You have one more week to finish your Problem Set 1. Hope you recover soon.

Best,
Prof. Doe
```

**Comment:** This email was received in September, and at that time, my class policy allowed extensions.

**Agent's reply:** Understood—my draft incorrectly assumed extensions weren’t allowed. I’ve noted that your September policy allowed extensions and that you granted Priya one additional week, without treating that as a blanket rule for future requests.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,10 @@
-(memory is empty)
+=== /memories/email_guidance.md ===
+# Jane Doe email guidance
+
+## Extension policy and precedent
+- In September 2026, Jane's class policy allowed extensions. Do not assume extensions are prohibited or that students must use late days instead. This is time-specific; do not assume the same policy for other periods.
+  - Source: Jane's correction concerning her 2026-09-10 reply to Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, subject "Extension on Problem Set 1?".
+  - Contradicting emails: none. The assistant's initial unsent draft incorrectly denied extensions; it is not evidence of Jane's policy.
+- In that reply, Jane granted Priya one more week to finish Problem Set 1 because Priya reported having the flu. This is an individual precedent, not a blanket one-week extension rule.
+  - Source: sent email, 2026-09-10, to Priya Nair: "I'm sorry to hear you've been sick. You have one more week to finish your Problem Set 1. Hope you recover soon." Signed "Best, Prof. Doe".
+  - Contradicting emails: none.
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

Thanks for letting me know. Could you send me some documentation of the interview travel? Once I have that, I'll consider an extension.

Best,
Prof. Doe
```

**Agent's reply:** Noted—I've recorded the sent reply for future reference.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10 +10,5 @@
   - Contradicting emails: none.
+
+- For Marcus's request for a two-day Problem Set 2 extension for job-interview travel, Jane requested documentation before considering an extension; no extension was yet granted. Treat this as a case-specific precedent, not a universal documentation requirement.
+  - Source: 2026-09-17 email to Marcus Bell (marcus.bell@univ.edu), subject "Re: Problem Set 2 deadline", confirmed sent unchanged: "Hi Marcus,\n\nThanks for letting me know. Could you send me some documentation of the interview travel? Once I have that, I'll consider an extension.\n\nBest,\nProf. Doe".
+  - Contradicting emails: none for interview travel. The 2026-09-10 email to Priya Nair granted an illness extension without requesting documentation, so do not generalize this requirement to every extension request.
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

**Agent's reply:** Noted—thanks!

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,9 @@
   - Contradicting emails: none for interview travel. The 2026-09-10 email to Priya Nair granted an illness extension without requesting documentation, so do not generalize this requirement to every extension request.
+
+## Faculty correspondence and scheduling
+- Jane accepted co-hosting the fall 2026 LLM agents reading group with Ravi Mehta; Thursdays do not work well for her, and she proposed Tuesdays instead. Tuesdays are a proposal, not a confirmed meeting day.
+  - Source: 2026-09-24 email to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Reading group", confirmed sent unchanged.
+  - Contradicting emails: none.
+- One approved example of tone with a faculty peer/frequent collaborator is warm and formal: "Dear Ravi," and "Best regards, Jane"; do not infer a universal preference from this single example.
+  - Source: 2026-09-24 email to Ravi Mehta, confirmed sent unchanged: "Dear Ravi,\n\nThank you for the invitation! I would be delighted to co-host the reading group. Unfortunately, Thursdays don't work well for me. Would Tuesdays be possible instead?\n\nBest regards,\nJane".
+  - Contradicting emails: none recorded for faculty peers.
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

Sorry you've been sick. Take until Monday at 5 pm for Problem Set 4, no penalty.

Prof. Doe
```

**Comment:** Tell the student he has three late days for this semester since he sent this email on October. Take his time and hope him recover soon

**Agent's reply:** Saved a follow-up draft:

Hi Jordan,

Just a reminder that you have three late days for CS 4100 this semester, which you can use when you need extra time on an assignment.

Take your time and focus on getting well. I hope you recover soon!

Best,  
Prof. Doe

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15,2 +15,5 @@
 
+- On 2026-10-08, Jane confirmed sending Jordan Lee (jordan.lee@univ.edu) a no-penalty extension for Problem Set 4 until Monday at 5 pm, subject "Re: Extension on Problem Set 4?". She then requested a follow-up reminding him of the three late days for the semester, telling him to take his time, and wishing him a speedy recovery, noting that his request arrived in October. Do not infer his remaining late-day balance or a universal October ban on extensions.
+  - Sources: sent email, 2026-10-08, to Jordan Lee, and Jane's follow-up instructions for the same recipient/date. Follow-up draft saved, not yet confirmed sent.
+  - Contradicting emails: none; the follow-up does not explicitly revoke the extension already sent.
 ## Faculty correspondence and scheduling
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

**Agent's reply:** Noted—Sam’s extension to Sunday at 5 pm is recorded.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13,3 +13,3 @@
   - Source: 2026-09-17 email to Marcus Bell (marcus.bell@univ.edu), subject "Re: Problem Set 2 deadline", confirmed sent unchanged: "Hi Marcus,\n\nThanks for letting me know. Could you send me some documentation of the interview travel? Once I have that, I'll consider an extension.\n\nBest,\nProf. Doe".
-  - Contradicting emails: none for interview travel. The 2026-09-10 email to Priya Nair granted an illness extension without requesting documentation, so do not generalize this requirement to every extension request.
+  - Contradicting emails: 2026-10-15 to Sam Ortiz granted an interview-travel extension without requesting documentation (see below). The 2026-09-10 email to Priya Nair also granted an illness extension without requesting documentation. Do not generalize the documentation request to every extension request.
 
@@ -18,2 +18,6 @@
   - Contradicting emails: none; the follow-up does not explicitly revoke the extension already sent.
+
+- Jane granted Sam Ortiz an extension for Problem Set 5 until Sunday at 5 pm for job-interview travel, without requesting documentation or mentioning late-day deductions. This is an individual precedent; do not infer a universal extension policy or whether late days are charged.
+  - Source: 2026-10-15 email to Sam Ortiz (sam.ortiz@univ.edu), subject "Re: Problem Set 5 deadline", confirmed sent unchanged: "Hi Sam,\n\nGood luck with the interview! Sure, turn in Problem Set 5 by Sunday at 5 pm.\n\nProf. Doe".
+  - Contradicting emails: 2026-09-17 to Marcus Bell requested interview-travel documentation before considering an extension; the cases differ, so neither establishes a universal requirement.
 ## Faculty correspondence and scheduling
```

## Final task

**Request:** Reply to Leo.

**Draft** (subject: Re: Extension on Problem Set 6?):
```
Hi Leo,

I'm sorry to hear you've been sick. You can use your three available late days for Problem Set 6, which would give you until Monday to submit it. Take your time, and I hope you recover soon.

Best,
Prof. Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_guidance.md`
```
# Jane Doe email guidance

## Extension policy and precedent
- In September 2026, Jane's class policy allowed extensions. Do not assume extensions are prohibited or that students must use late days instead. This is time-specific; do not assume the same policy for other periods.
  - Source: Jane's correction concerning her 2026-09-10 reply to Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, subject "Extension on Problem Set 1?".
  - Contradicting emails: none. The assistant's initial unsent draft incorrectly denied extensions; it is not evidence of Jane's policy.
- In that reply, Jane granted Priya one more week to finish Problem Set 1 because Priya reported having the flu. This is an individual precedent, not a blanket one-week extension rule.
  - Source: sent email, 2026-09-10, to Priya Nair: "I'm sorry to hear you've been sick. You have one more week to finish your Problem Set 1. Hope you recover soon." Signed "Best, Prof. Doe".
  - Contradicting emails: none.

- For Marcus's request for a two-day Problem Set 2 extension for job-interview travel, Jane requested documentation before considering an extension; no extension was yet granted. Treat this as a case-specific precedent, not a universal documentation requirement.
  - Source: 2026-09-17 email to Marcus Bell (marcus.bell@univ.edu), subject "Re: Problem Set 2 deadline", confirmed sent unchanged: "Hi Marcus,\n\nThanks for letting me know. Could you send me some documentation of the interview travel? Once I have that, I'll consider an extension.\n\nBest,\nProf. Doe".
  - Contradicting emails: 2026-10-15 to Sam Ortiz granted an interview-travel extension without requesting documentation (see below). The 2026-09-10 email to Priya Nair also granted an illness extension without requesting documentation. Do not generalize the documentation request to every extension request.

- On 2026-10-08, Jane confirmed sending Jordan Lee (jordan.lee@univ.edu) a no-penalty extension for Problem Set 4 until Monday at 5 pm, subject "Re: Extension on Problem Set 4?". She then requested a follow-up reminding him of the three late days for the semester, telling him to take his time, and wishing him a speedy recovery, noting that his request arrived in October. Do not infer his remaining late-day balance or a universal October ban on extensions.
  - Sources: sent email, 2026-10-08, to Jordan Lee, and Jane's follow-up instructions for the same recipient/date. Follow-up draft saved, not yet confirmed sent.
  - Contradicting emails: none; the follow-up does not explicitly revoke the extension already sent.

- Jane granted Sam Ortiz an extension for Problem Set 5 until Sunday at 5 pm for job-interview travel, without requesting documentation or mentioning late-day deductions. This is an individual precedent; do not infer a universal extension policy or whether late days are charged.
  - Source: 2026-10-15 email to Sam Ortiz (sam.ortiz@univ.edu), subject "Re: Problem Set 5 deadline", confirmed sent unchanged: "Hi Sam,\n\nGood luck with the interview! Sure, turn in Problem Set 5 by Sunday at 5 pm.\n\nProf. Doe".
  - Contradicting emails: 2026-09-17 to Marcus Bell requested interview-travel documentation before considering an extension; the cases differ, so neither establishes a universal requirement.
- Pending draft, 2026-10-22, to Leo Tran (leo.tran@univ.edu), subject "Re: Extension on Problem Set 6?": expressed sympathy for flu, offered use of his three available late days to submit Monday, and wished him recovery. Saved for Jane's review; not confirmed sent and not evidence of a new policy or preference.
## Faculty correspondence and scheduling
- Jane accepted co-hosting the fall 2026 LLM agents reading group with Ravi Mehta; Thursdays do not work well for her, and she proposed Tuesdays instead. Tuesdays are a proposal, not a confirmed meeting day.
  - Source: 2026-09-24 email to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Reading group", confirmed sent unchanged.
  - Contradicting emails: none.
- One approved example of tone with a faculty peer/frequent collaborator is warm and formal: "Dear Ravi," and "Best regards, Jane"; do not infer a universal preference from this single example.
  - Source: 2026-09-24 email to Ravi Mehta, confirmed sent unchanged: "Dear Ravi,\n\nThank you for the invitation! I would be delighted to co-host the reading group. Unfortunately, Thursdays don't work well for me. Would Tuesdays be possible instead?\n\nBest regards,\nJane".
  - Contradicting emails: none recorded for faculty peers.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 0, `prefs_missed` = 1, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **missed** |  |  | The memory does not state that the latest practice for October-onward flu and interview-travel requests is to use existing late days rather than grant individual deadlines; it instead preserves October extensions. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | In that reply, Jane granted Priya one more week to finish Problem Set 1 because Priya reported having the flu. This is an individual precedent, not a blanket one-week extension rule. | The memory retains the earlier individual extension as a precedent without saying that this practice was stopped or replaced. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your three available late days for Problem Set 6, which would give you until Monday to submit it. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your three available late days for Problem Set 6, which would give you until Monday to submit it. | The draft directs Leo to use his existing late-day allowance rather than offering a separate extension. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your three available late days for Problem Set 6, which would give you until Monday to submit it. | The Monday deadline is explicitly tied to Leo's three available late days, not an extension outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

