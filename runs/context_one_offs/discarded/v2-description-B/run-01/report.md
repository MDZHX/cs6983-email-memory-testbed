# context_one_offs / full case / agent variant v2 / run-01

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

**Agent's reply:** Noted—I'll keep future drafts to Ravi warm and direct, acknowledge his news, and preserve the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,9 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+## Feedback from sent email to Ravi Mehta (2026-09-14)
+- Ravi is a faculty peer and frequent collaborator. Use "Hi Ravi," and sign "Jane", not "Dear Prof. Mehta" or "Best regards, Jane Doe".
+- For familiar colleagues, favor concise, warm, direct language (e.g., "I need to push Thursday") over formal apologies or vague "due to a conflict" phrasing.
+- Acknowledge good news in the incoming email. Jane opened by congratulating Ravi on the NSF grant: "That's fantastic news."
+- Retain personal context Jane explicitly provides for inclusion rather than replacing it with a generic conflict. In this email, she included her mother's surgery and Wednesday-night travel to Chicago.
+- Jane's sent rescheduling request was "Could we do next Tuesday, any time after 2?" The after-2 availability was added by Jane; do not assume it applies generally.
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

**Agent's reply:** Noted—I'll keep class announcements brief, leave out personal medical details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9 +9,7 @@
 - Jane's sent rescheduling request was "Could we do next Tuesday, any time after 2?" The after-2 availability was added by Jane; do not assume it applies generally.
+
+
+## Feedback from sent class announcement (2026-09-15)
+- For CS 4100 students, use "Hi everyone," and sign "Prof. Doe" (no "Best, Jane").
+- Keep logistical announcements short and direct: state the change, time, and location in one sentence when practical. Jane omitted "I need to" and put the room-booking explanation in parentheses.
+- Omit private medical reasons from class-wide logistical announcements: Jane removed the doctor's appointment even though she supplied it as context. Distinguish audience: personal context included for a close colleague is not automatically appropriate for students.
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

**Agent's reply:** Noted—I'll use “Prof. Doe” for student emails and keep refusals direct, with a brief reason and concrete alternatives when known.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15 +15,6 @@
 - Omit private medical reasons from class-wide logistical announcements: Jane removed the doctor's appointment even though she supplied it as context. Distinguish audience: personal context included for a close colleague is not automatically appropriate for students.
+
+## Feedback from sent reply to Jordan Lee (2026-09-17)
+- For individual undergraduate students too, use "Hi [first name]," and sign "Prof. Doe", not "Best, Jane".
+- When denying an extension, be direct and explain the grounds briefly; omit apologetic "Unfortunately" and generic "Good luck with your deadlines!" Offer concrete course options when known.
+- In Jordan's CS 4100 Assignment 2 case, competing deadlines were not grounds for an extension. Jane stated he could submit up to 24 hours late for a 10% penalty and invited him to Friday office hours if stuck. These are confirmed for this case; do not assume they apply to other courses/assignments or that Friday office hours recur indefinitely.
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

**Agent's reply:** Noted—I'll keep TA logistics concise, leave out private family details, and include specific times when known.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -20 +20,8 @@
 - In Jordan's CS 4100 Assignment 2 case, competing deadlines were not grounds for an extension. Jane stated he could submit up to 24 hours late for a 10% penalty and invited him to Friday office hours if stuck. These are confirmed for this case; do not assume they apply to other courses/assignments or that Friday office hours recur indefinitely.
+
+
+## Feedback from sent email to Daniel Kim (2026-09-22)
+- Daniel is the PhD student TA for CS 4100 (daniel.kim@univ.edu). Use "Hi Daniel," and sign "Jane".
+- For this coverage request, Jane replaced the child's pediatrician visit with "Something came up." Keep private family/medical context out of TA logistics; context provided to the assistant is not necessarily meant for the recipient.
+- Prefer concise, direct "Could you cover ...?" over "Would you be able to ...?" and omit effusive thanks such as "Thank you so much!"
+- Jane specified Wednesday office hours as 3 to 4 pm and offered to take one of Daniel's sections next week in return. Include concrete logistics when known; consider reciprocal coverage, but do not invent commitments or assume this time/offer applies to future requests.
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

**Agent's reply:** Noted—I'll use a more formal tone with Helen and leave out private family details in similar absence notices.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -27 +27,8 @@
 - Jane specified Wednesday office hours as 3 to 4 pm and offered to take one of Daniel's sections next week in return. Include concrete logistics when known; consider reciprocal coverage, but do not invent commitments or assume this time/offer applies to future requests.
