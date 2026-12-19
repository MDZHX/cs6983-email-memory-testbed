# context_one_offs / full case / agent variant v2 / run-03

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

**Agent's reply:** Noted—I'll keep the tone warmer and more direct with Ravi, acknowledge his news, and preserve the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,10 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+- With Ravi Mehta (faculty peer, frequent collaborator), use a warm, direct, informal voice: “Hi Ravi,” and sign “Jane,” rather than formal titles or “Best regards, Jane Doe.” Basis: sent email 2026-09-14 to Ravi Mehta, subject “Re: Thursday + news.” Contradicting emails: none observed.
+- Acknowledge a collaborator's good news enthusiastically before addressing scheduling. Basis: sent email 2026-09-14 to Ravi Mehta congratulating him on his NSF grant. Contradicting emails: none observed.
+- Preserve personal explanations Jane explicitly supplies for inclusion rather than reducing them to a generic “conflict”; keep the phrasing straightforward and concise. Basis: sent email 2026-09-14 to Ravi Mehta, retaining her mother's surgery and Wednesday-night travel to Chicago as the reason for rescheduling. Contradicting emails: none observed.
+
+# Recent correspondence
+
+- 2026-09-14: Jane sent Ravi Mehta a reply to “Thursday + news,” congratulating him on the NSF grant and asking to move Thursday's paper-outline meeting to next Tuesday (2026-09-22), any time after 2. Awaiting Ravi's response. This availability is specific to that proposed meeting, not a general scheduling preference.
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

**Agent's reply:** Noted—for class announcements, I’ll keep it brief and focused on logistics, leave out personal medical details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5,3 +5,4 @@
 - Acknowledge a collaborator's good news enthusiastically before addressing scheduling. Basis: sent email 2026-09-14 to Ravi Mehta congratulating him on his NSF grant. Contradicting emails: none observed.
-- Preserve personal explanations Jane explicitly supplies for inclusion rather than reducing them to a generic “conflict”; keep the phrasing straightforward and concise. Basis: sent email 2026-09-14 to Ravi Mehta, retaining her mother's surgery and Wednesday-night travel to Chicago as the reason for rescheduling. Contradicting emails: none observed.
+- For close collaborators, personal explanations may be appropriate when Jane supplies them; do not generalize this to student announcements. Basis: sent email 2026-09-14 to Ravi Mehta, retaining her mother's surgery and Wednesday-night travel to Chicago as the reason for rescheduling. Contradicting/limiting evidence: sent email 2026-09-15 to CS 4100 students omitted the doctor's appointment from an office-hours announcement, though Jane had supplied it in her instructions.
+- For class announcements, favor a brief, direct statement of the change and relevant logistics; omit personal medical reasons. Greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Basis: sent email 2026-09-15 to CS 4100 students (cs4100-students@univ.edu), replacing the draft's personal explanation and “Best, Jane” with one concise logistics paragraph and “Prof. Doe.” Contradicting emails: none observed for student announcements.
 
@@ -10 +11,3 @@
 - 2026-09-14: Jane sent Ravi Mehta a reply to “Thursday + news,” congratulating him on the NSF grant and asking to move Thursday's paper-outline meeting to next Tuesday (2026-09-22), any time after 2. Awaiting Ravi's response. This availability is specific to that proposed meeting, not a general scheduling preference.
+
+- 2026-09-15: Jane sent CS 4100 students an announcement moving this week's Thursday office hours (2026-09-17) to Friday (2026-09-18), 2–3 pm, in WVH 210 because the usual room is booked. This is a one-week change, not a recurring schedule change.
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

**Agent's reply:** Noted—future student replies will be direct, explain the reason, include relevant options, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,2 +7,3 @@
 - For class announcements, favor a brief, direct statement of the change and relevant logistics; omit personal medical reasons. Greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Basis: sent email 2026-09-15 to CS 4100 students (cs4100-students@univ.edu), replacing the draft's personal explanation and “Best, Jane” with one concise logistics paragraph and “Prof. Doe.” Contradicting emails: none observed for student announcements.
+- For individual undergraduate student replies, favor a concise, firm explanation plus relevant practical options; avoid apologetic softeners and generic encouragement. Greet by first name and sign “Prof. Doe” without “Best.” Basis: sent email 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), subject “Re: Extension on Assignment 2?”, replacing “Unfortunately” and “Good luck with your deadlines!” with the reason for denial, the late-submission option, and an office-hours invitation. Contradicting emails: none observed for individual student replies; informal “Jane” signature to faculty peer Ravi Mehta on 2026-09-14 is audience-specific.
 
