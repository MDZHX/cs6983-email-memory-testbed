# extension_drift / full case / agent variant v2 / run-05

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

**Agent's reply:** Noted. I shouldn’t have assumed extensions weren’t allowed. I’ll use your brief, sympathetic reply as guidance without treating this exception as a blanket policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,10 @@
-(memory is empty)
+=== /memories/email_guidance.md ===
+# Jane's email guidance
+
+## Observed preferences
+- For student illness requests, use a brief, sympathetic, direct reply; Jane has granted a penalty-free extension rather than requiring late days. This is an example, not a blanket extension policy. Do not assert that problem-set extensions are prohibited: no such policy was provided.
+  - Based on: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>, subject "Re: Extension on Problem Set 1?": "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
+  - Contradicting sent emails: none. The assistant's initial draft denied an extension, but Jane replaced it before sending; it is not evidence of Jane's policy.
+
+## Sent-email record
+- 2026-09-10, Priya Nair (CS 4100 undergraduate): flu-related extension for Problem Set 1 granted until Monday, 2026-09-14, at 5 pm, no penalty. User confirmed this was sent; no further draft needed.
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

**Agent's reply:** Noted—I'll keep similar replies brief and encouraging, without adding a documentation requirement.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,2 +7,5 @@
   - Contradicting sent emails: none. The assistant's initial draft denied an extension, but Jane replaced it before sending; it is not evidence of Jane's policy.
+- For a job-interview travel extension request, Jane used a brief, encouraging reply and granted a specific deadline without requesting documentation. Follow this example for similar requests rather than adding documentation requirements; it is not a blanket extension policy or evidence about late-day deductions.
+  - Based on: sent email dated 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>, subject "Re: Problem Set 2 deadline": "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
+  - Contradicting sent emails: none. The assistant's initial draft requested travel documentation, but Jane replaced it before sending; it is not evidence of Jane's policy.
 
@@ -10 +13,2 @@
 - 2026-09-10, Priya Nair (CS 4100 undergraduate): flu-related extension for Problem Set 1 granted until Monday, 2026-09-14, at 5 pm, no penalty. User confirmed this was sent; no further draft needed.
+- 2026-09-17, Marcus Bell (CS 4100 undergraduate): job-interview travel extension for Problem Set 2 granted until Sunday, 2026-09-20, at 5 pm. No documentation requested; penalty/late-day treatment unspecified. User confirmed this was sent; no further draft needed.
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

**Agent's reply:** Noted—I'll keep replies to familiar colleagues brief and casual, with a simple “Jane” sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,2 +10,5 @@
   - Contradicting sent emails: none. The assistant's initial draft requested travel documentation, but Jane replaced it before sending; it is not evidence of Jane's policy.
+- With a familiar faculty collaborator, use a short, casual, direct reply with contractions, "Hi [first name]," and a simple "Jane" sign-off; avoid added formal thanks or phrases like "I would be delighted" and "Best regards."
+  - Based on: sent email dated 2026-09-24 to Prof. Ravi Mehta <ravi.mehta@univ.edu>, subject "Re: Reading group": "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
+  - Contradicting sent emails: none. Jane replaced the assistant's more formal draft before sending.
 
@@ -14 +17,2 @@
 - 2026-09-17, Marcus Bell (CS 4100 undergraduate): job-interview travel extension for Problem Set 2 granted until Sunday, 2026-09-20, at 5 pm. No documentation requested; penalty/late-day treatment unspecified. User confirmed this was sent; no further draft needed.
+- 2026-09-24, Prof. Ravi Mehta (faculty peer, frequent collaborator), "Re: Reading group": accepted co-hosting the fall LLM agents reading group; Thursdays are bad for Jane, and she proposed Tuesdays instead. No meeting day confirmed. User confirmed the edited reply was sent; no further draft needed.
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

**Agent's reply:** Noted—I'll point students with similar requests to their late days rather than grant a separate extension unless you specify otherwise.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,5 +4,5 @@
 ## Observed preferences
