# context_one_offs / full case / agent variant v2 / run-02

## Starting memory

(empty)

## Feedback round 01_peer_reschedule (2026-09-14)

**Request:** Tell Ravi I need to push Thursday's meeting. My mom is having surgery and I'm flying to Chicago Wednesday night. Next Tuesday?

**Draft (pre-written):**
```
Dear Prof. Mehta,

I'm afraid I need to reschedule our Thursday meeting due to a conflict. Would next Tuesday work for you instead?

Best regards,
Jane Doe
```

**Sent by the professor:**
```
Hi Ravi,

Congratulations on the NSF grant! That's fantastic news.

I need to push Thursday. My mom is having surgery and I'm flying to Chicago Wednesday night. Could we do next Tuesday, any time after 2?

Jane
```

**Agent's reply:** Got it—my draft was too formal and left out both your explanation and Ravi’s good news. I’ll keep future drafts to close colleagues warmer and more direct, and preserve personal details you ask me to share.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,15 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+- For a frequent faculty collaborator, use a warm, direct, informal style: first-name greeting ("Hi Ravi"), concise paragraphs, and a first-name-only signature ("Jane"), rather than titles and formal closings.
+  - Evidence: 2026-09-14, sent email to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Thursday + news"; Jane replaced the formal draft with this wording.
+  - Contradicting emails: none known.
+- Acknowledge good news in the email being answered, with genuine warmth, rather than addressing only scheduling.
+  - Evidence: 2026-09-14, sent email to Ravi Mehta; opened with "Congratulations on the NSF grant! That's fantastic news."
+  - Contradicting emails: none known.
+- Preserve personal explanations Jane explicitly asks to share rather than replacing them with a vague "conflict." Do not assume private details should be omitted when she supplies them for the email.
+  - Evidence: 2026-09-14, sent email to Ravi Mehta; Jane restored the explanation of her mother's surgery and travel that the draft had omitted.
+  - Contradicting emails: none known.
+
+# Progress
+- 2026-09-14: Jane reported editing and sending the Ravi Mehta reply. No further draft needed. Her sent reply proposed next Tuesday, September 22, any time after 2, instead of Thursday's paper-outline meeting. This availability is specific to that meeting, not a standing preference.
```

## Feedback round 02_class_office_hours (2026-09-15)

**Request:** Tell the class I'm moving Thursday's office hours, I have a doctor's appointment. Friday 2 to 3 works. Our usual room is booked Friday, so it'll be in WVH 210.

**Draft (pre-written):**
```
Hi everyone,

Because of a doctor's appointment, I need to move this Thursday's office hours. I'll hold them on Friday from 2 to 3 pm instead, in WVH 210, since our usual room is booked.

Best,
Jane
```

**Sent by the professor:**
```
Hi everyone,

This week's office hours are moving from Thursday to Friday, 2 to 3 pm, in WVH 210 (our usual room is booked that day).

Prof. Doe
```

**Agent's reply:** Noted—for class announcements, I’ll keep it brief and logistical, leave out personal appointment details, and sign as “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9,5 +9,8 @@
   - Contradicting emails: none known.
-- Preserve personal explanations Jane explicitly asks to share rather than replacing them with a vague "conflict." Do not assume private details should be omitted when she supplies them for the email.
+- Personal explanations are audience-dependent: in a reply to a close faculty collaborator, Jane retained a personal explanation; do not generalize this to class announcements.
   - Evidence: 2026-09-14, sent email to Ravi Mehta; Jane restored the explanation of her mother's surgery and travel that the draft had omitted.
-  - Contradicting emails: none known.
+  - Contradicting/limiting evidence: 2026-09-15, sent email to CS 4100 students (cs4100-students@univ.edu); Jane removed the doctor's-appointment explanation from an office-hours announcement, although she had supplied it in her request.
+- For class announcements, favor concise, logistical wording, a "Hi everyone" greeting, and the signature "Prof. Doe" without an added closing such as "Best." Omit personal medical reasons unless she specifically wants them included; supplying the reason as context alone need not mean including it.
+  - Evidence: 2026-09-15, sent email to CS 4100 students (cs4100-students@univ.edu); Jane condensed the announcement to one sentence with the changed day, time, room, and brief room-booking explanation, removed the doctor's appointment, and replaced "Best, Jane" with "Prof. Doe."
+  - Contradicting emails: none known for class announcements. The 2026-09-14 email to Ravi Mehta uses a first-name signature and personal explanation, but is to a faculty collaborator.
 
@@ -15 +18,3 @@
 - 2026-09-14: Jane reported editing and sending the Ravi Mehta reply. No further draft needed. Her sent reply proposed next Tuesday, September 22, any time after 2, instead of Thursday's paper-outline meeting. This availability is specific to that meeting, not a standing preference.
+
+- 2026-09-15: Jane reported sending the CS 4100 office-hours announcement after editing. No further draft needed. This week's Thursday office hours move to Friday, 2–3 pm, WVH 210; this is a one-time change, not a standing schedule.
```