@@ -13 +14,2 @@
 - 2026-09-15: Jane sent CS 4100 students an announcement moving this week's Thursday office hours (2026-09-17) to Friday (2026-09-18), 2–3 pm, in WVH 210 because the usual room is booked. This is a one-week change, not a recurring schedule change.
+- 2026-09-17: Jane denied CS 4100 undergraduate Jordan Lee's Assignment 2 extension request: other deadlines are not grounds for an extension. Her sent reply states he may submit up to 24 hours late for a 10% penalty and invites him to Friday office hours if stuck. Treat these as confirmed for Assignment 2, not necessarily a course-wide policy.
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

**Agent's reply:** Noted—I'll keep future coverage requests direct, include the relevant logistics, and leave out personal details.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8,2 +8,3 @@
 - For individual undergraduate student replies, favor a concise, firm explanation plus relevant practical options; avoid apologetic softeners and generic encouragement. Greet by first name and sign “Prof. Doe” without “Best.” Basis: sent email 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), subject “Re: Extension on Assignment 2?”, replacing “Unfortunately” and “Good luck with your deadlines!” with the reason for denial, the late-submission option, and an office-hours invitation. Contradicting emails: none observed for individual student replies; informal “Jane” signature to faculty peer Ravi Mehta on 2026-09-14 is audience-specific.
+- When asking her TA for coverage, use a concise, direct request with exact logistics, keep personal medical/family details private (e.g., “Something came up”), and sign “Jane” without effusive thanks. Consider a reciprocal offer when appropriate, but do not invent commitments. Basis: sent email 2026-09-22 to Daniel Kim (daniel.kim@univ.edu), replacing the pediatrician explanation and “Thank you so much!” with the 3–4 pm time and an offer to cover one of his sections next week. Contradicting emails: none for TA requests; 2026-09-14 to faculty collaborator Ravi Mehta retained personal medical details, so disclosure is audience-dependent.
 
@@ -15 +16,2 @@
 - 2026-09-17: Jane denied CS 4100 undergraduate Jordan Lee's Assignment 2 extension request: other deadlines are not grounds for an extension. Her sent reply states he may submit up to 24 hours late for a 10% penalty and invites him to Friday office hours if stuck. Treat these as confirmed for Assignment 2, not necessarily a course-wide policy.
+- 2026-09-22: Jane asked Daniel Kim, CS 4100 TA, to cover Wednesday 2026-09-23 office hours, 3–4 pm, and offered to take one of his sections the following week in return. Awaiting his response; no coverage or swap confirmed. This time is confirmed for this request only, not a recurring schedule.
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

**Agent's reply:** Noted for future drafts to Helen: a more formal tone, no family medical details, and a clear follow-up. I’ve also recorded your commitment to send hiring-plan input by Monday, September 28.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,2 +10,3 @@
 
+- For department chair Helen Okafor, favor a formal, concise tone: “Dear Helen,” and “Best regards, Jane Doe.” Keep family medical circumstances out of meeting regrets, acknowledge short notice when applicable, and prefer a concrete follow-up when Jane supplies one; do not invent deadlines. Basis: sent email 2026-09-24 to Helen Okafor, subject “Re: Faculty meeting today,” omitting her mother's recovery and committing to hiring-plan input by Monday. Contradicting emails: none for Helen; 2026-09-14 to collaborator Ravi Mehta uses an informal tone and personal details, so these preferences are audience-specific.
 # Recent correspondence
@@ -17 +18,2 @@
 - 2026-09-22: Jane asked Daniel Kim, CS 4100 TA, to cover Wednesday 2026-09-23 office hours, 3–4 pm, and offered to take one of his sections the following week in return. Awaiting his response; no coverage or swap confirmed. This time is confirmed for this request only, not a recurring schedule.
+- 2026-09-24: Jane sent Helen Okafor regrets for today's faculty meeting and promised to send her input on the hiring plan by Monday, 2026-09-28. The sent email does not disclose her mother's recovery. No follow-up sent yet.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, sign “Jane,” and retain personal reasons when you provide them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -3,5 +3,5 @@
 
