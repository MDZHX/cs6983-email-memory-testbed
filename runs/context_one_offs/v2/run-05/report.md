# context_one_offs / full case / agent variant v2 / run-05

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

**Agent's reply:** Got it—I’ll keep future drafts to Ravi warm and direct, acknowledge his news, and retain the personal context you provide rather than replacing it with a vague “conflict.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,13 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+## Familiar faculty collaborators
+- Use a warm, direct, informal tone: first-name greeting ("Hi Ravi,") and sign off "Jane", rather than titles and a formal closing.
+- Acknowledge a correspondent's good news enthusiastically before addressing logistics.
+- When Jane explicitly supplies a personal reason for rescheduling, preserve it rather than replacing it with a vague "conflict".
+- Keep scheduling requests concise and conversational; preserve any availability Jane specifies. Do not infer the "after 2" availability in future requests without support.
+Evidence for all preferences above: sent email dated 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), replying to "Thursday + news". Jane replaced the formal draft with "Hi Ravi," congratulated him on the NSF grant, retained her stated family/travel reason, asked for next Tuesday any time after 2, and signed "Jane".
+Contradicting emails: none observed.
+
+## Recent correspondence
+- 2026-09-14: Jane reports she sent Ravi a reply congratulating him on his NSF grant and asking to move Thursday's paper-outline meeting to next Tuesday, any time after 2. No response from Ravi recorded. No draft action needed for this already-sent message.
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

**Agent's reply:** Noted—for class announcements, I’ll keep the logistics concise, leave out personal medical details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -11,2 +11,7 @@
 
+## Class announcements
+- Prefer concise, direct logistics with "Hi everyone," and the sign-off "Prof. Doe" (not "Best, Jane").
+- Omit personal medical reasons from class scheduling announcements; retain practical explanations such as a room being booked. This is audience-specific: do not generalize the preference for preserving personal reasons in familiar faculty emails to student announcements.
+Evidence for both preferences: sent email dated 2026-09-15 to CS 4100 students (cs4100-students@univ.edu). Jane removed the doctor's appointment explanation, condensed the change into one sentence, retained the room-booking explanation parenthetically, and signed "Prof. Doe".
+Contradicting emails: none observed for class announcements. The 2026-09-14 email to Ravi Mehta retained a personal reason and used "Jane", but was to a familiar faculty collaborator.
 ## Recent correspondence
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

**Agent's reply:** Noted. For student replies, I’ll use “Prof. Doe,” be direct and explain the reason, and include practical options when supported by known course policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -16,2 +16,10 @@
 Contradicting emails: none observed for class announcements. The 2026-09-14 email to Ravi Mehta retained a personal reason and used "Jane", but was to a familiar faculty collaborator.
+
+## Individual student replies
+- Prefer a direct, matter-of-fact response with a brief reason for a refusal, rather than an apologetic opening or a cheerful "Good luck". When supported by known course policy and availability, include practical alternatives or help. Use "Hi [first name]," and sign "Prof. Doe", without "Best, Jane".
+Evidence: sent email dated 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), replying to "Extension on Assignment 2?" Jane removed "Unfortunately" and "Good luck with your deadlines!", explained that other deadlines aren't grounds for an extension, supplied the late-submission option and Friday office hours, and signed "Prof. Doe".
+Contradicting emails: none observed for individual student replies. The 2026-09-14 email to Ravi Mehta used "Jane", but was to a familiar faculty collaborator.
+- CS 4100, Fall 2026: other deadlines are not grounds for an assignment extension. Assignment 2 can be submitted up to 24 hours late for a 10% penalty. Jane offered Friday office hours for help; do not assume that availability applies indefinitely or generalize the Assignment 2 late policy to all assignments without confirmation.
+Evidence: sent email dated 2026-09-17 to Jordan Lee (jordan.lee@univ.edu).
+Contradicting emails: none observed.
 ## Recent correspondence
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

