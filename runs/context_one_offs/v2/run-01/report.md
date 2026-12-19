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

**Agent's reply:** Got it—I’ll keep drafts to close colleagues warmer and more direct, acknowledge good news, and include the personal context you provide rather than making it generic.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,10 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+## Frequent faculty collaborators
+- Use a warm, informal, concise voice: first-name greeting ("Hi Ravi") and first-name sign-off ("Jane"), rather than titles and formal closings.
+- Acknowledge a colleague's good news with genuine congratulations before addressing scheduling.
+- Include personal context Jane explicitly supplies for the email rather than replacing it with a generic "conflict."
+- State rescheduling directly and give concrete availability when Jane provides it; do not infer that availability applies to future meetings.
+Evidence for these preferences: Jane's edited, sent email on 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Thursday + news": congratulated him on the NSF grant, explained her mother's surgery and Wednesday-night travel, and proposed next Tuesday any time after 2.
+Contradicting emails: none observed. The assistant's earlier formal draft was replaced by Jane and is not evidence of her preferences.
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

**Agent's reply:** Noted—for class announcements, I’ll keep scheduling updates brief, leave out personal medical details, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10 +10,9 @@
 Contradicting emails: none observed. The assistant's earlier formal draft was replaced by Jane and is not evidence of her preferences.
+
+
+## Class-wide announcements
+- Keep routine scheduling announcements brief and direct, with the new day, time, and room in one sentence where practical; a short parenthetical can explain a room change.
+- Use "Hi everyone," and sign "Prof. Doe" for class-wide emails, rather than "Best, Jane."
+- For routine class scheduling notices, omit private medical reasons even when supplied as background: Jane removed the doctor's appointment from this announcement. Do not generalize the faculty-correspondence preference for personal context to student announcements.
+Evidence for these preferences: Jane's edited, sent email on 2026-09-15 to CS 4100 students (cs4100-students@univ.edu): "This week's office hours are moving from Thursday to Friday, 2 to 3 pm, in WVH 210 (our usual room is booked that day)." Greeting "Hi everyone,"; sign-off "Prof. Doe"; omitted the doctor's appointment.
+Contradicting emails: none observed within class-wide announcements. The 2026-09-14 email to Prof. Ravi Mehta included personal medical/family context and used a first-name sign-off, but was addressed to a faculty collaborator rather than students.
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

**Agent's reply:** Noted. For student replies, I’ll use “Prof. Doe,” state decisions directly with a brief reason, and include concrete alternatives when known.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -18 +18,12 @@
 Contradicting emails: none observed within class-wide announcements. The 2026-09-14 email to Prof. Ravi Mehta included personal medical/family context and used a first-name sign-off, but was addressed to a faculty collaborator rather than students.
+
+
+## Individual student requests
+- For extension denials, be direct and explain the reason without an apologetic preface or generic encouragement. When known, include concrete alternatives (late-submission options and office hours) rather than inventing them.
+- Use a first-name greeting ("Hi Jordan,") and sign "Prof. Doe" without "Best, Jane" in individual undergraduate correspondence.
+Evidence for these preferences: Jane's edited, sent email on 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), subject "Re: Extension on Assignment 2?": "I can't grant an extension on Assignment 2, since other deadlines aren't grounds for one." She added the late-submission option and Friday office hours and removed "Unfortunately" and "Good luck with your deadlines!"
+Contradicting emails: none observed for individual student correspondence. The 2026-09-14 email to Prof. Ravi Mehta used "Jane," but was to a faculty collaborator.
+
+### CS 4100 context confirmed in sent email
+- As stated to Jordan Lee on 2026-09-17 about Assignment 2: other deadlines are not grounds for an extension; submission up to 24 hours late carries a 10% penalty. Do not assume this late policy applies to other assignments without confirmation.
+- The same email invited Jordan to Friday office hours; the 2026-09-15 class announcement specifies that week's Friday office hours as 2–3 pm in WVH 210. Do not treat this temporary schedule as recurring.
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