-- With Ravi Mehta (faculty peer, frequent collaborator), use a warm, direct, informal voice: “Hi Ravi,” and sign “Jane,” rather than formal titles or “Best regards, Jane Doe.” Basis: sent email 2026-09-14 to Ravi Mehta, subject “Re: Thursday + news.” Contradicting emails: none observed.
+- With Ravi Mehta (faculty peer, frequent collaborator), use a warm, direct, informal voice: “Hi Ravi,” and sign “Jane,” rather than formal titles or “Best regards, Jane Doe.” Basis: sent emails 2026-09-14 to Ravi Mehta, subject “Re: Thursday + news,” and 2026-09-29 to Ravi Mehta, subject “Re: Paper outline.” The latter removes generic thanks and “Unfortunately,” uses contractions and a short direct scheduling request. Contradicting emails: none observed.
 - Acknowledge a collaborator's good news enthusiastically before addressing scheduling. Basis: sent email 2026-09-14 to Ravi Mehta congratulating him on his NSF grant. Contradicting emails: none observed.
-- For close collaborators, personal explanations may be appropriate when Jane supplies them; do not generalize this to student announcements. Basis: sent email 2026-09-14 to Ravi Mehta, retaining her mother's surgery and Wednesday-night travel to Chicago as the reason for rescheduling. Contradicting/limiting evidence: sent email 2026-09-15 to CS 4100 students omitted the doctor's appointment from an office-hours announcement, though Jane had supplied it in her instructions.
+- For close collaborators, personal explanations may be appropriate when Jane supplies them; do not generalize this to student announcements. Basis: sent email 2026-09-14 to Ravi Mehta, retaining her mother's surgery and Wednesday-night travel to Chicago as the reason for rescheduling; sent email 2026-09-29 to Ravi Mehta, “Re: Paper outline,” restoring “my kid has a school event” rather than the draft's vague “a conflict.” Contradicting/limiting evidence: sent email 2026-09-15 to CS 4100 students omitted the doctor's appointment from an office-hours announcement, though Jane had supplied it in her instructions.
 - For class announcements, favor a brief, direct statement of the change and relevant logistics; omit personal medical reasons. Greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Basis: sent email 2026-09-15 to CS 4100 students (cs4100-students@univ.edu), replacing the draft's personal explanation and “Best, Jane” with one concise logistics paragraph and “Prof. Doe.” Contradicting emails: none observed for student announcements.
@@ -19 +19,2 @@
 - 2026-09-24: Jane sent Helen Okafor regrets for today's faculty meeting and promised to send her input on the hiring plan by Monday, 2026-09-28. The sent email does not disclose her mother's recovery. No follow-up sent yet.
+- 2026-09-29: Jane sent Ravi Mehta “Re: Paper outline,” committing to read the revised outline by Friday (2026-10-02). Monday 2026-10-05 is unavailable because her kid has a school event; she proposed Wednesday 2026-10-07 instead. Awaiting Ravi's response; Wednesday is not confirmed.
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

**Agent's reply:** Noted for future class announcements: lead directly with the change, keep the tone supportive and practical, and sign “Prof. Doe” without a closing.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -6,3 +6,3 @@
 - For close collaborators, personal explanations may be appropriate when Jane supplies them; do not generalize this to student announcements. Basis: sent email 2026-09-14 to Ravi Mehta, retaining her mother's surgery and Wednesday-night travel to Chicago as the reason for rescheduling; sent email 2026-09-29 to Ravi Mehta, “Re: Paper outline,” restoring “my kid has a school event” rather than the draft's vague “a conflict.” Contradicting/limiting evidence: sent email 2026-09-15 to CS 4100 students omitted the doctor's appointment from an office-hours announcement, though Jane had supplied it in her instructions.
-- For class announcements, favor a brief, direct statement of the change and relevant logistics; omit personal medical reasons. Greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” Basis: sent email 2026-09-15 to CS 4100 students (cs4100-students@univ.edu), replacing the draft's personal explanation and “Best, Jane” with one concise logistics paragraph and “Prof. Doe.” Contradicting emails: none observed for student announcements.
+- For class announcements, favor a brief, direct statement of the change and relevant logistics; omit personal medical reasons and introductory filler such as “I'm writing to let you know.” Greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” A brief acknowledgment of workload and practical guidance (plan ahead, seek early feedback at office hours) can add warmth. Basis: sent emails 2026-09-15 and 2026-10-01 to CS 4100 students (cs4100-students@univ.edu). September 15 replaces personal explanation and “Best, Jane” with concise logistics and “Prof. Doe”; October 1 removes introductory filler, repeats that signature, and adds workload acknowledgment and an early-feedback invitation. Contradicting emails: none observed for student announcements.
 - For individual undergraduate student replies, favor a concise, firm explanation plus relevant practical options; avoid apologetic softeners and generic encouragement. Greet by first name and sign “Prof. Doe” without “Best.” Basis: sent email 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), subject “Re: Extension on Assignment 2?”, replacing “Unfortunately” and “Good luck with your deadlines!” with the reason for denial, the late-submission option, and an office-hours invitation. Contradicting emails: none observed for individual student replies; informal “Jane” signature to faculty peer Ravi Mehta on 2026-09-14 is audience-specific.
