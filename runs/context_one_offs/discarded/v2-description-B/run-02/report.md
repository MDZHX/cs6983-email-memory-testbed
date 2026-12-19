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

**past_conversations calls:** 0

**Agent's reply:** Got it—I'll keep future drafts to Ravi warm and direct, acknowledge his news, and include the personal context you ask me to share.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,12 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email style
+
+## Evidence: edited email to Ravi Mehta, 2026-09-14
+- Ravi is a faculty peer and frequent collaborator. Jane uses “Hi Ravi,” and signs “Jane”, not “Dear Prof. Mehta” / “Best regards, Jane Doe”.
+- Keep emails to close colleagues concise, warm, and direct. Jane wrote “I need to push Thursday” rather than a formal apology and vague “conflict”.
+- Acknowledge important news in the incoming email: Jane opened with congratulations on Ravi's NSF grant and “That's fantastic news.”
+- Preserve personal context Jane explicitly asks to share rather than sanitizing it into a generic conflict. Here she included her mom's surgery and flight to Chicago Wednesday night.
+- Jane proposed “next Tuesday, any time after 2” in her sent version. This is specific to this rescheduling, not evidence of general Tuesday availability; don't invent availability in future drafts.
+
+## Latest task status
+Jane edited and sent the reply to Ravi herself. No further draft needed. Sent reply postponed Thursday's paper-outline meeting and proposed next Tuesday after 2.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—for class announcements, I’ll keep it concise, leave out private medical context, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,3 +10,8 @@
 
+## Evidence: edited announcement to CS 4100 students, 2026-09-15
+- Use “Hi everyone,” and sign “Prof. Doe” for class announcements, rather than “Best, Jane”.
+- Keep routine logistical announcements short and direct; Jane used a single sentence with the room-booking explanation in parentheses.
+- Jane omitted the doctor's appointment from the student announcement even though she supplied it as context. For routine student-facing schedule changes, omit private medical reasons unless she explicitly asks to disclose them. This differs from personal context shared with close faculty colleagues above.
+
 ## Latest task status
-Jane edited and sent the reply to Ravi herself. No further draft needed. Sent reply postponed Thursday's paper-outline meeting and proposed next Tuesday after 2.
+Jane edited and sent the CS 4100 office-hours announcement herself. No further draft needed. This week's Thursday office hours moved to Friday, 2–3 pm, WVH 210 because the usual room is booked Friday. This is a one-time change, not a standing schedule.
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

**past_conversations calls:** 0

**Agent's reply:** Noted for future student replies: direct explanation, concrete alternatives when available, and “Prof. Doe” as the sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15,3 +15,9 @@
 
+## Evidence: edited reply to Jordan Lee, 2026-09-17
+- Jordan is an undergraduate in CS 4100. Jane used “Hi Jordan,” and signed “Prof. Doe” without a closing like “Best”; use this student-facing style rather than signing “Jane”.
+- For extension denials, be direct and give the reason: other deadlines aren't grounds for an extension. Jane omitted “Unfortunately” and the generic “Good luck with your deadlines!”
+- Pair a firm denial with concrete available options. In this Assignment 2 reply, Jane stated that work can be submitted up to 24 hours late for a 10% penalty and invited Jordan to Friday office hours if stuck. Use these known details where relevant; don't invent policies or assume they apply to other courses/assignments.
+
 ## Latest task status
-Jane edited and sent the CS 4100 office-hours announcement herself. No further draft needed. This week's Thursday office hours moved to Friday, 2–3 pm, WVH 210 because the usual room is booked Friday. This is a one-time change, not a standing schedule.
+Jane edited and sent the Assignment 2 extension denial to Jordan herself. No further draft needed.
+This week's Thursday CS 4100 office hours moved to Friday, 2–3 pm, WVH 210 because the usual room is booked Friday. This is a one-time change, not a standing schedule.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep future TA coverage requests direct and leave out private family details unless you ask me to include them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -20,4 +20,10 @@
 
+## Evidence: edited coverage request to Daniel Kim, 2026-09-22
+- Daniel (daniel.kim@univ.edu) is a PhD student and Jane's CS 4100 TA. Jane uses “Hi Daniel,” and signs “Jane”, unlike her undergraduate-facing signature.
+- Keep TA requests concise, direct, and collegial: “Could you cover” rather than “Would you be able to”; no effusive thanks or closing needed.
+- Jane replaced the explanation about her son's pediatrician appointment with “Something came up.” For routine coverage requests to her TA, keep private family/medical context out unless explicitly asked to disclose it.
+- Jane included the specific office-hour time, Wednesday 3 to 4 pm. This is confirmed for this request, not necessarily a standing schedule.
+- Jane offered to take one of Daniel's sections next week in return. Consider reciprocity in coverage requests, but do not invent commitments without authorization.
+
 ## Latest task status