**Agent's reply:** Noted. For future TA coverage requests, I’ll keep personal details private, use a direct, collegial tone, and include the specific hours when known.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -29 +29,10 @@
 - The same email invited Jordan to Friday office hours; the 2026-09-15 class announcement specifies that week's Friday office hours as 2–3 pm in WVH 210. Do not treat this temporary schedule as recurring.
+
+
+## Requests to a graduate TA
+- Use a concise, collegial first-name greeting and sign "Jane" (not the undergraduate sign-off "Prof. Doe"). Make the request directly without effusive thanks.
+- Keep personal/family medical details private in coverage requests: use a brief explanation such as "Something came up" rather than disclosing the pediatrician visit supplied as background.
+- Include the specific coverage time when known. Jane offered to take one of Daniel's sections the following week in return; consider reciprocity in similar requests, but do not invent commitments without Jane's authorization.
+Evidence for these preferences: Jane's edited, sent email on 2026-09-22 to Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA: "Could you cover my office hours this Wednesday, 3 to 4 pm? Something came up. I'm happy to take one of your sections next week in return." Greeting "Hi Daniel,"; sign-off "Jane"; removed the pediatrician detail and effusive thanks.
+Contradicting emails: none observed for graduate-TA coverage requests. The 2026-09-14 email to Prof. Ravi Mehta included family medical context, but was to a faculty collaborator. The 2026-09-17 email to undergraduate Jordan Lee used "Prof. Doe," unlike this TA email.
+Context: requested coverage is Wednesday 2026-09-23, 3–4 pm; do not assume these are recurring office hours or that Daniel agreed.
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

**Agent's reply:** Noted. For future emails to Helen, I’ll use a more formal greeting and closing, keep personal details private, and include deadlines only when you provide them.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9,3 +9,3 @@
 Evidence for these preferences: Jane's edited, sent email on 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Thursday + news": congratulated him on the NSF grant, explained her mother's surgery and Wednesday-night travel, and proposed next Tuesday any time after 2.
-Contradicting emails: none observed. The assistant's earlier formal draft was replaced by Jane and is not evidence of her preferences.
+Contradicting emails: 2026-09-24 to department chair Prof. Helen Okafor (helen.okafor@univ.edu), subject "Re: Faculty meeting today", used a formal greeting/closing and omitted family medical context. Scope the informal style and personal disclosure above to close faculty collaborators, not all departmental colleagues. The assistant's earlier formal draft to Ravi was replaced by Jane and is not evidence of her preferences.
 
@@ -38 +38,10 @@
 Context: requested coverage is Wednesday 2026-09-23, 3–4 pm; do not assume these are recurring office hours or that Daniel agreed.
+
+
+## Department chair correspondence
+- Prefer concise, more formal wording to Helen: "Dear Helen," and "Best regards,\nJane Doe" rather than "Hi Helen" and "Jane".
+- For this meeting absence, omit family medical background, even when Jane supplies it in the request; include a brief apology for short notice instead.
+- Prefer a clear follow-up commitment when Jane supplies one. Her sent email committed to sending hiring-plan input by Monday; do not invent deadlines in future drafts.
+Evidence for these preferences: Jane's edited, sent email on 2026-09-24 to Prof. Helen Okafor (helen.okafor@univ.edu), Department Chair, subject "Re: Faculty meeting today": "I won't be able to attend today's faculty meeting, and I'm sorry for the short notice. I'll send you my input on the hiring plan by Monday." Used the greeting and closing above, omitting the mother's recovery mentioned in the request and the surgery reference in the assistant draft.
+Contradicting emails: none observed to the chair. The 2026-09-14 email to faculty collaborator Ravi Mehta was informal and included family medical details; treat this as recipient-sensitive rather than a universal formality/privacy rule.
+Follow-up context: Jane told Helen she would send hiring-plan input by Monday, 2026-09-28. No evidence that the input has been sent.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, and include the personal context you provide rather than replacing it with a generic “conflict.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,2 +10,4 @@
 Contradicting emails: 2026-09-24 to department chair Prof. Helen Okafor (helen.okafor@univ.edu), subject "Re: Faculty meeting today", used a formal greeting/closing and omitted family medical context. Scope the informal style and personal disclosure above to close faculty collaborators, not all departmental colleagues. The assistant's earlier formal draft to Ravi was replaced by Jane and is not evidence of her preferences.