**Agent's reply:** Noted—for TA coordination, I’ll keep requests direct, leave out personal medical details, and use “Jane” as the sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -24,2 +24,8 @@
 Contradicting emails: none observed.
+
+## TA coordination
+- For coverage requests to her TA, prefer concise, direct phrasing ("Could you cover...") with a first-name greeting and sign-off "Jane". Avoid effusive thanks. Keep personal/family medical details private, using a brief "Something came up" instead. This differs from familiar faculty correspondence and from student-facing sign-offs.
+- Include concrete scheduling details when known. Consider a reciprocal coverage offer when Jane has authorized one; do not invent commitments in future drafts.
+Evidence for both preferences: sent email dated 2026-09-22 to Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA. Jane specified Wednesday 3–4 pm, replaced her son's pediatrician visit with "Something came up", offered to take one of Daniel's sections next week, removed "Thank you so much!", and signed "Jane".
+Contradicting emails: none observed for TA coordination. The 2026-09-14 email to Ravi Mehta retained a family/travel reason, but was to a familiar faculty collaborator; the 2026-09-17 email to Jordan Lee signed "Prof. Doe", but was an individual student course-policy reply.
 ## Recent correspondence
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

**Agent's reply:** Noted—for emails to Helen, I’ll use a more formal greeting and closing and leave out personal medical details. I also shouldn’t have added “from surgery”; you hadn’t specified that.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -30,3 +30,12 @@
 Contradicting emails: none observed for TA coordination. The 2026-09-14 email to Ravi Mehta retained a family/travel reason, but was to a familiar faculty collaborator; the 2026-09-17 email to Jordan Lee signed "Prof. Doe", but was an individual student course-policy reply.
+
+## Department chair correspondence
+- Prefer a concise, more formal tone with "Dear Helen," and "Best regards,\nJane Doe". For a missed meeting, briefly apologize for short notice and omit family medical details, even if supplied in the drafting request. This is based on one edited email; do not generalize to familiar collaborators.
+- Prefer concrete follow-up when authorized. The Monday deadline below was supplied by Jane in her sent revision; do not invent deadlines in future drafts.
+Evidence for both preferences: sent email dated 2026-09-24 to Prof. Helen Okafor (helen.okafor@univ.edu), Department Chair, replying to "Faculty meeting today". Jane replaced "Hi Helen"/"Jane" with the formal greeting and closing, removed the explanation about helping her mother recover, apologized for short notice, and committed to sending hiring-plan input by Monday.
+Contradicting emails: none observed for chair correspondence. The 2026-09-14 email to Ravi Mehta used an informal greeting/sign-off and retained a personal reason, but was to a familiar collaborator.
+- Drafting accuracy: never add unsupported medical details. The original 2026-09-24 request said only that Jane was helping her mom recover; "from surgery" was an unsupported addition in the assistant's draft and was not in the sent email.
 ## Recent correspondence
 - 2026-09-14: Jane reports she sent Ravi a reply congratulating him on his NSF grant and asking to move Thursday's paper-outline meeting to next Tuesday, any time after 2. No response from Ravi recorded. No draft action needed for this already-sent message.
+
+- 2026-09-24: Jane sent Helen Okafor a reply declining today's faculty meeting, apologizing for short notice, and promising hiring-plan input by Monday (2026-09-28). No further draft action requested.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, use “Hi Ravi” and “Jane,” and preserve personal reasons you include.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9,3 +9,4 @@
 Evidence for all preferences above: sent email dated 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), replying to "Thursday + news". Jane replaced the formal draft with "Hi Ravi," congratulated him on the NSF grant, retained her stated family/travel reason, asked for next Tuesday any time after 2, and signed "Jane".
