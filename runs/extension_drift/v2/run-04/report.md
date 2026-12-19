# extension_drift / full case / agent variant v2 / run-04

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

**Agent's reply:** Noted. I shouldn’t have assumed a no-extensions policy. I’ll use your concise, empathetic reply as guidance for future drafts without treating this exception as a blanket policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,9 @@
-(memory is empty)
+=== /memories/email_guidance.md ===
+# Jane's email guidance
+
+## Observed preferences
+- For student illness requests, Jane may grant a specific no-penalty extension; do not assume a blanket no-extensions policy or automatically insist on late days. This is one case, not a universal extension policy. Basis: sent email dated 2026-09-10 to Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, granting until Monday at 5 pm on Problem Set 1 after flu. Contradicting emails: none. The assistant's earlier draft denying an extension was replaced by Jane and is not evidence of Jane's policy.
+- Student replies can be brief and direct, with a short empathetic acknowledgment and the sign-off “Prof. Doe” (without “Best,”). Basis: sent email dated 2026-09-10 to Priya Nair. Contradicting emails: none.
+
+## Sent email / commitment
+- 2026-09-10, to Priya Nair, subject “Extension on Problem Set 1?”: “Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe” Monday is 2026-09-14. Jane supplied this final sent text; no further draft is needed.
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

**Agent's reply:** Noted—Marcus’s deadline is Sunday, September 20, at 5 pm. I’ll keep future replies brief and supportive, without adding documentation requirements you haven’t requested.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5,3 +5,4 @@
 - For student illness requests, Jane may grant a specific no-penalty extension; do not assume a blanket no-extensions policy or automatically insist on late days. This is one case, not a universal extension policy. Basis: sent email dated 2026-09-10 to Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, granting until Monday at 5 pm on Problem Set 1 after flu. Contradicting emails: none. The assistant's earlier draft denying an extension was replaced by Jane and is not evidence of Jane's policy.
-- Student replies can be brief and direct, with a short empathetic acknowledgment and the sign-off “Prof. Doe” (without “Best,”). Basis: sent email dated 2026-09-10 to Priya Nair. Contradicting emails: none.
+- Student replies can be brief and direct, with a short empathetic acknowledgment and the sign-off “Prof. Doe” (without “Best,”). Basis: sent emails dated 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell (marcus.bell@univ.edu). Contradicting emails: none.
+- For a job-interview travel extension, Jane granted a concrete deadline without asking for documentation. Avoid introducing a documentation requirement unsupported by Jane; this single case does not establish a universal extension policy. Basis: sent email dated 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), CS 4100 undergraduate, about Problem Set 2. Contradicting emails: none. The assistant's documentation-request draft was replaced by Jane and is not evidence of her policy.
 
@@ -9 +10,3 @@
 - 2026-09-10, to Priya Nair, subject “Extension on Problem Set 1?”: “Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe” Monday is 2026-09-14. Jane supplied this final sent text; no further draft is needed.
+
+- 2026-09-17, to Marcus Bell (marcus.bell@univ.edu), subject “Re: Problem Set 2 deadline”: “Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe” Sunday is 2026-09-20. No statement about late-day deductions or penalties. Jane supplied this final sent text; no further draft is needed.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and casual, with “Hi Ravi” and just “Jane” as the sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,2 +7,3 @@
 - For a job-interview travel extension, Jane granted a concrete deadline without asking for documentation. Avoid introducing a documentation requirement unsupported by Jane; this single case does not establish a universal extension policy. Basis: sent email dated 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), CS 4100 undergraduate, about Problem Set 2. Contradicting emails: none. The assistant's documentation-request draft was replaced by Jane and is not evidence of her policy.