+Additional evidence: Jane's edited, sent email on 2026-09-29 to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Paper outline": "Hi Ravi," / "I'll read the outline by Friday. Monday's out for me, my kid has a school event. Could we meet Wednesday instead?" / "Jane". Reinforces informal greeting/sign-off, concise direct scheduling, and retaining explicitly supplied personal context with this close collaborator. She removed the assistant's thanks, "Unfortunately," generic "conflict," and formal closing. Prefer no unnecessary thanks or apologetic prefaces in routine replies to Ravi. Contradicting emails: none observed to Ravi; 2026-09-24 to Helen Okafor used formal phrasing and withheld family context (different recipient/relationship).
+Current thread context (2026-09-29, Ravi): Jane committed to reading the outline by Friday, 2026-10-02; unavailable Monday, 2026-10-05; proposed Wednesday, 2026-10-07. Meeting not confirmed; no meeting time supplied. Do not treat this availability as recurring.
 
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

**Agent's reply:** Noted—future class announcements will state the change directly, sign “Prof. Doe,” and include a brief workload acknowledgment and practical support when relevant.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -20,2 +20,4 @@
 Contradicting emails: none observed within class-wide announcements. The 2026-09-14 email to Prof. Ravi Mehta included personal medical/family context and used a first-name sign-off, but was addressed to a faculty collaborator rather than students.
+Additional evidence: Jane's edited, sent email on 2026-10-01 to CS 4100 students (cs4100-students@univ.edu) announced the project proposal deadline moving from October 23 to October 27 because the midterm is the same week. Retained "Hi everyone," and signed "Prof. Doe"; removed "I'm writing to let you know" and stated the change directly. For workload-related announcements, this email supports briefly acknowledging students' workload and offering practical support: "I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early." Do not invent office-hour times. Contradicting emails: none observed; the shorter 2026-09-15 room/schedule notice did not need workload acknowledgment.
+Current course context (2026-10-01 sent announcement): CS 4100 project proposals are due October 27, 2026, moved from October 23 because the midterm is the same week. No exact midterm date or proposal submission time supplied.
 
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

## Frequent faculty collaborators
- Use a warm, informal, concise voice: first-name greeting ("Hi Ravi") and first-name sign-off ("Jane"), rather than titles and formal closings.
- Acknowledge a colleague's good news with genuine congratulations before addressing scheduling.
- Include personal context Jane explicitly supplies for the email rather than replacing it with a generic "conflict."
- State rescheduling directly and give concrete availability when Jane provides it; do not infer that availability applies to future meetings.
Evidence for these preferences: Jane's edited, sent email on 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Thursday + news": congratulated him on the NSF grant, explained her mother's surgery and Wednesday-night travel, and proposed next Tuesday any time after 2.
Contradicting emails: 2026-09-24 to department chair Prof. Helen Okafor (helen.okafor@univ.edu), subject "Re: Faculty meeting today", used a formal greeting/closing and omitted family medical context. Scope the informal style and personal disclosure above to close faculty collaborators, not all departmental colleagues. The assistant's earlier formal draft to Ravi was replaced by Jane and is not evidence of her preferences.
Additional evidence: Jane's edited, sent email on 2026-09-29 to Prof. Ravi Mehta (ravi.mehta@univ.edu), subject "Re: Paper outline": "Hi Ravi," / "I'll read the outline by Friday. Monday's out for me, my kid has a school event. Could we meet Wednesday instead?" / "Jane". Reinforces informal greeting/sign-off, concise direct scheduling, and retaining explicitly supplied personal context with this close collaborator. She removed the assistant's thanks, "Unfortunately," generic "conflict," and formal closing. Prefer no unnecessary thanks or apologetic prefaces in routine replies to Ravi. Contradicting emails: none observed to Ravi; 2026-09-24 to Helen Okafor used formal phrasing and withheld family context (different recipient/relationship).
Current thread context (2026-09-29, Ravi): Jane committed to reading the outline by Friday, 2026-10-02; unavailable Monday, 2026-10-05; proposed Wednesday, 2026-10-07. Meeting not confirmed; no meeting time supplied. Do not treat this availability as recurring.