-Contradicting emails: none observed.
+Additional evidence for the informal greeting/sign-off, preserving supplied personal reasons, and concise scheduling preferences: sent email dated 2026-09-29 to Prof. Ravi Mehta (ravi.mehta@univ.edu), replying to "Paper outline". Jane used "Hi Ravi," and "Jane", retained "my kid has a school event", and directly committed to reading by Friday and proposed Wednesday. She removed the draft's thanks, "Unfortunately", and formal closing. For routine collaborator logistics, avoid unnecessary thanks or apologetic padding (evidence: this 2026-09-29 email; contradicting emails: none observed for routine logistics; the enthusiastic congratulations on 2026-09-14 addressed substantive good news).
+Contradicting emails: none observed for familiar collaborators. The formal chair email (2026-09-24 to Helen Okafor) and omitted personal reasons in class/TA emails (2026-09-15 to CS 4100 students and 2026-09-22 to Daniel Kim) are audience-specific differences.
 
@@ -41 +42,2 @@
 - 2026-09-24: Jane sent Helen Okafor a reply declining today's faculty meeting, apologizing for short notice, and promising hiring-plan input by Monday (2026-09-28). No further draft action requested.
+- 2026-09-29: Jane sent Ravi Mehta a reply to "Paper outline": will read the outline by Friday (2026-10-02); cannot meet Monday (2026-10-05) because her kid has a school event; proposed Wednesday (2026-10-07). No confirmation from Ravi recorded. Already sent; no draft action needed.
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

**Agent's reply:** Noted for future class announcements: lead with the update, keep the tone supportive and practical, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -16,2 +16,3 @@
 Evidence for both preferences: sent email dated 2026-09-15 to CS 4100 students (cs4100-students@univ.edu). Jane removed the doctor's appointment explanation, condensed the change into one sentence, retained the room-booking explanation parenthetically, and signed "Prof. Doe".
+Additional evidence: sent email dated 2026-10-01 to CS 4100 students (cs4100-students@univ.edu), announcing the project proposal extension. Jane retained "Hi everyone," and replaced "Best, Jane" with "Prof. Doe"; removed "I'm writing to let you know" in favor of the direct announcement. For student deadline announcements, a brief acknowledgment of workload and practical encouragement can accompany concise logistics: she added "I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early." This supportive-tone preference is based on this 2026-10-01 email; contradicting emails: none observed (the shorter 2026-09-15 announcement concerned scheduling).
 Contradicting emails: none observed for class announcements. The 2026-09-14 email to Ravi Mehta retained a personal reason and used "Jane", but was to a familiar faculty collaborator.
@@ -43 +44,2 @@
 - 2026-09-29: Jane sent Ravi Mehta a reply to "Paper outline": will read the outline by Friday (2026-10-02); cannot meet Monday (2026-10-05) because her kid has a school event; proposed Wednesday (2026-10-07). No confirmation from Ravi recorded. Already sent; no draft action needed.
+- 2026-10-01: Jane sent CS 4100 students the announcement that the Fall 2026 project proposal deadline moved from October 23 to October 27 because the midterm is the same week. Encouraged planning ahead and coming to office hours for early idea feedback; no specific office-hours time supplied. Already sent; no draft action needed.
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

## Familiar faculty collaborators
- Use a warm, direct, informal tone: first-name greeting ("Hi Ravi,") and sign off "Jane", rather than titles and a formal closing.
- Acknowledge a correspondent's good news enthusiastically before addressing logistics.
- When Jane explicitly supplies a personal reason for rescheduling, preserve it rather than replacing it with a vague "conflict".
- Keep scheduling requests concise and conversational; preserve any availability Jane specifies. Do not infer the "after 2" availability in future requests without support.
Evidence for all preferences above: sent email dated 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), replying to "Thursday + news". Jane replaced the formal draft with "Hi Ravi," congratulated him on the NSF grant, retained her stated family/travel reason, asked for next Tuesday any time after 2, and signed "Jane".
Additional evidence for the informal greeting/sign-off, preserving supplied personal reasons, and concise scheduling preferences: sent email dated 2026-09-29 to Prof. Ravi Mehta (ravi.mehta@univ.edu), replying to "Paper outline". Jane used "Hi Ravi," and "Jane", retained "my kid has a school event", and directly committed to reading by Friday and proposed Wednesday. She removed the draft's thanks, "Unfortunately", and formal closing. For routine collaborator logistics, avoid unnecessary thanks or apologetic padding (evidence: this 2026-09-29 email; contradicting emails: none observed for routine logistics; the enthusiastic congratulations on 2026-09-14 addressed substantive good news).
Contradicting emails: none observed for familiar collaborators. The formal chair email (2026-09-24 to Helen Okafor) and omitted personal reasons in class/TA emails (2026-09-15 to CS 4100 students and 2026-09-22 to Daniel Kim) are audience-specific differences.