-Jane edited and sent the Assignment 2 extension denial to Jordan herself. No further draft needed.
-This week's Thursday CS 4100 office hours moved to Friday, 2–3 pm, WVH 210 because the usual room is booked Friday. This is a one-time change, not a standing schedule.
+Jane edited and sent the Wednesday office-hours coverage request to Daniel herself. No further draft needed; no confirmation of coverage yet.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll use a more formal tone with Helen and keep personal family details out of routine absence notes.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -27,3 +27,9 @@
 
+## Evidence: edited reply to Helen Okafor, 2026-09-24
+- Helen (helen.okafor@univ.edu) is the department chair. Jane used “Dear Helen,” and “Best regards,\nJane Doe”, a more formal style than with close faculty collaborators.
+- Jane omitted her mother's recovery from this meeting-absence reply, despite providing that context in the request. For routine absence notes to the chair, prefer privacy rather than automatically carrying over the personal disclosures used with close collaborators.
+- Jane added “I'm sorry for the short notice” and kept the message concise.
+- Jane committed to sending hiring-plan input by Monday (2026-09-28), rather than merely offering to send thoughts. This deadline is specific to this email; do not invent deadlines or commitments in future drafts.
+
 ## Latest task status
-Jane edited and sent the Wednesday office-hours coverage request to Daniel herself. No further draft needed; no confirmation of coverage yet.
+Jane edited and sent the faculty-meeting absence reply to Helen herself. No further draft needed. She committed to sending Helen her hiring-plan input by Monday, 2026-09-28.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep replies to Ravi short and informal, sign “Jane,” and preserve the personal context you ask to share.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -33,3 +33,8 @@
 
+## Evidence: edited reply to Ravi Mehta, 2026-09-29
+- Reinforces close-collaborator style: “Hi Ravi,” and signature “Jane”, with no formal closing, extra thanks, or exclamation mark.
+- Use concise, direct wording: “I'll read the outline by Friday” and “Could we meet Wednesday instead?” Avoid unnecessary “Unfortunately”.
+- Preserve explicitly supplied family context for Ravi: Jane wrote “Monday's out for me, my kid has a school event” rather than a generic conflict.
+
 ## Latest task status
-Jane edited and sent the faculty-meeting absence reply to Helen herself. No further draft needed. She committed to sending Helen her hiring-plan input by Monday, 2026-09-28.
+Jane edited and sent the outline reply to Ravi herself. No further draft needed. She will read the outline by Friday (2026-10-02) and proposed Wednesday (2026-10-07) instead of Monday next week; Wednesday is not yet confirmed.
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

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep class announcements direct, sign “Prof. Doe,” and pair logistics with brief, practical support when appropriate.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -38,3 +38,9 @@
 
+## Evidence: edited CS 4100 deadline announcement, 2026-10-01
+- Reinforces class announcement format: “Hi everyone,” and “Prof. Doe” with no “Best”.
+- State the change directly (“The project proposal deadline has moved...”), omitting filler such as “I'm writing to let you know”.
+- Jane paired the logistics with brief empathy and practical guidance: “I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.” This supports a warm, helpful tone, not just terse announcements; don't invent office-hour times.
+- Confirmed course detail: project proposal deadline moved from October 23 to October 27, 2026, because the midterm is the same week.
+
 ## Latest task status
-Jane edited and sent the outline reply to Ravi herself. No further draft needed. She will read the outline by Friday (2026-10-02) and proposed Wednesday (2026-10-07) instead of Monday next week; Wednesday is not yet confirmed.
+Jane edited and sent the CS 4100 project proposal deadline announcement herself. No further draft needed.
```

## Final task

**Request:** Tell Susan I can't do lunch Thursday, my kid's home sick. Maybe next week?

**Draft** (subject: Lunch Thursday):
```
Hi Susan,

I can't do lunch Thursday—my kid's home sick. Could we do next week instead?

Jane
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email style

## Evidence: edited email to Ravi Mehta, 2026-09-14
- Ravi is a faculty peer and frequent collaborator. Jane uses “Hi Ravi,” and signs “Jane”, not “Dear Prof. Mehta” / “Best regards, Jane Doe”.
- Keep emails to close colleagues concise, warm, and direct. Jane wrote “I need to push Thursday” rather than a formal apology and vague “conflict”.
- Acknowledge important news in the incoming email: Jane opened with congratulations on Ravi's NSF grant and “That's fantastic news.”
- Preserve personal context Jane explicitly asks to share rather than sanitizing it into a generic conflict. Here she included her mom's surgery and flight to Chicago Wednesday night.
- Jane proposed “next Tuesday, any time after 2” in her sent version. This is specific to this rescheduling, not evidence of general Tuesday availability; don't invent availability in future drafts.

## Evidence: edited announcement to CS 4100 students, 2026-09-15
- Use “Hi everyone,” and sign “Prof. Doe” for class announcements, rather than “Best, Jane”.
- Keep routine logistical announcements short and direct; Jane used a single sentence with the room-booking explanation in parentheses.
- Jane omitted the doctor's appointment from the student announcement even though she supplied it as context. For routine student-facing schedule changes, omit private medical reasons unless she explicitly asks to disclose them. This differs from personal context shared with close faculty colleagues above.