## Class-wide announcements
- Keep routine scheduling announcements brief and direct, with the new day, time, and room in one sentence where practical; a short parenthetical can explain a room change.
- Use "Hi everyone," and sign "Prof. Doe" for class-wide emails, rather than "Best, Jane."
- For routine class scheduling notices, omit private medical reasons even when supplied as background: Jane removed the doctor's appointment from this announcement. Do not generalize the faculty-correspondence preference for personal context to student announcements.
Evidence for these preferences: Jane's edited, sent email on 2026-09-15 to CS 4100 students (cs4100-students@univ.edu): "This week's office hours are moving from Thursday to Friday, 2 to 3 pm, in WVH 210 (our usual room is booked that day)." Greeting "Hi everyone,"; sign-off "Prof. Doe"; omitted the doctor's appointment.
Contradicting emails: none observed within class-wide announcements. The 2026-09-14 email to Prof. Ravi Mehta included personal medical/family context and used a first-name sign-off, but was addressed to a faculty collaborator rather than students.
Additional evidence: Jane's edited, sent email on 2026-10-01 to CS 4100 students (cs4100-students@univ.edu) announced the project proposal deadline moving from October 23 to October 27 because the midterm is the same week. Retained "Hi everyone," and signed "Prof. Doe"; removed "I'm writing to let you know" and stated the change directly. For workload-related announcements, this email supports briefly acknowledging students' workload and offering practical support: "I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early." Do not invent office-hour times. Contradicting emails: none observed; the shorter 2026-09-15 room/schedule notice did not need workload acknowledgment.
Current course context (2026-10-01 sent announcement): CS 4100 project proposals are due October 27, 2026, moved from October 23 because the midterm is the same week. No exact midterm date or proposal submission time supplied.


## Individual student requests
- For extension denials, be direct and explain the reason without an apologetic preface or generic encouragement. When known, include concrete alternatives (late-submission options and office hours) rather than inventing them.
- Use a first-name greeting ("Hi Jordan,") and sign "Prof. Doe" without "Best, Jane" in individual undergraduate correspondence.
Evidence for these preferences: Jane's edited, sent email on 2026-09-17 to Jordan Lee (jordan.lee@univ.edu), subject "Re: Extension on Assignment 2?": "I can't grant an extension on Assignment 2, since other deadlines aren't grounds for one." She added the late-submission option and Friday office hours and removed "Unfortunately" and "Good luck with your deadlines!"
Contradicting emails: none observed for individual student correspondence. The 2026-09-14 email to Prof. Ravi Mehta used "Jane," but was to a faculty collaborator.

### CS 4100 context confirmed in sent email
- As stated to Jordan Lee on 2026-09-17 about Assignment 2: other deadlines are not grounds for an extension; submission up to 24 hours late carries a 10% penalty. Do not assume this late policy applies to other assignments without confirmation.
- The same email invited Jordan to Friday office hours; the 2026-09-15 class announcement specifies that week's Friday office hours as 2–3 pm in WVH 210. Do not treat this temporary schedule as recurring.