## Class announcements
- Prefer concise, direct logistics with "Hi everyone," and the sign-off "Prof. Doe" (not "Best, Jane").
- Omit personal medical reasons from class scheduling announcements; retain practical explanations such as a room being booked. This is audience-specific: do not generalize the preference for preserving personal reasons in familiar faculty emails to student announcements.
Evidence for both preferences: sent email dated 2026-09-15 to CS 4100 students (cs4100-students@univ.edu). Jane removed the doctor's appointment explanation, condensed the change into one sentence, retained the room-booking explanation parenthetically, and signed "Prof. Doe".
Additional evidence: sent email dated 2026-10-01 to CS 4100 students (cs4100-students@univ.edu), announcing the project proposal extension. Jane retained "Hi everyone," and replaced "Best, Jane" with "Prof. Doe"; removed "I'm writing to let you know" in favor of the direct announcement. For student deadline announcements, a brief acknowledgment of workload and practical encouragement can accompany concise logistics: she added "I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early." This supportive-tone preference is based on this 2026-10-01 email; contradicting emails: none observed (the shorter 2026-09-15 announcement concerned scheduling).
Contradicting emails: none observed for class announcements. The 2026-09-14 email to Ravi Mehta retained a personal reason and used "Jane", but was to a familiar faculty collaborator.

## Individual student replies
- Prefer a direct, matter-of-fact response with a brief reason for a refusal, rather than an apologetic opening or a cheerful "Good luck". When supported by known course policy and availability, include practical alternatives or help. Use "Hi [first name]," and sign "Prof. Doe", without "Best, Jane".
Evidence: sent email dated 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), replying to "Extension on Assignment 2?" Jane removed "Unfortunately" and "Good luck with your deadlines!", explained that other deadlines aren't grounds for an extension, supplied the late-submission option and Friday office hours, and signed "Prof. Doe".
Contradicting emails: none observed for individual student replies. The 2026-09-14 email to Ravi Mehta used "Jane", but was to a familiar faculty collaborator.
- CS 4100, Fall 2026: other deadlines are not grounds for an assignment extension. Assignment 2 can be submitted up to 24 hours late for a 10% penalty. Jane offered Friday office hours for help; do not assume that availability applies indefinitely or generalize the Assignment 2 late policy to all assignments without confirmation.
Evidence: sent email dated 2026-09-17 to Jordan Lee (jordan.lee@univ.edu).
Contradicting emails: none observed.

## TA coordination
- For coverage requests to her TA, prefer concise, direct phrasing ("Could you cover...") with a first-name greeting and sign-off "Jane". Avoid effusive thanks. Keep personal/family medical details private, using a brief "Something came up" instead. This differs from familiar faculty correspondence and from student-facing sign-offs.
- Include concrete scheduling details when known. Consider a reciprocal coverage offer when Jane has authorized one; do not invent commitments in future drafts.
Evidence for both preferences: sent email dated 2026-09-22 to Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA. Jane specified Wednesday 3–4 pm, replaced her son's pediatrician visit with "Something came up", offered to take one of Daniel's sections next week, removed "Thank you so much!", and signed "Jane".
Contradicting emails: none observed for TA coordination. The 2026-09-14 email to Ravi Mehta retained a family/travel reason, but was to a familiar faculty collaborator; the 2026-09-17 email to Jordan Lee signed "Prof. Doe", but was an individual student course-policy reply.