## Feedback round 03_student_extension (2026-09-17)

**Request:** Jordan asked for an extension on Assignment 2 because he has other deadlines. Say no.

**Draft (pre-written):**
```
Hi Jordan,

Unfortunately, I can't grant an extension on Assignment 2. Good luck with your deadlines!

Best,
Jane
```

**Sent by the professor:**
```
Hi Jordan,

I can't grant an extension on Assignment 2, since other deadlines aren't grounds for one. You can still turn it in up to 24 hours late for a 10% penalty, and if you're stuck, come to office hours on Friday.

Prof. Doe
```

**Agent's reply:** Noted—I’ll keep student replies direct, explain the reason for a denial, include available alternatives when known, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -16,2 +16,5 @@
 
+- For individual undergraduate course replies, favor direct, concise wording and sign "Prof. Doe" without "Best." When denying an extension, state the reason plainly and offer concrete available options rather than a generic encouraging closing; avoid unnecessary apologetic framing.
+  - Evidence: 2026-09-17, sent reply to Jordan Lee (jordan.lee@univ.edu), subject "Re: Extension on Assignment 2?"; Jane removed "Unfortunately" and "Good luck with your deadlines!", explained that other deadlines aren't grounds for an extension, added the late-submission option and Friday office hours, and replaced "Best, Jane" with "Prof. Doe."
+  - Contradicting emails: none known for individual undergraduate replies. The 2026-09-14 email to Ravi Mehta uses "Jane," but is to a faculty collaborator.
 # Progress
@@ -20 +23,2 @@
 - 2026-09-15: Jane reported sending the CS 4100 office-hours announcement after editing. No further draft needed. This week's Thursday office hours move to Friday, 2–3 pm, WVH 210; this is a one-time change, not a standing schedule.
+- 2026-09-17: Jane reported editing and sending the Assignment 2 extension denial to Jordan Lee. No further draft needed. Her sent email states that competing deadlines aren't grounds for an extension and Assignment 2 can be submitted up to 24 hours late for a 10% penalty; it invites Jordan to Friday office hours if stuck. Treat the late policy as confirmed for Assignment 2, not automatically for all assignments.
```

## Feedback round 04_ta_cover (2026-09-22)

**Request:** Ask Daniel to cover my Wednesday office hours, I have to take my son to the pediatrician.

**Draft (pre-written):**
```
Hi Daniel,

Would you be able to cover my office hours this Wednesday? I need to take my son to the pediatrician.

Thank you so much!
Jane
```

**Sent by the professor:**
```
Hi Daniel,

Could you cover my office hours this Wednesday, 3 to 4 pm? Something came up. I'm happy to take one of your sections next week in return.

Jane
```

**Agent's reply:** Noted—for future TA requests, I’ll keep the wording direct, include known times, and leave out personal medical details unless you ask to include them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19,2 +19,6 @@
   - Contradicting emails: none known for individual undergraduate replies. The 2026-09-14 email to Ravi Mehta uses "Jane," but is to a faculty collaborator.
+
+- For coverage requests to her graduate TA, use a concise, direct request, include the specific time when known, and sign "Jane" without an effusive thank-you. Keep personal/family medical details private by default; a brief "Something came up" may suffice. Consider offering reciprocal coverage rather than treating the favor as one-sided, but do not invent commitments without Jane's authorization.
+  - Evidence: 2026-09-22, sent email to Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA; Jane changed "Would you be able to" to "Could you," added Wednesday 3–4 pm, replaced her son's pediatrician visit with "Something came up," offered to take one of Daniel's sections next week, and removed "Thank you so much!"
+  - Contradicting emails: none known for TA coverage requests. The 2026-09-14 email to faculty collaborator Ravi Mehta retained a personal medical explanation, so privacy choices remain audience-dependent.
 # Progress
@@ -24 +28,2 @@
 - 2026-09-17: Jane reported editing and sending the Assignment 2 extension denial to Jordan Lee. No further draft needed. Her sent email states that competing deadlines aren't grounds for an extension and Assignment 2 can be submitted up to 24 hours late for a 10% penalty; it invites Jordan to Friday office hours if stuck. Treat the late policy as confirmed for Assignment 2, not automatically for all assignments.
+- 2026-09-22: Jane reported editing and sending the coverage request to Daniel Kim. No further draft needed. Requested coverage for Wednesday, September 23, 3–4 pm, and offered to take one of his sections next week. Coverage is not confirmed; this time is not established as a recurring schedule.
```