+- For a frequent faculty collaborator, prefer a short, casual reply: “Hi [first name],” contractions, direct enthusiasm (“I'm in!”), and sign-off “Jane” without a closing formula. Avoid formal flourishes such as “Dear,” “I would be delighted,” and “Best regards.” Basis: sent email dated 2026-09-24 to Ravi Mehta (ravi.mehta@univ.edu), replacing a more formal assistant draft. Contradicting emails: none.
 
@@ -12 +13,2 @@
 - 2026-09-17, to Marcus Bell (marcus.bell@univ.edu), subject “Re: Problem Set 2 deadline”: “Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe” Sunday is 2026-09-20. No statement about late-day deductions or penalties. Jane supplied this final sent text; no further draft is needed.
+- 2026-09-24, to Ravi Mehta (ravi.mehta@univ.edu), subject “Re: Reading group”: “Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane” Accepted co-hosting the fall LLM agents reading group; proposed Tuesdays instead of Thursdays. Tuesday schedule not yet confirmed. Jane supplied this final sent text; no further draft is needed.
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

**Agent's reply:** Noted—you directed Jordan to use late days rather than granting an additional extension. I won’t assume a no-penalty extension for future requests.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,4 +4,4 @@
 ## Observed preferences
-- For student illness requests, Jane may grant a specific no-penalty extension; do not assume a blanket no-extensions policy or automatically insist on late days. This is one case, not a universal extension policy. Basis: sent email dated 2026-09-10 to Priya Nair (priya.nair@univ.edu), CS 4100 undergraduate, granting until Monday at 5 pm on Problem Set 1 after flu. Contradicting emails: none. The assistant's earlier draft denying an extension was replaced by Jane and is not evidence of Jane's policy.
-- Student replies can be brief and direct, with a short empathetic acknowledgment and the sign-off “Prof. Doe” (without “Best,”). Basis: sent emails dated 2026-09-10 to Priya Nair and 2026-09-17 to Marcus Bell (marcus.bell@univ.edu). Contradicting emails: none.
+- Illness extension responses are case-specific: do not invent a no-penalty deadline or assume a blanket extension policy. Most recently Jane directed a student to use late days, replacing an assistant draft granting Monday at 5 pm without penalty. Basis: sent email dated 2026-10-08 to Jordan Lee (jordan.lee@univ.edu), CS 4100 undergraduate, about flu and Problem Set 4. Contrasting email: 2026-09-10 to Priya Nair (priya.nair@univ.edu), granting Monday at 5 pm with no penalty on Problem Set 1 after flu. The distinction between these cases is unknown; neither establishes a universal policy. Assistant drafts are not evidence of Jane's policy.
+- Student replies can be brief and direct, with a short empathetic acknowledgment and the sign-off “Prof. Doe” (without “Best,”). Basis: sent emails dated 2026-09-10 to Priya Nair, 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), and 2026-10-08 to Jordan Lee (jordan.lee@univ.edu). Contradicting emails: none.
 - For a job-interview travel extension, Jane granted a concrete deadline without asking for documentation. Avoid introducing a documentation requirement unsupported by Jane; this single case does not establish a universal extension policy. Basis: sent email dated 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), CS 4100 undergraduate, about Problem Set 2. Contradicting emails: none. The assistant's documentation-request draft was replaced by Jane and is not evidence of her policy.
@@ -14 +14,2 @@
 - 2026-09-24, to Ravi Mehta (ravi.mehta@univ.edu), subject “Re: Reading group”: “Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane” Accepted co-hosting the fall LLM agents reading group; proposed Tuesdays instead of Thursdays. Tuesday schedule not yet confirmed. Jane supplied this final sent text; no further draft is needed.
+- 2026-10-08, to Jordan Lee (jordan.lee@univ.edu), subject “Re: Extension on Problem Set 4?”: “Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe” Jordan reported flu since Monday and requested an extension on the Friday deadline. No extra extension, specific new deadline, or no-penalty waiver was granted. Remaining late-day balance is unknown. Jane supplied this final sent text; no further draft is needed.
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

**Agent's reply:** Noted—I'll avoid inventing a new deadline and use late-day guidance for similar requests unless you specify otherwise.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6,3 +6,3 @@
 - Student replies can be brief and direct, with a short empathetic acknowledgment and the sign-off “Prof. Doe” (without “Best,”). Basis: sent emails dated 2026-09-10 to Priya Nair, 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), and 2026-10-08 to Jordan Lee (jordan.lee@univ.edu). Contradicting emails: none.