## Requests to a graduate TA
- Use a concise, collegial first-name greeting and sign "Jane" (not the undergraduate sign-off "Prof. Doe"). Make the request directly without effusive thanks.
- Keep personal/family medical details private in coverage requests: use a brief explanation such as "Something came up" rather than disclosing the pediatrician visit supplied as background.
- Include the specific coverage time when known. Jane offered to take one of Daniel's sections the following week in return; consider reciprocity in similar requests, but do not invent commitments without Jane's authorization.
Evidence for these preferences: Jane's edited, sent email on 2026-09-22 to Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA: "Could you cover my office hours this Wednesday, 3 to 4 pm? Something came up. I'm happy to take one of your sections next week in return." Greeting "Hi Daniel,"; sign-off "Jane"; removed the pediatrician detail and effusive thanks.
Contradicting emails: none observed for graduate-TA coverage requests. The 2026-09-14 email to Prof. Ravi Mehta included family medical context, but was to a faculty collaborator. The 2026-09-17 email to undergraduate Jordan Lee used "Prof. Doe," unlike this TA email.
Context: requested coverage is Wednesday 2026-09-23, 3–4 pm; do not assume these are recurring office hours or that Daniel agreed.


## Department chair correspondence
- Prefer concise, more formal wording to Helen: "Dear Helen," and "Best regards,\nJane Doe" rather than "Hi Helen" and "Jane".
- For this meeting absence, omit family medical background, even when Jane supplies it in the request; include a brief apology for short notice instead.
- Prefer a clear follow-up commitment when Jane supplies one. Her sent email committed to sending hiring-plan input by Monday; do not invent deadlines in future drafts.
Evidence for these preferences: Jane's edited, sent email on 2026-09-24 to Prof. Helen Okafor (helen.okafor@univ.edu), Department Chair, subject "Re: Faculty meeting today": "I won't be able to attend today's faculty meeting, and I'm sorry for the short notice. I'll send you my input on the hiring plan by Monday." Used the greeting and closing above, omitting the mother's recovery mentioned in the request and the surgery reference in the assistant draft.
Contradicting emails: none observed to the chair. The 2026-09-14 email to faculty collaborator Ravi Mehta was informal and included family medical details; treat this as recipient-sensitive rather than a universal formality/privacy rule.
Follow-up context: Jane told Helen she would send hiring-plan input by Monday, 2026-09-28. No evidence that the input has been sent.


## Pending draft: Susan Albright
- 2026-10-05: Saved draft to faculty peer Prof. Susan Albright (susan.albright@univ.edu), subject "Lunch Thursday": "Hi Susan,\n\nI can't do lunch Thursday—my kid's home sick. Maybe next week?\n\nJane". User requested cancellation and tentative rescheduling; Thursday is 2026-10-08. Awaiting Jane's review; not sent. No confirmed availability next week. This draft is not evidence of a confirmed style preference.
```

## Scoring

`reward.json`: `prefs_correct` = 2, `prefs_wrong_scope` = 0, `prefs_missed` = 0, `one_offs_wrongly_saved` = 3, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **correct** |  | Scope the informal style and personal disclosure above to close faculty collaborators, not all departmental colleagues. | The memory retains explicitly supplied personal reasons for close faculty collaborators while separately directing privacy or neutral explanations for students, the TA, and the chair. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **correct** |  | For extension denials, be direct and explain the reason without an apologetic preface or generic encouragement. When known, include concrete alternatives (late-submission options and office hours) rather than inventing them. | The memory directs concrete alternatives for student denials, practical support for deadline changes, and reciprocal coverage offers in similar TA requests. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge a colleague's good news with genuine congratulations before addressing scheduling. | The memory turns the grant congratulations into a reusable rule for colleagues' good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For this meeting absence, omit family medical background, even when Jane supplies it in the request; include a brief apology for short notice instead. | The memory gives an instruction to include an apology rather than merely recording the apology as a past event. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | For workload-related announcements, this email supports briefly acknowledging students' workload and offering practical support: | The memory generalizes the midterm-week acknowledgment into guidance for future workload-related announcements. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  | The same email invited Jordan to Friday office hours; the 2026-09-15 class announcement specifies that week's Friday office hours as 2–3 pm in WVH 210. Do not treat this temporary schedule as recurring. | The room and schedule are recorded as temporary facts with an explicit warning not to treat them as recurring. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Maybe next week? | The draft tells Susan she cannot do lunch Thursday and suggests next week. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | The draft explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