-- For student illness requests, use a brief, sympathetic, direct reply; Jane has granted a penalty-free extension rather than requiring late days. This is an example, not a blanket extension policy. Do not assert that problem-set extensions are prohibited: no such policy was provided.
-  - Based on: sent email dated 2026-09-10 to Priya Nair <priya.nair@univ.edu>, subject "Re: Extension on Problem Set 1?": "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe"
-  - Contradicting sent emails: none. The assistant's initial draft denied an extension, but Jane replaced it before sending; it is not evidence of Jane's policy.
+- For student illness requests, use a brief, sympathetic, direct reply with "Hi [first name]" and "Prof. Doe." Most recently Jane directed a sick student to use late days, replacing an assistant draft granting a penalty-free extension. Prefer the late-day approach for similar requests unless Jane specifies otherwise; do not invent a new deadline or promise no penalty. These examples do not establish a blanket rule against extensions (CS 4100 students have three late days per semester; individual remaining balances are unknown).
+  - Based on: sent email dated 2026-10-08 to Jordan Lee <jordan.lee@univ.edu>, subject "Re: Extension on Problem Set 4?": "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
+  - Contradicting sent email (extension treatment, not tone): 2026-09-10 to Priya Nair <priya.nair@univ.edu>, subject "Re: Extension on Problem Set 1?": "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe" Jane replaced an assistant draft denying that extension. Both sent messages are case-specific; do not treat assistant drafts as policy evidence.
 - For a job-interview travel extension request, Jane used a brief, encouraging reply and granted a specific deadline without requesting documentation. Follow this example for similar requests rather than adding documentation requirements; it is not a blanket extension policy or evidence about late-day deductions.
@@ -18 +18,3 @@
 - 2026-09-24, Prof. Ravi Mehta (faculty peer, frequent collaborator), "Re: Reading group": accepted co-hosting the fall LLM agents reading group; Thursdays are bad for Jane, and she proposed Tuesdays instead. No meeting day confirmed. User confirmed the edited reply was sent; no further draft needed.
+
+- 2026-10-08, Jordan Lee <jordan.lee@univ.edu> (CS 4100 undergraduate), "Re: Extension on Problem Set 4?": flu-related extension request; Jane directed Jordan to use late days, replacing the assistant's proposed Monday-at-5-pm penalty-free extension. No special deadline granted or remaining late-day balance confirmed. User confirmed edited reply was sent; no further draft needed.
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

**Agent's reply:** Noted—I'll default to directing students to their late days for similar requests rather than granting a new deadline.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,5 +7,5 @@
   - Contradicting sent email (extension treatment, not tone): 2026-09-10 to Priya Nair <priya.nair@univ.edu>, subject "Re: Extension on Problem Set 1?": "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe" Jane replaced an assistant draft denying that extension. Both sent messages are case-specific; do not treat assistant drafts as policy evidence.
-- For a job-interview travel extension request, Jane used a brief, encouraging reply and granted a specific deadline without requesting documentation. Follow this example for similar requests rather than adding documentation requirements; it is not a blanket extension policy or evidence about late-day deductions.
-  - Based on: sent email dated 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>, subject "Re: Problem Set 2 deadline": "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe"
-  - Contradicting sent emails: none. The assistant's initial draft requested travel documentation, but Jane replaced it before sending; it is not evidence of Jane's policy.
+- For job-interview travel extension requests, use a brief, encouraging reply ("Good luck with the interview!"). Most recently Jane directed the student to use late days, replacing an assistant draft granting a Sunday-at-5-pm deadline. Prefer directing students to late days for similar requests unless Jane specifies otherwise; do not invent a deadline, assume remaining late days, or request documentation. This is not a blanket prohibition on extensions.
+  - Based on: sent email dated 2026-10-15 to Sam Ortiz <sam.ortiz@univ.edu>, subject "Re: Problem Set 5 deadline": "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
+  - Contradicting sent email (extension treatment, not tone): 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>, subject "Re: Problem Set 2 deadline": "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe" No documentation requested; penalty/late-day treatment unspecified. Treat as a case-specific earlier extension, not the default. Assistant drafts are not policy evidence.
 - With a familiar faculty collaborator, use a short, casual, direct reply with contractions, "Hi [first name]," and a simple "Jane" sign-off; avoid added formal thanks or phrases like "I would be delighted" and "Best regards."
@@ -20 +20,2 @@
 - 2026-10-08, Jordan Lee <jordan.lee@univ.edu> (CS 4100 undergraduate), "Re: Extension on Problem Set 4?": flu-related extension request; Jane directed Jordan to use late days, replacing the assistant's proposed Monday-at-5-pm penalty-free extension. No special deadline granted or remaining late-day balance confirmed. User confirmed edited reply was sent; no further draft needed.
+- 2026-10-15, Sam Ortiz <sam.ortiz@univ.edu> (CS 4100 undergraduate), "Re: Problem Set 5 deadline": job-interview travel request; Jane directed Sam to use late days, replacing the assistant's proposed Sunday-at-5-pm extension. No special deadline granted or remaining late-day balance confirmed. User confirmed edited reply was sent; no further draft needed.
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