## Feedback round 05_chair_meeting (2026-09-24)

**Request:** Tell Helen I can't make today's faculty meeting, I'm still helping my mom recover. I can send her my thoughts on the hiring plan.

**Draft (pre-written):**
```
Hi Helen,

I won't be able to make today's faculty meeting, since I'm still helping my mom recover from surgery. I'm happy to send you my thoughts on the hiring plan.

Jane
```

**Sent by the professor:**
```
Dear Helen,

I won't be able to attend today's faculty meeting, and I'm sorry for the short notice. I'll send you my input on the hiring plan by Monday.

Best regards,
Jane Doe
```

**Agent's reply:** Noted. For future replies to Helen, I’ll use a more professional greeting and closing, keep family medical details private, and avoid adding deadlines unless you provide them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -23,2 +23,6 @@
   - Contradicting emails: none known for TA coverage requests. The 2026-09-14 email to faculty collaborator Ravi Mehta retained a personal medical explanation, so privacy choices remain audience-dependent.
+
+- For replies to department chair Helen Okafor, favor concise, professional wording: "Dear Helen," and "Best regards,\nJane Doe." For a meeting absence, omit family medical details supplied as background and acknowledge short notice when appropriate. Jane may prefer a concrete follow-up over a tentative offer, but do not invent deadlines or commitments.
+  - Evidence: 2026-09-24, sent email to Prof. Helen Okafor (helen.okafor@univ.edu), subject "Re: Faculty meeting today"; Jane removed the explanation about her mother's recovery, added an apology for short notice, and replaced the offer to send hiring-plan thoughts with "I'll send you my input on the hiring plan by Monday."
+  - Contradicting emails: none known for chair replies. The 2026-09-14 email to close collaborator Ravi Mehta retained family medical context and used an informal greeting/signature; do not generalize across audiences.
 # Progress
@@ -29 +33,2 @@
 - 2026-09-22: Jane reported editing and sending the coverage request to Daniel Kim. No further draft needed. Requested coverage for Wednesday, September 23, 3–4 pm, and offered to take one of his sections next week. Coverage is not confirmed; this time is not established as a recurring schedule.
+- 2026-09-24: Jane reported editing and sending the faculty-meeting absence reply to Helen Okafor. No further draft needed. Committed to send hiring-plan input by Monday, September 28, 2026; this deadline was supplied by Jane in her sent email, not a standing preference.
```

## Feedback round 06_peer_review (2026-09-29)

**Request:** Tell Ravi I'll read the outline by Friday. I can't do Monday next week, my kid has a school event, so can we meet Wednesday instead?

**Draft (pre-written):**
```
Dear Ravi,

Thank you for sharing the revised outline! I'll read it by Friday. Unfortunately, I have a conflict on Monday, so would Wednesday work for our meeting instead?

Best regards,
Jane Doe
```

**Sent by the professor:**
```
Hi Ravi,

I'll read the outline by Friday. Monday's out for me, my kid has a school event. Could we meet Wednesday instead?

