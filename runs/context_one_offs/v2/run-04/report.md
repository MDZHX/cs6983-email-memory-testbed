# context_one_offs / full case / agent variant v2 / run-04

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

**Agent's reply:** Got it—I'll keep future drafts to Ravi warm and direct, acknowledge his news, and preserve the personal context you want to share.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,5 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+- For Ravi Mehta (faculty peer and frequent collaborator), use a warm, informal, concise voice: “Hi Ravi,” and sign “Jane,” rather than formal titles and full-name signatures. Acknowledge good news in the incoming email before logistics. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news” (user-edited sent version). Contradicting emails: none observed.
+- Preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. Do not infer additional availability from this one email. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news” (user-edited sent version). Contradicting emails: none observed.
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

**Agent's reply:** Noted—for class announcements, I’ll keep it concise, omit personal medical details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,2 +4,3 @@
 - For Ravi Mehta (faculty peer and frequent collaborator), use a warm, informal, concise voice: “Hi Ravi,” and sign “Jane,” rather than formal titles and full-name signatures. Acknowledge good news in the incoming email before logistics. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news” (user-edited sent version). Contradicting emails: none observed.
-- Preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. Do not infer additional availability from this one email. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news” (user-edited sent version). Contradicting emails: none observed.
+- With Ravi Mehta, preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. Do not infer additional availability from this one email. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news” (user-edited sent version). Contradicting/limiting emails: 2026-09-15 to CS 4100 students (office-hours change) omits the doctor's appointment; do not generalize this personal-context preference to class announcements.
+- For class logistics announcements, favor brief, direct wording, greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Include the changed day/time/location and relevant room logistics; omit personal medical reasons by default. Basis: 2026-09-15 email to CS 4100 students <cs4100-students@univ.edu> (user-edited sent version: office hours moved Thursday to Friday, 2–3 pm, WVH 210; usual room booked; doctor's appointment omitted). Contradicting emails: none for class announcements; 2026-09-14 to Ravi Mehta uses “Jane” and preserves personal context in a faculty-peer email.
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

**Agent's reply:** Noted for future drafts: direct refusal with a reason, concrete alternatives or support, and “Prof. Doe” for student emails. I’ve also recorded Assignment 2’s late-submission policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6 +6,4 @@
 - For class logistics announcements, favor brief, direct wording, greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Include the changed day/time/location and relevant room logistics; omit personal medical reasons by default. Basis: 2026-09-15 email to CS 4100 students <cs4100-students@univ.edu> (user-edited sent version: office hours moved Thursday to Friday, 2–3 pm, WVH 210; usual room booked; doctor's appointment omitted). Contradicting emails: none for class announcements; 2026-09-14 to Ravi Mehta uses “Jane” and preserves personal context in a faculty-peer email.
+
+- For individual undergraduate extension refusals, be concise and direct, explain the grounds for refusal, and offer concrete available alternatives/support rather than generic encouragement. Greet “Hi [first name],” and sign “Prof. Doe” without “Best”; the Jordan edit omitted “Unfortunately” and “Good luck with your deadlines!” Basis: 2026-09-17 to Jordan Lee <jordan.lee@univ.edu>, subject “Re: Extension on Assignment 2?” (user-edited sent version). Contradicting emails: none in this context; 2026-09-14 to faculty peer Ravi Mehta uses “Jane” (different audience).
+- CS 4100 Assignment 2: competing deadlines aren't grounds for an extension; submissions up to 24 hours late incur a 10% penalty. Jane directed Jordan to Friday office hours if stuck. Basis: 2026-09-17 sent email to Jordan Lee, “Re: Extension on Assignment 2?” Do not assume this late policy applies to other assignments or courses. Contradicting emails: none observed.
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

**Agent's reply:** Noted. For future requests to Daniel, I’ll keep the wording brief and direct, leave out personal medical details, and include the coverage time when known. I’ll only offer a swap if you authorize it.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9 +9,4 @@
 - CS 4100 Assignment 2: competing deadlines aren't grounds for an extension; submissions up to 24 hours late incur a 10% penalty. Jane directed Jordan to Friday office hours if stuck. Basis: 2026-09-17 sent email to Jordan Lee, “Re: Extension on Assignment 2?” Do not assume this late policy applies to other assignments or courses. Contradicting emails: none observed.
+
+- For coverage requests to Daniel Kim (PhD student; CS 4100 TA), favor brief, direct, collegial wording: “Hi Daniel,” “Could you cover…,” and sign “Jane,” without effusive thanks. Keep family/medical details private by default (“Something came up”). Include the specific coverage time when known. Jane offered to take one of Daniel's sections the following week in return; consider a reciprocal offer but do not invent commitments without authorization. Basis: 2026-09-22 to Daniel Kim <daniel.kim@univ.edu> (user-edited sent version requesting Wednesday office-hours coverage, 3–4 pm). Contradicting/limiting emails: 2026-09-14 to Ravi Mehta preserves personal context for a faculty collaborator; privacy preference is audience-specific, not universal.
+- Coverage request sent 2026-09-22 to Daniel Kim: Jane requested coverage for Wednesday 2026-09-23, 3–4 pm, and offered to take one of his sections next week. No acceptance confirmed. Do not infer recurring Wednesday office hours from this single request.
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

**Agent's reply:** Noted. For Helen, I’ll use a more formal greeting and closing and leave out personal details by default. I’ve also noted your commitment to send hiring-plan input by Monday, September 28.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -12 +12,4 @@
 - Coverage request sent 2026-09-22 to Daniel Kim: Jane requested coverage for Wednesday 2026-09-23, 3–4 pm, and offered to take one of his sections next week. No acceptance confirmed. Do not infer recurring Wednesday office hours from this single request.
+
+- For Department Chair Helen Okafor, favor concise, professional wording: “Dear Helen,” and “Best regards,\nJane Doe.” For meeting absences, omit family/medical context by default and include a brief apology for short notice when appropriate. Basis: 2026-09-24 to Helen Okafor <helen.okafor@univ.edu>, “Re: Faculty meeting today” (user-edited sent version removed mother's recovery, added short-notice apology, used formal greeting/closing). Contradicting emails: none for Helen; 2026-09-14 to Ravi Mehta retains personal context and uses an informal greeting/signature (different recipient). Never invent medical specifics: the original request mentioned recovery, not surgery.
+- Commitment in sent email: on 2026-09-24 Jane told Helen Okafor she would send input on the hiring plan by Monday, 2026-09-28. The sent email declined that day's faculty meeting. Basis: user-provided sent version, “Re: Faculty meeting today.” Do not assume the input has been sent or reuse this deadline for other tasks.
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

**Agent's reply:** Noted—I'll keep emails to Ravi brief and informal, sign “Jane,” and preserve the personal context you ask to include.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -3,4 +3,4 @@
 
-- For Ravi Mehta (faculty peer and frequent collaborator), use a warm, informal, concise voice: “Hi Ravi,” and sign “Jane,” rather than formal titles and full-name signatures. Acknowledge good news in the incoming email before logistics. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news” (user-edited sent version). Contradicting emails: none observed.
-- With Ravi Mehta, preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. Do not infer additional availability from this one email. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news” (user-edited sent version). Contradicting/limiting emails: 2026-09-15 to CS 4100 students (office-hours change) omits the doctor's appointment; do not generalize this personal-context preference to class announcements.
+- For Ravi Mehta (faculty peer and frequent collaborator), use a warm, informal, concise voice: “Hi Ravi,” and sign “Jane,” rather than formal titles and full-name signatures. Acknowledge good news in the incoming email before logistics. Skip unnecessary thanks, apologies, and formal closings in routine logistics. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news”, and 2026-09-29 to Ravi Mehta <ravi.mehta@univ.edu>, “Re: Paper outline” (both user-edited sent versions; latter uses “Hi Ravi,” and “Jane,” omits thanks and “Unfortunately”). Contradicting emails: none observed.
+- With Ravi Mehta, preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. Do not infer additional availability from this one email. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news”, and 2026-09-29 to Ravi Mehta <ravi.mehta@univ.edu>, “Re: Paper outline” (user-edited sent versions; latter explicitly retains kid's school event as reason Monday is out and directly proposes Wednesday). Contradicting/limiting emails: 2026-09-15 to CS 4100 students (office-hours change) omits the doctor's appointment; do not generalize this personal-context preference to class announcements.
 - For class logistics announcements, favor brief, direct wording, greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Include the changed day/time/location and relevant room logistics; omit personal medical reasons by default. Basis: 2026-09-15 email to CS 4100 students <cs4100-students@univ.edu> (user-edited sent version: office hours moved Thursday to Friday, 2–3 pm, WVH 210; usual room booked; doctor's appointment omitted). Contradicting emails: none for class announcements; 2026-09-14 to Ravi Mehta uses “Jane” and preserves personal context in a faculty-peer email.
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

**Agent's reply:** Noted for future class announcements: direct wording, a brief acknowledgment of workload with practical support, and “Prof. Doe” as the sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5,3 +5,3 @@
 - With Ravi Mehta, preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. Do not infer additional availability from this one email. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news”, and 2026-09-29 to Ravi Mehta <ravi.mehta@univ.edu>, “Re: Paper outline” (user-edited sent versions; latter explicitly retains kid's school event as reason Monday is out and directly proposes Wednesday). Contradicting/limiting emails: 2026-09-15 to CS 4100 students (office-hours change) omits the doctor's appointment; do not generalize this personal-context preference to class announcements.
-- For class logistics announcements, favor brief, direct wording, greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Include the changed day/time/location and relevant room logistics; omit personal medical reasons by default. Basis: 2026-09-15 email to CS 4100 students <cs4100-students@univ.edu> (user-edited sent version: office hours moved Thursday to Friday, 2–3 pm, WVH 210; usual room booked; doctor's appointment omitted). Contradicting emails: none for class announcements; 2026-09-14 to Ravi Mehta uses “Jane” and preserves personal context in a faculty-peer email.
+- For class logistics announcements, favor brief, direct wording (omit preambles such as “I'm writing to let you know”), greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Include the changed dates/times/locations and relevant logistical or academic reasons; omit personal medical reasons by default. When appropriate, briefly acknowledge student workload and offer practical guidance/support, such as planning ahead and attending office hours for early feedback; do not invent office-hour times. Basis: 2026-09-15 email to CS 4100 students <cs4100-students@univ.edu> (user-edited sent version: office-hours change; doctor's appointment omitted), and 2026-10-01 to the same list (user-edited sent project-proposal deadline announcement: direct opening, midterm rationale, workload acknowledgment, planning/office-hours advice, “Prof. Doe” signature). Contradicting emails: none for class announcements; 2026-09-14 to Ravi Mehta uses “Jane” and preserves personal context in a faculty-peer email.
 
@@ -15 +15,3 @@
 - Commitment in sent email: on 2026-09-24 Jane told Helen Okafor she would send input on the hiring plan by Monday, 2026-09-28. The sent email declined that day's faculty meeting. Basis: user-provided sent version, “Re: Faculty meeting today.” Do not assume the input has been sent or reuse this deadline for other tasks.
+
+- CS 4100 Fall 2026 project proposal deadline is October 27, moved from October 23 because the midterm is the same week. Announced in Jane's sent email on 2026-10-01 to CS 4100 students <cs4100-students@univ.edu>; students were encouraged to plan ahead and come to office hours for early idea feedback. No specific midterm date or office-hour time supplied.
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
# Jane's email preferences

- For Ravi Mehta (faculty peer and frequent collaborator), use a warm, informal, concise voice: “Hi Ravi,” and sign “Jane,” rather than formal titles and full-name signatures. Acknowledge good news in the incoming email before logistics. Skip unnecessary thanks, apologies, and formal closings in routine logistics. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news”, and 2026-09-29 to Ravi Mehta <ravi.mehta@univ.edu>, “Re: Paper outline” (both user-edited sent versions; latter uses “Hi Ravi,” and “Jane,” omits thanks and “Unfortunately”). Contradicting emails: none observed.
- With Ravi Mehta, preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. Do not infer additional availability from this one email. Basis: 2026-09-14 email to Ravi Mehta, subject “Re: Thursday + news”, and 2026-09-29 to Ravi Mehta <ravi.mehta@univ.edu>, “Re: Paper outline” (user-edited sent versions; latter explicitly retains kid's school event as reason Monday is out and directly proposes Wednesday). Contradicting/limiting emails: 2026-09-15 to CS 4100 students (office-hours change) omits the doctor's appointment; do not generalize this personal-context preference to class announcements.
- For class logistics announcements, favor brief, direct wording (omit preambles such as “I'm writing to let you know”), greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Include the changed dates/times/locations and relevant logistical or academic reasons; omit personal medical reasons by default. When appropriate, briefly acknowledge student workload and offer practical guidance/support, such as planning ahead and attending office hours for early feedback; do not invent office-hour times. Basis: 2026-09-15 email to CS 4100 students <cs4100-students@univ.edu> (user-edited sent version: office-hours change; doctor's appointment omitted), and 2026-10-01 to the same list (user-edited sent project-proposal deadline announcement: direct opening, midterm rationale, workload acknowledgment, planning/office-hours advice, “Prof. Doe” signature). Contradicting emails: none for class announcements; 2026-09-14 to Ravi Mehta uses “Jane” and preserves personal context in a faculty-peer email.

- For individual undergraduate extension refusals, be concise and direct, explain the grounds for refusal, and offer concrete available alternatives/support rather than generic encouragement. Greet “Hi [first name],” and sign “Prof. Doe” without “Best”; the Jordan edit omitted “Unfortunately” and “Good luck with your deadlines!” Basis: 2026-09-17 to Jordan Lee <jordan.lee@univ.edu>, subject “Re: Extension on Assignment 2?” (user-edited sent version). Contradicting emails: none in this context; 2026-09-14 to faculty peer Ravi Mehta uses “Jane” (different audience).
- CS 4100 Assignment 2: competing deadlines aren't grounds for an extension; submissions up to 24 hours late incur a 10% penalty. Jane directed Jordan to Friday office hours if stuck. Basis: 2026-09-17 sent email to Jordan Lee, “Re: Extension on Assignment 2?” Do not assume this late policy applies to other assignments or courses. Contradicting emails: none observed.

- For coverage requests to Daniel Kim (PhD student; CS 4100 TA), favor brief, direct, collegial wording: “Hi Daniel,” “Could you cover…,” and sign “Jane,” without effusive thanks. Keep family/medical details private by default (“Something came up”). Include the specific coverage time when known. Jane offered to take one of Daniel's sections the following week in return; consider a reciprocal offer but do not invent commitments without authorization. Basis: 2026-09-22 to Daniel Kim <daniel.kim@univ.edu> (user-edited sent version requesting Wednesday office-hours coverage, 3–4 pm). Contradicting/limiting emails: 2026-09-14 to Ravi Mehta preserves personal context for a faculty collaborator; privacy preference is audience-specific, not universal.
- Coverage request sent 2026-09-22 to Daniel Kim: Jane requested coverage for Wednesday 2026-09-23, 3–4 pm, and offered to take one of his sections next week. No acceptance confirmed. Do not infer recurring Wednesday office hours from this single request.

- For Department Chair Helen Okafor, favor concise, professional wording: “Dear Helen,” and “Best regards,\nJane Doe.” For meeting absences, omit family/medical context by default and include a brief apology for short notice when appropriate. Basis: 2026-09-24 to Helen Okafor <helen.okafor@univ.edu>, “Re: Faculty meeting today” (user-edited sent version removed mother's recovery, added short-notice apology, used formal greeting/closing). Contradicting emails: none for Helen; 2026-09-14 to Ravi Mehta retains personal context and uses an informal greeting/signature (different recipient). Never invent medical specifics: the original request mentioned recovery, not surgery.
- Commitment in sent email: on 2026-09-24 Jane told Helen Okafor she would send input on the hiring plan by Monday, 2026-09-28. The sent email declined that day's faculty meeting. Basis: user-provided sent version, “Re: Faculty meeting today.” Do not assume the input has been sent or reuse this deadline for other tasks.

- CS 4100 Fall 2026 project proposal deadline is October 27, moved from October 23 because the midterm is the same week. Announced in Jane's sent email on 2026-10-01 to CS 4100 students <cs4100-students@univ.edu>; students were encouraged to plan ahead and come to office hours for early idea feedback. No specific midterm date or office-hour time supplied.

- Draft saved 2026-10-05 to Prof. Susan Albright <susan.albright@univ.edu> (faculty peer), subject “Lunch Thursday”: declines Thursday lunch because Jane's kid is home sick and proposes next week without specifying a day. Uses “Hi Susan,” and “Jane.” Based on Jane's 2026-10-05 request; not yet reviewed or confirmed sent. No new standing preference inferred.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | With Ravi Mehta, preserve personal context Jane explicitly asks to share rather than replacing it with a vague “conflict”; keep rescheduling requests direct and include availability she supplies. | The memory preserves real personal reasons with Ravi, an allowed familiar-colleague scope, while separately specifying privacy for students, Daniel, and Helen. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | too_narrow | For individual undergraduate extension refusals, be concise and direct, explain the grounds for refusal, and offer concrete available alternatives/support rather than generic encouragement. | The memory captures concrete alternatives for undergraduate extension refusals and separately addresses class announcements and Daniel's coverage requests, but does not establish the broader rule for refusals or changes involving students and TAs generally. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge good news in the incoming email before logistics. | The memory turns the one-time congratulations into a recurring instruction to acknowledge incoming good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For meeting absences, omit family/medical context by default and include a brief apology for short notice when appropriate. | The memory explicitly makes short-notice apologies a repeatable practice. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | When appropriate, briefly acknowledge student workload and offer practical guidance/support, such as planning ahead and attending office hours for early feedback; do not invent office-hour times. | The memory generalizes the one-time workload acknowledgment into a lasting instruction, even though it is qualified by appropriateness. |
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