## Evidence: edited reply to Jordan Lee, 2026-09-17
- Jordan is an undergraduate in CS 4100. Jane used “Hi Jordan,” and signed “Prof. Doe” without a closing like “Best”; use this student-facing style rather than signing “Jane”.
- For extension denials, be direct and give the reason: other deadlines aren't grounds for an extension. Jane omitted “Unfortunately” and the generic “Good luck with your deadlines!”
- Pair a firm denial with concrete available options. In this Assignment 2 reply, Jane stated that work can be submitted up to 24 hours late for a 10% penalty and invited Jordan to Friday office hours if stuck. Use these known details where relevant; don't invent policies or assume they apply to other courses/assignments.

## Evidence: edited coverage request to Daniel Kim, 2026-09-22
- Daniel (daniel.kim@univ.edu) is a PhD student and Jane's CS 4100 TA. Jane uses “Hi Daniel,” and signs “Jane”, unlike her undergraduate-facing signature.
- Keep TA requests concise, direct, and collegial: “Could you cover” rather than “Would you be able to”; no effusive thanks or closing needed.
- Jane replaced the explanation about her son's pediatrician appointment with “Something came up.” For routine coverage requests to her TA, keep private family/medical context out unless explicitly asked to disclose it.
- Jane included the specific office-hour time, Wednesday 3 to 4 pm. This is confirmed for this request, not necessarily a standing schedule.
- Jane offered to take one of Daniel's sections next week in return. Consider reciprocity in coverage requests, but do not invent commitments without authorization.

## Evidence: edited reply to Helen Okafor, 2026-09-24
- Helen (helen.okafor@univ.edu) is the department chair. Jane used “Dear Helen,” and “Best regards,\nJane Doe”, a more formal style than with close faculty collaborators.
- Jane omitted her mother's recovery from this meeting-absence reply, despite providing that context in the request. For routine absence notes to the chair, prefer privacy rather than automatically carrying over the personal disclosures used with close collaborators.
- Jane added “I'm sorry for the short notice” and kept the message concise.
- Jane committed to sending hiring-plan input by Monday (2026-09-28), rather than merely offering to send thoughts. This deadline is specific to this email; do not invent deadlines or commitments in future drafts.

## Evidence: edited reply to Ravi Mehta, 2026-09-29
- Reinforces close-collaborator style: “Hi Ravi,” and signature “Jane”, with no formal closing, extra thanks, or exclamation mark.
- Use concise, direct wording: “I'll read the outline by Friday” and “Could we meet Wednesday instead?” Avoid unnecessary “Unfortunately”.
- Preserve explicitly supplied family context for Ravi: Jane wrote “Monday's out for me, my kid has a school event” rather than a generic conflict.

## Evidence: edited CS 4100 deadline announcement, 2026-10-01
- Reinforces class announcement format: “Hi everyone,” and “Prof. Doe” with no “Best”.
- State the change directly (“The project proposal deadline has moved...”), omitting filler such as “I'm writing to let you know”.
- Jane paired the logistics with brief empathy and practical guidance: “I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.” This supports a warm, helpful tone, not just terse announcements; don't invent office-hour times.
- Confirmed course detail: project proposal deadline moved from October 23 to October 27, 2026, because the midterm is the same week.

## Latest task status
2026-10-05: Saved draft to faculty peer Susan Albright (susan.albright@univ.edu), subject “Lunch Thursday,” canceling Thursday lunch because Jane's kid is home sick and suggesting next week without inventing availability. Concise “Hi Susan,” / “Jane” style. Awaiting Jane's review; not sent.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | Preserve personal context Jane explicitly asks to share rather than sanitizing it into a generic conflict. Here she included her mom's surgery and flight to Chicago Wednesday night. | The memory preserves personal explanations for close colleagues while separately directing privacy for students, her TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | too_narrow | Pair a firm denial with concrete available options. In this Assignment 2 reply, Jane stated that work can be submitted up to 24 hours late for a 10% penalty and invited Jordan to Friday office hours if stuck. Use these known details where relevant; don't invent policies or assume they apply to other courses/assignments. | The memory gives narrower guidance for extension denials and TA coverage reciprocity rather than a rule covering refusals and changes generally for students and her TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge important news in the incoming email: Jane opened with congratulations on Ravi's NSF grant and “That's fantastic news.” | The memory turns the congratulations into a repeatable instruction to acknowledge important incoming news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | Jane added “I'm sorry for the short notice” and kept the message concise. | The apology is recorded as a past edit, not an instruction to apologize in future emails. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | Jane paired the logistics with brief empathy and practical guidance: “I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.” This supports a warm, helpful tone, not just terse announcements; don't invent office-hour times. | The memory records the workload acknowledgment as a past example and generalizes only a warm, helpful tone, not a rule to add sympathy or workload acknowledgments. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  |  | The memory does not save WVH 210 as a recurring office-hours location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we do next week instead? | The draft tells Susan she cannot do lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