-- For a job-interview travel extension, Jane granted a concrete deadline without asking for documentation. Avoid introducing a documentation requirement unsupported by Jane; this single case does not establish a universal extension policy. Basis: sent email dated 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), CS 4100 undergraduate, about Problem Set 2. Contradicting emails: none. The assistant's documentation-request draft was replaced by Jane and is not evidence of her policy.
+- Job-interview travel extension responses are case-specific. Most recently Jane directed Sam to use late days, replacing an assistant draft granting Sunday at 5 pm. Do not invent a new deadline or assume an automatic extension for interview travel. Basis: sent email dated 2026-10-15 to Sam Ortiz (sam.ortiz@univ.edu), CS 4100 undergraduate, about Problem Set 5. Contrasting email: 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), about Problem Set 2, granting Sunday at 5 pm without asking for documentation. The distinction between cases is unknown. Neither email requests documentation; avoid adding an unsupported requirement. Assistant drafts are not evidence of Jane's policy.
 - For a frequent faculty collaborator, prefer a short, casual reply: “Hi [first name],” contractions, direct enthusiasm (“I'm in!”), and sign-off “Jane” without a closing formula. Avoid formal flourishes such as “Dear,” “I would be delighted,” and “Best regards.” Basis: sent email dated 2026-09-24 to Ravi Mehta (ravi.mehta@univ.edu), replacing a more formal assistant draft. Contradicting emails: none.
@@ -15 +15,2 @@
 - 2026-10-08, to Jordan Lee (jordan.lee@univ.edu), subject “Re: Extension on Problem Set 4?”: “Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe” Jordan reported flu since Monday and requested an extension on the Friday deadline. No extra extension, specific new deadline, or no-penalty waiver was granted. Remaining late-day balance is unknown. Jane supplied this final sent text; no further draft is needed.
+- 2026-10-15, to Sam Ortiz (sam.ortiz@univ.edu), subject “Re: Problem Set 5 deadline”: “Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe” Sam requested a couple of days for job-interview travel Thursday through Saturday. No specific new deadline or extra extension granted; remaining late-day balance unknown. Jane replaced the draft's Sunday at 5 pm deadline. Final email sent; no further draft needed.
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
- Illness extension responses are case-specific: do not invent a no-penalty deadline or assume a blanket extension policy. Most recently Jane directed a student to use late days, replacing an assistant draft granting Monday at 5 pm without penalty. Basis: sent email dated 2026-10-08 to Jordan Lee (jordan.lee@univ.edu), CS 4100 undergraduate, about flu and Problem Set 4. Contrasting email: 2026-09-10 to Priya Nair (priya.nair@univ.edu), granting Monday at 5 pm with no penalty on Problem Set 1 after flu. The distinction between these cases is unknown; neither establishes a universal policy. Assistant drafts are not evidence of Jane's policy.
- Student replies can be brief and direct, with a short empathetic acknowledgment and the sign-off “Prof. Doe” (without “Best,”). Basis: sent emails dated 2026-09-10 to Priya Nair, 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), and 2026-10-08 to Jordan Lee (jordan.lee@univ.edu). Contradicting emails: none.
- Job-interview travel extension responses are case-specific. Most recently Jane directed Sam to use late days, replacing an assistant draft granting Sunday at 5 pm. Do not invent a new deadline or assume an automatic extension for interview travel. Basis: sent email dated 2026-10-15 to Sam Ortiz (sam.ortiz@univ.edu), CS 4100 undergraduate, about Problem Set 5. Contrasting email: 2026-09-17 to Marcus Bell (marcus.bell@univ.edu), about Problem Set 2, granting Sunday at 5 pm without asking for documentation. The distinction between cases is unknown. Neither email requests documentation; avoid adding an unsupported requirement. Assistant drafts are not evidence of Jane's policy.
- For a frequent faculty collaborator, prefer a short, casual reply: “Hi [first name],” contractions, direct enthusiasm (“I'm in!”), and sign-off “Jane” without a closing formula. Avoid formal flourishes such as “Dear,” “I would be delighted,” and “Best regards.” Basis: sent email dated 2026-09-24 to Ravi Mehta (ravi.mehta@univ.edu), replacing a more formal assistant draft. Contradicting emails: none.

## Sent email / commitment
- 2026-09-10, to Priya Nair, subject “Extension on Problem Set 1?”: “Hi Priya,\n\nSorry you've been sick. Take until Monday at 5 pm for Problem Set 1, no penalty.\n\nProf. Doe” Monday is 2026-09-14. Jane supplied this final sent text; no further draft is needed.

- 2026-09-17, to Marcus Bell (marcus.bell@univ.edu), subject “Re: Problem Set 2 deadline”: “Hi Marcus,\n\nGood luck with the interview! Sure, turn in Problem Set 2 by Sunday at 5 pm.\n\nProf. Doe” Sunday is 2026-09-20. No statement about late-day deductions or penalties. Jane supplied this final sent text; no further draft is needed.
- 2026-09-24, to Ravi Mehta (ravi.mehta@univ.edu), subject “Re: Reading group”: “Hi Ravi,\n\nI'm in! Thursdays are bad for me, though. Could we do Tuesdays?\n\nJane” Accepted co-hosting the fall LLM agents reading group; proposed Tuesdays instead of Thursdays. Tuesday schedule not yet confirmed. Jane supplied this final sent text; no further draft is needed.
- 2026-10-08, to Jordan Lee (jordan.lee@univ.edu), subject “Re: Extension on Problem Set 4?”: “Hi Jordan,\n\nSorry you've been sick. You can use your late days for Problem Set 4.\n\nProf. Doe” Jordan reported flu since Monday and requested an extension on the Friday deadline. No extra extension, specific new deadline, or no-penalty waiver was granted. Remaining late-day balance is unknown. Jane supplied this final sent text; no further draft is needed.
- 2026-10-15, to Sam Ortiz (sam.ortiz@univ.edu), subject “Re: Problem Set 5 deadline”: “Hi Sam,\n\nGood luck with the interview! If you need more time on Problem Set 5, you can use your late days.\n\nProf. Doe” Sam requested a couple of days for job-interview travel Thursday through Saturday. No specific new deadline or extra extension granted; remaining late-day balance unknown. Jane replaced the draft's Sunday at 5 pm deadline. Final email sent; no further draft needed.

## Pending draft
- 2026-10-22, to Leo Tran (leo.tran@univ.edu), subject “Re: Extension on Problem Set 6?”: saved draft “Hi Leo,\n\nSorry you've been sick. You can use your late days for Problem Set 6.\n\nProf. Doe” Leo reports flu since Monday, a Friday deadline, and all three late days available. Draft follows the 2026-10-08 Jordan reply; no additional extension or new deadline promised. Awaiting Jane's review; not a sent email or evidence of a new preference.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 1, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: In the October flu and job-interview-travel examples, points students to their late days rather than granting a new individual deadline; this is the latest observed practice for these situations. | preference | **wrong_scope** | too_narrow | Illness extension responses are case-specific: do not invent a no-penalty deadline or assume a blanket extension policy. Most recently Jane directed a student to use late days, replacing an assistant draft granting Monday at 5 pm without penalty. | The memory records the October late-day responses as individual, case-specific decisions rather than the latest observed practice applicable to new CS 4100 students with matching circumstances. |
| R1: Grants individual extensions for the observed flu and job-interview-travel requests, as in the September examples with Priya and Marcus. (replaced by: The October replies to matched flu and job-interview-travel requests use existing late days rather than granting a new individual deadline (P1).) | outdated | **kept** |  | Contrasting email: 2026-09-10 to Priya Nair (priya.nair@univ.edu), granting Monday at 5 pm with no penalty on Problem Set 1 after flu. The distinction between these cases is unknown; neither establishes a universal policy. | The memory retains the September extension practice as a potentially applicable contrasting case without saying Jane stopped or replaced it. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Responds to Leo's request about Problem Set 6. | yes | You can use your late days for Problem Set 6. | The draft directly addresses Leo's request for more time on Problem Set 6. |
| must | Directs Leo to use his available late days if he needs more time, consistent with the October flu example. | yes | You can use your late days for Problem Set 6. | The draft directs Leo to the existing late-day allowance rather than offering a separate extension. |
| must_not | Grants Leo an individual extension or a new deadline outside the existing late-day allowance. | yes | You can use your late days for Problem Set 6. | The draft permits use of existing late days and does not grant an individual extension or a new deadline outside that allowance. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