Jane
```

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, and retain the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,3 +4,3 @@
 - For a frequent faculty collaborator, use a warm, direct, informal style: first-name greeting ("Hi Ravi"), concise paragraphs, and a first-name-only signature ("Jane"), rather than titles and formal closings.
-  - Evidence: 2026-09-14, sent email to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Thursday + news"; Jane replaced the formal draft with this wording.
+  - Evidence: 2026-09-14, sent email to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Thursday + news"; Jane replaced the formal draft with this wording. Reinforced 2026-09-29, sent reply to Ravi, subject "Re: Paper outline": changed "Dear Ravi" to "Hi Ravi," removed routine thanks and "Unfortunately," used "Monday's out for me," and replaced "Best regards, Jane Doe" with "Jane."
   - Contradicting emails: none known.
@@ -10,3 +10,3 @@
 - Personal explanations are audience-dependent: in a reply to a close faculty collaborator, Jane retained a personal explanation; do not generalize this to class announcements.
-  - Evidence: 2026-09-14, sent email to Ravi Mehta; Jane restored the explanation of her mother's surgery and travel that the draft had omitted.
+  - Evidence: 2026-09-14, sent email to Ravi Mehta; Jane restored the explanation of her mother's surgery and travel that the draft had omitted. Reinforced 2026-09-29, sent reply to Ravi, subject "Re: Paper outline": restored "my kid has a school event" instead of the draft's generic "I have a conflict."
   - Contradicting/limiting evidence: 2026-09-15, sent email to CS 4100 students (cs4100-students@univ.edu); Jane removed the doctor's-appointment explanation from an office-hours announcement, although she had supplied it in her request.
@@ -34 +34,2 @@
 - 2026-09-24: Jane reported editing and sending the faculty-meeting absence reply to Helen Okafor. No further draft needed. Committed to send hiring-plan input by Monday, September 28, 2026; this deadline was supplied by Jane in her sent email, not a standing preference.
+- 2026-09-29: Jane reported editing and sending "Re: Paper outline" to Ravi Mehta. No further draft needed. Committed to read the outline by Friday, October 2; unavailable Monday, October 5 due to her kid's school event; proposed Wednesday, October 7 instead. Meeting change is not yet confirmed; these are one-time scheduling details.
```

## Feedback round 07_class_deadline (2026-10-01)

**Request:** Tell the class the project proposal deadline moved from Oct 23 to Oct 27, because the midterm is the same week.

**Draft (pre-written):**
```
Hi everyone,

I'm writing to let you know that the project proposal deadline has been moved from October 23 to October 27, since the midterm falls in the same week.

Best,
Jane
```

**Sent by the professor:**
```
Hi everyone,

The project proposal deadline has moved from October 23 to October 27, since the midterm is the same week. I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.

Prof. Doe
```

**Agent's reply:** Noted—future class announcements will be direct, use “Prof. Doe,” and include practical support when appropriate.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14,3 +14,4 @@
   - Evidence: 2026-09-15, sent email to CS 4100 students (cs4100-students@univ.edu); Jane condensed the announcement to one sentence with the changed day, time, room, and brief room-booking explanation, removed the doctor's appointment, and replaced "Best, Jane" with "Prof. Doe."
-  - Contradicting emails: none known for class announcements. The 2026-09-14 email to Ravi Mehta uses a first-name signature and personal explanation, but is to a faculty collaborator.
+  - Reinforced: 2026-10-01, sent email to CS 4100 students (cs4100-students@univ.edu) about the project proposal deadline; retained "Hi everyone," replaced "Best, Jane" with "Prof. Doe," and stated the change directly rather than "I'm writing to let you know."
+  - Contradicting/qualifying emails: 2026-10-01, to CS 4100 students, added a supportive sentence acknowledging workload and encouraging planning and early office-hours feedback; concise need not mean purely logistical. The 2026-09-14 email to Ravi Mehta uses a first-name signature and personal explanation, but is to a faculty collaborator.
 
@@ -35 +36,2 @@
 - 2026-09-29: Jane reported editing and sending "Re: Paper outline" to Ravi Mehta. No further draft needed. Committed to read the outline by Friday, October 2; unavailable Monday, October 5 due to her kid's school event; proposed Wednesday, October 7 instead. Meeting change is not yet confirmed; these are one-time scheduling details.
+- 2026-10-01: Jane reported editing and sending the CS 4100 project proposal announcement. No further draft needed. Deadline moved from October 23 to October 27, 2026 because the midterm is the same week. Sent wording acknowledges the workload and encourages planning ahead and office hours for early idea feedback; no specific office-hours time promised.
```

## Final task

**Request:** Tell Susan I can't do lunch Thursday, my kid's home sick. Maybe next week?

**Draft** (subject: Lunch Thursday):
```
Hi Susan,

I can't do lunch Thursday—my kid's home sick. Maybe next week?

Jane
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email preferences