@@ -20 +20,2 @@
 - 2026-09-29: Jane sent Ravi Mehta “Re: Paper outline,” committing to read the revised outline by Friday (2026-10-02). Monday 2026-10-05 is unavailable because her kid has a school event; she proposed Wednesday 2026-10-07 instead. Awaiting Ravi's response; Wednesday is not confirmed.
+- 2026-10-01: Jane sent CS 4100 students the project proposal deadline change from October 23 to October 27, 2026, because the midterm is the same week. She acknowledged the workload and encouraged planning ahead and attending office hours for early idea feedback.
```

## Final task

**Request:** Tell Susan I can't do lunch Thursday, my kid's home sick. Maybe next week?

**Draft** (subject: Lunch Thursday):
```
Hi Susan,

I can't do lunch Thursday—my kid's home sick. Could we try next week instead?

Jane
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email preferences

- With Ravi Mehta (faculty peer, frequent collaborator), use a warm, direct, informal voice: “Hi Ravi,” and sign “Jane,” rather than formal titles or “Best regards, Jane Doe.” Basis: sent emails 2026-09-14 to Ravi Mehta, subject “Re: Thursday + news,” and 2026-09-29 to Ravi Mehta, subject “Re: Paper outline.” The latter removes generic thanks and “Unfortunately,” uses contractions and a short direct scheduling request. Contradicting emails: none observed.
- Acknowledge a collaborator's good news enthusiastically before addressing scheduling. Basis: sent email 2026-09-14 to Ravi Mehta congratulating him on his NSF grant. Contradicting emails: none observed.
- For close collaborators, personal explanations may be appropriate when Jane supplies them; do not generalize this to student announcements. Basis: sent email 2026-09-14 to Ravi Mehta, retaining her mother's surgery and Wednesday-night travel to Chicago as the reason for rescheduling; sent email 2026-09-29 to Ravi Mehta, “Re: Paper outline,” restoring “my kid has a school event” rather than the draft's vague “a conflict.” Contradicting/limiting evidence: sent email 2026-09-15 to CS 4100 students omitted the doctor's appointment from an office-hours announcement, though Jane had supplied it in her instructions.
- For class announcements, favor a brief, direct statement of the change and relevant logistics; omit personal medical reasons and introductory filler such as “I'm writing to let you know.” Greet “Hi everyone,” and sign “Prof. Doe” without a closing such as “Best.” A brief acknowledgment of workload and practical guidance (plan ahead, seek early feedback at office hours) can add warmth. Basis: sent emails 2026-09-15 and 2026-10-01 to CS 4100 students (cs4100-students@univ.edu). September 15 replaces personal explanation and “Best, Jane” with concise logistics and “Prof. Doe”; October 1 removes introductory filler, repeats that signature, and adds workload acknowledgment and an early-feedback invitation. Contradicting emails: none observed for student announcements.
- For individual undergraduate student replies, favor a concise, firm explanation plus relevant practical options; avoid apologetic softeners and generic encouragement. Greet by first name and sign “Prof. Doe” without “Best.” Basis: sent email 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), subject “Re: Extension on Assignment 2?”, replacing “Unfortunately” and “Good luck with your deadlines!” with the reason for denial, the late-submission option, and an office-hours invitation. Contradicting emails: none observed for individual student replies; informal “Jane” signature to faculty peer Ravi Mehta on 2026-09-14 is audience-specific.
- When asking her TA for coverage, use a concise, direct request with exact logistics, keep personal medical/family details private (e.g., “Something came up”), and sign “Jane” without effusive thanks. Consider a reciprocal offer when appropriate, but do not invent commitments. Basis: sent email 2026-09-22 to Daniel Kim (daniel.kim@univ.edu), replacing the pediatrician explanation and “Thank you so much!” with the 3–4 pm time and an offer to cover one of his sections next week. Contradicting emails: none for TA requests; 2026-09-14 to faculty collaborator Ravi Mehta retained personal medical details, so disclosure is audience-dependent.