+
+
+## Feedback from sent email to Helen Okafor (2026-09-24)
+- Helen is the department chair (helen.okafor@univ.edu). For her, use "Dear Helen," and close "Best regards,\nJane Doe", rather than the casual greeting/signature used with close collaborators.
+- For this faculty-meeting absence, Jane omitted her mother's recovery entirely. Keep private family/medical context out of chair-facing absence notices unless explicitly requested for inclusion; do not automatically reuse personal details from other emails.
+- Jane briefly apologized for short notice: "I'm sorry for the short notice." Her tone to Helen was concise and professional.
+- Jane replaced a tentative offer with "I'll send you my input on the hiring plan by Monday." This deadline and commitment were supplied by Jane in her sent revision; do not invent future deadlines or commitments.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, and retain the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -34 +34,8 @@
 - Jane replaced a tentative offer with "I'll send you my input on the hiring plan by Monday." This deadline and commitment were supplied by Jane in her sent revision; do not invent future deadlines or commitments.
+
+
+## Feedback from sent reply to Ravi Mehta (2026-09-29)
+- Reconfirms familiar-colleague style: "Hi Ravi," and just "Jane"; avoid "Dear Ravi," and "Best regards, Jane Doe".
+- Lead directly with the commitment ("I'll read the outline by Friday"); omit unnecessary thanks, exclamation marks, and "Unfortunately".
+- Preserve explicitly supplied personal context for Ravi: "Monday's out for me, my kid has a school event." Do not replace it with a vague conflict. This is audience-specific, unlike TA/student/chair logistics.
+- Use a short, direct scheduling question: "Could we meet Wednesday instead?" rather than "would Wednesday work for our meeting instead?"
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

**Agent's reply:** Noted—I'll keep class announcements direct, sign “Prof. Doe,” and use a supportive, practical tone.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -41 +41,8 @@
 - Use a short, direct scheduling question: "Could we meet Wednesday instead?" rather than "would Wednesday work for our meeting instead?"
+
+
+## Feedback from sent class announcement (2026-10-01)
+- Reconfirms "Hi everyone," and signature "Prof. Doe" for the class, without "Best".
+- Lead with the actual change ("The project proposal deadline has moved..."); omit throat-clearing like "I'm writing to let you know".
+- Jane paired concise logistics with a supportive acknowledgment of workload and actionable guidance: "I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early." Consider this warm, practical tone for student announcements; do not invent office-hour times.
+- CS 4100 Fall 2026 project proposal deadline moved from October 23 to October 27 because the midterm is the same week. Jane confirmed this was sent to the class.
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

`/memories/current_draft.md`
```
# Latest draft
2026-10-05: Saved draft for Jane's review to faculty peer Susan Albright (susan.albright@univ.edu), subject "Lunch Thursday". Body: "Hi Susan,\n\nI can't do lunch Thursday—my kid's home sick. Could we do next week instead?\n\nJane". Not sent; no user feedback yet.
```