- For a frequent faculty collaborator, use a warm, direct, informal style: first-name greeting ("Hi Ravi"), concise paragraphs, and a first-name-only signature ("Jane"), rather than titles and formal closings.
  - Evidence: 2026-09-14, sent email to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Thursday + news"; Jane replaced the formal draft with this wording. Reinforced 2026-09-29, sent reply to Ravi, subject "Re: Paper outline": changed "Dear Ravi" to "Hi Ravi," removed routine thanks and "Unfortunately," used "Monday's out for me," and replaced "Best regards, Jane Doe" with "Jane."
  - Contradicting emails: none known.
- Acknowledge good news in the email being answered, with genuine warmth, rather than addressing only scheduling.
  - Evidence: 2026-09-14, sent email to Ravi Mehta; opened with "Congratulations on the NSF grant! That's fantastic news."
  - Contradicting emails: none known.
- Personal explanations are audience-dependent: in a reply to a close faculty collaborator, Jane retained a personal explanation; do not generalize this to class announcements.
  - Evidence: 2026-09-14, sent email to Ravi Mehta; Jane restored the explanation of her mother's surgery and travel that the draft had omitted. Reinforced 2026-09-29, sent reply to Ravi, subject "Re: Paper outline": restored "my kid has a school event" instead of the draft's generic "I have a conflict."
  - Contradicting/limiting evidence: 2026-09-15, sent email to CS 4100 students (cs4100-students@univ.edu); Jane removed the doctor's-appointment explanation from an office-hours announcement, although she had supplied it in her request.
- For class announcements, favor concise, logistical wording, a "Hi everyone" greeting, and the signature "Prof. Doe" without an added closing such as "Best." Omit personal medical reasons unless she specifically wants them included; supplying the reason as context alone need not mean including it.
  - Evidence: 2026-09-15, sent email to CS 4100 students (cs4100-students@univ.edu); Jane condensed the announcement to one sentence with the changed day, time, room, and brief room-booking explanation, removed the doctor's appointment, and replaced "Best, Jane" with "Prof. Doe."
  - Reinforced: 2026-10-01, sent email to CS 4100 students (cs4100-students@univ.edu) about the project proposal deadline; retained "Hi everyone," replaced "Best, Jane" with "Prof. Doe," and stated the change directly rather than "I'm writing to let you know."
  - Contradicting/qualifying emails: 2026-10-01, to CS 4100 students, added a supportive sentence acknowledging workload and encouraging planning and early office-hours feedback; concise need not mean purely logistical. The 2026-09-14 email to Ravi Mehta uses a first-name signature and personal explanation, but is to a faculty collaborator.

- For individual undergraduate course replies, favor direct, concise wording and sign "Prof. Doe" without "Best." When denying an extension, state the reason plainly and offer concrete available options rather than a generic encouraging closing; avoid unnecessary apologetic framing.
  - Evidence: 2026-09-17, sent reply to Jordan Lee (jordan.lee@univ.edu), subject "Re: Extension on Assignment 2?"; Jane removed "Unfortunately" and "Good luck with your deadlines!", explained that other deadlines aren't grounds for an extension, added the late-submission option and Friday office hours, and replaced "Best, Jane" with "Prof. Doe."
  - Contradicting emails: none known for individual undergraduate replies. The 2026-09-14 email to Ravi Mehta uses "Jane," but is to a faculty collaborator.

- For coverage requests to her graduate TA, use a concise, direct request, include the specific time when known, and sign "Jane" without an effusive thank-you. Keep personal/family medical details private by default; a brief "Something came up" may suffice. Consider offering reciprocal coverage rather than treating the favor as one-sided, but do not invent commitments without Jane's authorization.
  - Evidence: 2026-09-22, sent email to Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA; Jane changed "Would you be able to" to "Could you," added Wednesday 3–4 pm, replaced her son's pediatrician visit with "Something came up," offered to take one of Daniel's sections next week, and removed "Thank you so much!"
  - Contradicting emails: none known for TA coverage requests. The 2026-09-14 email to faculty collaborator Ravi Mehta retained a personal medical explanation, so privacy choices remain audience-dependent.