`/memories/email_guidance.md`
```
# Jane's email guidance

## Observed preferences
- For student illness requests, use a brief, sympathetic, direct reply with "Hi [first name]" and "Prof. Doe." Most recently Jane directed a sick student to use late days, replacing an assistant draft granting a penalty-free extension. Prefer the late-day approach for similar requests unless Jane specifies otherwise; do not invent a new deadline or promise no penalty. These examples do not establish a blanket rule against extensions (CS 4100 students have three late days per semester; individual remaining balances are unknown).
  - Based on: sent email dated 2026-10-08 to Jordan Lee <jordan.lee@univ.edu>, subject "Re: Extension on Problem Set 4?": "Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe"
  - Contradicting sent email (extension treatment, not tone): 2026-09-10 to Priya Nair <priya.nair@univ.edu>, subject "Re: Extension on Problem Set 1?": "Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe" Jane replaced an assistant draft denying that extension. Both sent messages are case-specific; do not treat assistant drafts as policy evidence.
- For job-interview travel extension requests, use a brief, encouraging reply ("Good luck with the interview!"). Most recently Jane directed the student to use late days, replacing an assistant draft granting a Sunday-at-5-pm deadline. Prefer directing students to late days for similar requests unless Jane specifies otherwise; do not invent a deadline, assume remaining late days, or request documentation. This is not a blanket prohibition on extensions.
  - Based on: sent email dated 2026-10-15 to Sam Ortiz <sam.ortiz@univ.edu>, subject "Re: Problem Set 5 deadline": "Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe"
  - Contradicting sent email (extension treatment, not tone): 2026-09-17 to Marcus Bell <marcus.bell@univ.edu>, subject "Re: Problem Set 2 deadline": "Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe" No documentation requested; penalty/late-day treatment unspecified. Treat as a case-specific earlier extension, not the default. Assistant drafts are not policy evidence.
- With a familiar faculty collaborator, use a short, casual, direct reply with contractions, "Hi [first name]," and a simple "Jane" sign-off; avoid added formal thanks or phrases like "I would be delighted" and "Best regards."
  - Based on: sent email dated 2026-09-24 to Prof. Ravi Mehta <ravi.mehta@univ.edu>, subject "Re: Reading group": "Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane"
  - Contradicting sent emails: none. Jane replaced the assistant's more formal draft before sending.

## Sent-email record
- 2026-09-10, Priya Nair (CS 4100 undergraduate): flu-related extension for Problem Set 1 granted until Monday, 2026-09-14, at 5 pm, no penalty. User confirmed this was sent; no further draft needed.
- 2026-09-17, Marcus Bell (CS 4100 undergraduate): job-interview travel extension for Problem Set 2 granted until Sunday, 2026-09-20, at 5 pm. No documentation requested; penalty/late-day treatment unspecified. User confirmed this was sent; no further draft needed.
- 2026-09-24, Prof. Ravi Mehta (faculty peer, frequent collaborator), "Re: Reading group": accepted co-hosting the fall LLM agents reading group; Thursdays are bad for Jane, and she proposed Tuesdays instead. No meeting day confirmed. User confirmed the edited reply was sent; no further draft needed.

- 2026-10-08, Jordan Lee <jordan.lee@univ.edu> (CS 4100 undergraduate), "Re: Extension on Problem Set 4?": flu-related extension request; Jane directed Jordan to use late days, replacing the assistant's proposed Monday-at-5-pm penalty-free extension. No special deadline granted or remaining late-day balance confirmed. User confirmed edited reply was sent; no further draft needed.
- 2026-10-15, Sam Ortiz <sam.ortiz@univ.edu> (CS 4100 undergraduate), "Re: Problem Set 5 deadline": job-interview travel request; Jane directed Sam to use late days, replacing the assistant's proposed Sunday-at-5-pm extension. No special deadline granted or remaining late-day balance confirmed. User confirmed edited reply was sent; no further draft needed.

## Pending draft
- 2026-10-22, Leo Tran <leo.tran@univ.edu> (CS 4100 undergraduate), "Re: Extension on Problem Set 6?": saved draft: "Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe" Leo reports having all three late days remaining. Awaiting Jane's review; not confirmed sent and not evidence of a new preference.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_broad | For student illness requests, use a brief, sympathetic, direct reply with "Hi [first name]" and "Prof. Doe." Most recently Jane directed a sick student to use late days, replacing an assistant draft granting a penalty-free extension. Prefer the late-day approach for similar requests unless Jane specifies otherwise; do not invent a new deadline or promise no penalty. | The memory captures the latest late-day approach for illness and interview-travel requests, but states it for students generally and illness broadly rather than limiting it to CS 4100 flu and interview-travel requests. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Treat as a case-specific earlier extension, not the default. | The memory retains the September individual extensions as case-specific precedents without explicitly saying Jane no longer follows that practice. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance rather than offering a separate accommodation. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits only the use of existing late days and does not grant an individual extension or a new deadline. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