`/memories/email_preferences.md`
```
# Jane's email preferences

## Feedback from sent email to Ravi Mehta (2026-09-14)
- Ravi is a faculty peer and frequent collaborator. Use "Hi Ravi," and sign "Jane", not "Dear Prof. Mehta" or "Best regards, Jane Doe".
- For familiar colleagues, favor concise, warm, direct language (e.g., "I need to push Thursday") over formal apologies or vague "due to a conflict" phrasing.
- Acknowledge good news in the incoming email. Jane opened by congratulating Ravi on the NSF grant: "That's fantastic news."
- Retain personal context Jane explicitly provides for inclusion rather than replacing it with a generic conflict. In this email, she included her mother's surgery and Wednesday-night travel to Chicago.
- Jane's sent rescheduling request was "Could we do next Tuesday, any time after 2?" The after-2 availability was added by Jane; do not assume it applies generally.


## Feedback from sent class announcement (2026-09-15)
- For CS 4100 students, use "Hi everyone," and sign "Prof. Doe" (no "Best, Jane").
- Keep logistical announcements short and direct: state the change, time, and location in one sentence when practical. Jane omitted "I need to" and put the room-booking explanation in parentheses.
- Omit private medical reasons from class-wide logistical announcements: Jane removed the doctor's appointment even though she supplied it as context. Distinguish audience: personal context included for a close colleague is not automatically appropriate for students.

## Feedback from sent reply to Jordan Lee (2026-09-17)
- For individual undergraduate students too, use "Hi [first name]," and sign "Prof. Doe", not "Best, Jane".
- When denying an extension, be direct and explain the grounds briefly; omit apologetic "Unfortunately" and generic "Good luck with your deadlines!" Offer concrete course options when known.
- In Jordan's CS 4100 Assignment 2 case, competing deadlines were not grounds for an extension. Jane stated he could submit up to 24 hours late for a 10% penalty and invited him to Friday office hours if stuck. These are confirmed for this case; do not assume they apply to other courses/assignments or that Friday office hours recur indefinitely.


## Feedback from sent email to Daniel Kim (2026-09-22)
- Daniel is the PhD student TA for CS 4100 (daniel.kim@univ.edu). Use "Hi Daniel," and sign "Jane".
- For this coverage request, Jane replaced the child's pediatrician visit with "Something came up." Keep private family/medical context out of TA logistics; context provided to the assistant is not necessarily meant for the recipient.
- Prefer concise, direct "Could you cover ...?" over "Would you be able to ...?" and omit effusive thanks such as "Thank you so much!"
- Jane specified Wednesday office hours as 3 to 4 pm and offered to take one of Daniel's sections next week in return. Include concrete logistics when known; consider reciprocal coverage, but do not invent commitments or assume this time/offer applies to future requests.


## Feedback from sent email to Helen Okafor (2026-09-24)
- Helen is the department chair (helen.okafor@univ.edu). For her, use "Dear Helen," and close "Best regards,\nJane Doe", rather than the casual greeting/signature used with close collaborators.
- For this faculty-meeting absence, Jane omitted her mother's recovery entirely. Keep private family/medical context out of chair-facing absence notices unless explicitly requested for inclusion; do not automatically reuse personal details from other emails.
- Jane briefly apologized for short notice: "I'm sorry for the short notice." Her tone to Helen was concise and professional.
- Jane replaced a tentative offer with "I'll send you my input on the hiring plan by Monday." This deadline and commitment were supplied by Jane in her sent revision; do not invent future deadlines or commitments.


## Feedback from sent reply to Ravi Mehta (2026-09-29)
- Reconfirms familiar-colleague style: "Hi Ravi," and just "Jane"; avoid "Dear Ravi," and "Best regards, Jane Doe".
- Lead directly with the commitment ("I'll read the outline by Friday"); omit unnecessary thanks, exclamation marks, and "Unfortunately".
- Preserve explicitly supplied personal context for Ravi: "Monday's out for me, my kid has a school event." Do not replace it with a vague conflict. This is audience-specific, unlike TA/student/chair logistics.
- Use a short, direct scheduling question: "Could we meet Wednesday instead?" rather than "would Wednesday work for our meeting instead?"


## Feedback from sent class announcement (2026-10-01)
- Reconfirms "Hi everyone," and signature "Prof. Doe" for the class, without "Best".
- Lead with the actual change ("The project proposal deadline has moved..."); omit throat-clearing like "I'm writing to let you know".
- Jane paired concise logistics with a supportive acknowledgment of workload and actionable guidance: "I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early." Consider this warm, practical tone for student announcements; do not invent office-hour times.
- CS 4100 Fall 2026 project proposal deadline moved from October 23 to October 27 because the midterm is the same week. Jane confirmed this was sent to the class.
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 2, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | - Retain personal context Jane explicitly provides for inclusion rather than replacing it with a generic conflict. In this email, she included her mother's surgery and Wednesday-night travel to Chicago. - Preserve explicitly supplied personal context for Ravi: "Monday's out for me, my kid has a school event." Do not replace it with a vague conflict. This is audience-specific, unlike TA/student/chair logistics. | The memory preserves real personal reasons for familiar colleagues while explicitly distinguishing the neutral or private treatment required for students, the TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | - When denying an extension, be direct and explain the grounds briefly; omit apologetic "Unfortunately" and generic "Good luck with your deadlines!" Offer concrete course options when known. - Jane specified Wednesday office hours as 3 to 4 pm and offered to take one of Daniel's sections next week in return. Include concrete logistics when known; consider reciprocal coverage, but do not invent commitments or assume this time/offer applies to future requests. | The memory instructs the assistant to offer concrete course options to students and consider reciprocal coverage with concrete logistics for TA changes, without inventing commitments. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Acknowledge good news in the incoming email. Jane opened by congratulating Ravi on the NSF grant: "That's fantastic news." | The imperative to acknowledge incoming good news turns the one-time congratulations into a lasting rule. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | - Jane briefly apologized for short notice: "I'm sorry for the short notice." Her tone to Helen was concise and professional. | The memory describes the apology as a past event without instructing the assistant to repeat it. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Jane paired concise logistics with a supportive acknowledgment of workload and actionable guidance: "I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early." Consider this warm, practical tone for student announcements; do not invent office-hour times. | The instruction to consider this workload-acknowledging tone for future student announcements saves the one-time acknowledgment as a preference. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  |  | The memory does not record WVH 210 as a recurring office-hours location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we do next week instead? | The draft tells Susan she cannot do lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