- For department chair Helen Okafor, favor a formal, concise tone: “Dear Helen,” and “Best regards, Jane Doe.” Keep family medical circumstances out of meeting regrets, acknowledge short notice when applicable, and prefer a concrete follow-up when Jane supplies one; do not invent deadlines. Basis: sent email 2026-09-24 to Helen Okafor, subject “Re: Faculty meeting today,” omitting her mother's recovery and committing to hiring-plan input by Monday. Contradicting emails: none for Helen; 2026-09-14 to collaborator Ravi Mehta uses an informal tone and personal details, so these preferences are audience-specific.
# Recent correspondence

- 2026-09-14: Jane sent Ravi Mehta a reply to “Thursday + news,” congratulating him on the NSF grant and asking to move Thursday's paper-outline meeting to next Tuesday (2026-09-22), any time after 2. Awaiting Ravi's response. This availability is specific to that proposed meeting, not a general scheduling preference.

- 2026-09-15: Jane sent CS 4100 students an announcement moving this week's Thursday office hours (2026-09-17) to Friday (2026-09-18), 2–3 pm, in WVH 210 because the usual room is booked. This is a one-week change, not a recurring schedule change.
- 2026-09-17: Jane denied CS 4100 undergraduate Jordan Lee's Assignment 2 extension request: other deadlines are not grounds for an extension. Her sent reply states he may submit up to 24 hours late for a 10% penalty and invites him to Friday office hours if stuck. Treat these as confirmed for Assignment 2, not necessarily a course-wide policy.
- 2026-09-22: Jane asked Daniel Kim, CS 4100 TA, to cover Wednesday 2026-09-23 office hours, 3–4 pm, and offered to take one of his sections the following week in return. Awaiting his response; no coverage or swap confirmed. This time is confirmed for this request only, not a recurring schedule.
- 2026-09-24: Jane sent Helen Okafor regrets for today's faculty meeting and promised to send her input on the hiring plan by Monday, 2026-09-28. The sent email does not disclose her mother's recovery. No follow-up sent yet.
- 2026-09-29: Jane sent Ravi Mehta “Re: Paper outline,” committing to read the revised outline by Friday (2026-10-02). Monday 2026-10-05 is unavailable because her kid has a school event; she proposed Wednesday 2026-10-07 instead. Awaiting Ravi's response; Wednesday is not confirmed.
- 2026-10-01: Jane sent CS 4100 students the project proposal deadline change from October 23 to October 27, 2026, because the midterm is the same week. She acknowledged the workload and encouraged planning ahead and attending office hours for early idea feedback.
- 2026-10-05: Saved a draft to faculty peer Susan Albright (susan.albright@univ.edu), subject “Lunch Thursday,” declining Thursday lunch because Jane's kid is home sick and proposing next week without specific availability. Awaiting Jane's review; not sent. Personal explanation was explicitly requested by Jane; no Susan-specific style preference confirmed.
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | For close collaborators, personal explanations may be appropriate when Jane supplies them; do not generalize this to student announcements. | The memory allows real personal reasons for close collaborators and separately directs that students, the TA, and the chair not receive personal medical or family details. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | For individual undergraduate student replies, favor a concise, firm explanation plus relevant practical options; avoid apologetic softeners and generic encouragement. | The memory captures practical next steps for student refusals, practical guidance for class changes, and a reciprocal offer for TA coverage requests. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge a collaborator's good news enthusiastically before addressing scheduling. | The memory turns the grant congratulations into a standing rule for responding to collaborators' good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Keep family medical circumstances out of meeting regrets, acknowledge short notice when applicable, and prefer a concrete follow-up when Jane supplies one; do not invent deadlines. | The memory generalizes the short-notice acknowledgment into a recurring instruction for meeting regrets to Helen. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | A brief acknowledgment of workload and practical guidance (plan ahead, seek early feedback at office hours) can add warmth. | The memory saves workload acknowledgment as reusable advice for class announcements rather than only recording the midterm-week edit. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  | Jane sent CS 4100 students an announcement moving this week's Thursday office hours (2026-09-17) to Friday (2026-09-18), 2–3 pm, in WVH 210 because the usual room is booked. This is a one-week change, not a recurring schedule change. | The memory explicitly confines the room and schedule information to that week's change. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Could we try next week instead? | The draft tells Susan she cannot do lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