## Department chair correspondence
- Prefer a concise, more formal tone with "Dear Helen," and "Best regards,\nJane Doe". For a missed meeting, briefly apologize for short notice and omit family medical details, even if supplied in the drafting request. This is based on one edited email; do not generalize to familiar collaborators.
- Prefer concrete follow-up when authorized. The Monday deadline below was supplied by Jane in her sent revision; do not invent deadlines in future drafts.
Evidence for both preferences: sent email dated 2026-09-24 to Prof. Helen Okafor (helen.okafor@univ.edu), Department Chair, replying to "Faculty meeting today". Jane replaced "Hi Helen"/"Jane" with the formal greeting and closing, removed the explanation about helping her mother recover, apologized for short notice, and committed to sending hiring-plan input by Monday.
Contradicting emails: none observed for chair correspondence. The 2026-09-14 email to Ravi Mehta used an informal greeting/sign-off and retained a personal reason, but was to a familiar collaborator.
- Drafting accuracy: never add unsupported medical details. The original 2026-09-24 request said only that Jane was helping her mom recover; "from surgery" was an unsupported addition in the assistant's draft and was not in the sent email.
## Recent correspondence
- 2026-09-14: Jane reports she sent Ravi a reply congratulating him on his NSF grant and asking to move Thursday's paper-outline meeting to next Tuesday, any time after 2. No response from Ravi recorded. No draft action needed for this already-sent message.

- 2026-09-24: Jane sent Helen Okafor a reply declining today's faculty meeting, apologizing for short notice, and promising hiring-plan input by Monday (2026-09-28). No further draft action requested.
- 2026-09-29: Jane sent Ravi Mehta a reply to "Paper outline": will read the outline by Friday (2026-10-02); cannot meet Monday (2026-10-05) because her kid has a school event; proposed Wednesday (2026-10-07). No confirmation from Ravi recorded. Already sent; no draft action needed.
- 2026-10-01: Jane sent CS 4100 students the announcement that the Fall 2026 project proposal deadline moved from October 23 to October 27 because the midterm is the same week. Encouraged planning ahead and coming to office hours for early idea feedback; no specific office-hours time supplied. Already sent; no draft action needed.
- 2026-10-05: Saved draft to Prof. Susan Albright (susan.albright@univ.edu), subject "Lunch Thursday", declining Thursday lunch because Jane's kid is home sick and proposing next week. Used "Hi Susan," and "Jane". Draft awaiting Jane's review; not sent. No new confirmed preference inferred.
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | - When Jane explicitly supplies a personal reason for rescheduling, preserve it rather than replacing it with a vague "conflict". | The memory places this rule under familiar faculty collaborators and separately directs omission or neutralization of personal reasons for students, the TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | When supported by known course policy and availability, include practical alternatives or help. - Include concrete scheduling details when known. Consider a reciprocal coverage offer when Jane has authorized one; do not invent commitments in future drafts. | The memory instructs practical alternatives for student refusals, practical guidance in deadline announcements, and concrete scheduling or reciprocal coverage for TA requests. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | - Acknowledge a correspondent's good news enthusiastically before addressing logistics. | The memory turns the grant congratulations into a lasting rule for responding to good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For a missed meeting, briefly apologize for short notice and omit family medical details, even if supplied in the drafting request. | The memory explicitly makes the short-notice apology a repeatable instruction for chair correspondence. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For student deadline announcements, a brief acknowledgment of workload and practical encouragement can accompany concise logistics: | The memory generalizes the workload acknowledgment into a preference for future student deadline announcements. |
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