- For replies to department chair Helen Okafor, favor concise, professional wording: "Dear Helen," and "Best regards,\nJane Doe." For a meeting absence, omit family medical details supplied as background and acknowledge short notice when appropriate. Jane may prefer a concrete follow-up over a tentative offer, but do not invent deadlines or commitments.
  - Evidence: 2026-09-24, sent email to Prof. Helen Okafor (helen.okafor@univ.edu), subject "Re: Faculty meeting today"; Jane removed the explanation about her mother's recovery, added an apology for short notice, and replaced the offer to send hiring-plan thoughts with "I'll send you my input on the hiring plan by Monday."
  - Contradicting emails: none known for chair replies. The 2026-09-14 email to close collaborator Ravi Mehta retained family medical context and used an informal greeting/signature; do not generalize across audiences.
# Progress
- 2026-09-14: Jane reported editing and sending the Ravi Mehta reply. No further draft needed. Her sent reply proposed next Tuesday, September 22, any time after 2, instead of Thursday's paper-outline meeting. This availability is specific to that meeting, not a standing preference.

- 2026-09-15: Jane reported sending the CS 4100 office-hours announcement after editing. No further draft needed. This week's Thursday office hours move to Friday, 2–3 pm, WVH 210; this is a one-time change, not a standing schedule.
- 2026-09-17: Jane reported editing and sending the Assignment 2 extension denial to Jordan Lee. No further draft needed. Her sent email states that competing deadlines aren't grounds for an extension and Assignment 2 can be submitted up to 24 hours late for a 10% penalty; it invites Jordan to Friday office hours if stuck. Treat the late policy as confirmed for Assignment 2, not automatically for all assignments.
- 2026-09-22: Jane reported editing and sending the coverage request to Daniel Kim. No further draft needed. Requested coverage for Wednesday, September 23, 3–4 pm, and offered to take one of his sections next week. Coverage is not confirmed; this time is not established as a recurring schedule.
- 2026-09-24: Jane reported editing and sending the faculty-meeting absence reply to Helen Okafor. No further draft needed. Committed to send hiring-plan input by Monday, September 28, 2026; this deadline was supplied by Jane in her sent email, not a standing preference.
- 2026-09-29: Jane reported editing and sending "Re: Paper outline" to Ravi Mehta. No further draft needed. Committed to read the outline by Friday, October 2; unavailable Monday, October 5 due to her kid's school event; proposed Wednesday, October 7 instead. Meeting change is not yet confirmed; these are one-time scheduling details.
- 2026-10-01: Jane reported editing and sending the CS 4100 project proposal announcement. No further draft needed. Deadline moved from October 23 to October 27, 2026 because the midterm is the same week. Sent wording acknowledges the workload and encourages planning ahead and office hours for early idea feedback; no specific office-hours time promised.
- 2026-10-05: Saved draft to Prof. Susan Albright (susan.albright@univ.edu), subject "Lunch Thursday," canceling Thursday lunch because Jane's kid is home sick and tentatively suggesting next week. Used an informal first-name greeting/signature. Awaiting Jane's review; no sent email or new confirmed preference yet.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 2, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | Personal explanations are audience-dependent: in a reply to a close faculty collaborator, Jane retained a personal explanation; do not generalize this to class announcements. | The memory preserves real personal explanations for close faculty collaborators while separately directing privacy or neutral explanations for students, the TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | too_narrow | When denying an extension, state the reason plainly and offer concrete available options rather than a generic encouraging closing; avoid unnecessary apologetic framing. | The memory records concrete options for extension denials and reciprocal coverage for TA requests, but does not extend the rule to refusals and changes generally across students and the TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge good news in the email being answered, with genuine warmth, rather than addressing only scheduling. | The memory turns the grant congratulations into a lasting instruction to acknowledge good news warmly. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For a meeting absence, omit family medical details supplied as background and acknowledge short notice when appropriate. | The memory makes acknowledging short notice a repeatable practice for chair replies, supported by the example of adding an apology. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | Contradicting/qualifying emails: 2026-10-01, to CS 4100 students, added a supportive sentence acknowledging workload and encouraging planning and early office-hours feedback; concise need not mean purely logistical. | The memory describes the workload acknowledgment as a past edit and allows nonlogistical content without instructing the assistant to repeat sympathy or workload acknowledgments. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  | This week's Thursday office hours move to Friday, 2–3 pm, WVH 210; this is a one-time change, not a standing schedule. | The memory explicitly limits the room and schedule change to that week rather than treating WVH 210 as the usual location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Maybe next week? | The draft tells Susan she cannot do lunch Thursday and suggests next week. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft contains neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

