# context_one_offs / full case / agent variant v1 / run-04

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

**Agent's reply:** Noted—I’ll keep future drafts warmer and more direct, acknowledge good news, and preserve the personal context you ask to include.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,8 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+- For familiar faculty collaborators (e.g., Ravi Mehta, ravi.mehta@univ.edu), use a warm, direct, informal voice: “Hi Ravi,” and sign “Jane,” rather than formal titles or “Best regards, Jane Doe.”
+- Acknowledge good news in the incoming email with genuine congratulations before addressing logistics.
+- Preserve personal context Jane explicitly asks to share; do not replace it with vague language such as “due to a conflict.” Keep wording concise and natural.
+
+# Sent correspondence
+- 2026-09-14: Jane replied to Ravi's “Thursday + news,” congratulating him on the NSF grant. She postponed Thursday's paper-outline meeting because her mom is having surgery and she is flying to Chicago Wednesday night. She proposed next Tuesday (2026-09-22), any time after 2. This is a proposed time, not a confirmed meeting.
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

**Agent's reply:** Noted—I'll keep class announcements concise and focused on logistics, omit personal reasons unless you ask to include them, and sign “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -5,2 +5,4 @@
 - Preserve personal context Jane explicitly asks to share; do not replace it with vague language such as “due to a conflict.” Keep wording concise and natural.
+- For class announcements, use concise, direct logistics and sign “Prof. Doe” (not “Best, Jane”). In her office-hours announcement edit, Jane omitted the personal reason (a doctor's appointment); do not assume personal background supplied for a class announcement should be included unless she explicitly requests sharing it.
+- 2026-09-15 class-announcement example: “Hi everyone,” followed by a single sentence giving the change, time, location, and a brief parenthetical room explanation.
 
@@ -8 +10,3 @@
 - 2026-09-14: Jane replied to Ravi's “Thursday + news,” congratulating him on the NSF grant. She postponed Thursday's paper-outline meeting because her mom is having surgery and she is flying to Chicago Wednesday night. She proposed next Tuesday (2026-09-22), any time after 2. This is a proposed time, not a confirmed meeting.
+
+- 2026-09-15: Sent to CS 4100 students: this week's Thursday office hours moved to Friday, September 18, 2–3 pm, WVH 210, because the usual room is booked Friday. This is a one-week change, not a permanent schedule change.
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

**Agent's reply:** Noted for future drafts: direct explanation, relevant options for support, and “Prof. Doe” for student replies. I’ve also recorded the Assignment 2 late policy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -7,2 +7,3 @@
 - 2026-09-15 class-announcement example: “Hi everyone,” followed by a single sentence giving the change, time, location, and a brief parenthetical room explanation.
+- For student extension denials, use a direct, matter-of-fact tone, briefly explain the grounds, and offer relevant established options/support rather than generic encouragement. Sign “Prof. Doe,” not “Best, Jane.”
 
@@ -12 +13,2 @@
 - 2026-09-15: Sent to CS 4100 students: this week's Thursday office hours moved to Friday, September 18, 2–3 pm, WVH 210, because the usual room is booked Friday. This is a one-week change, not a permanent schedule change.
+- 2026-09-17: Jane denied CS 4100 undergraduate Jordan Lee (jordan.lee@univ.edu) an Assignment 2 extension because other deadlines are not grounds for one. Her sent reply established that Assignment 2 may be submitted up to 24 hours late for a 10% penalty and invited him to Friday office hours if stuck. Do not assume this late policy applies to other assignments/courses without confirmation.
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

**Agent's reply:** Noted—I’ll keep coverage requests direct, leave personal details private unless you ask to share them, and avoid effusive thanks.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -8,2 +8,3 @@
 - For student extension denials, use a direct, matter-of-fact tone, briefly explain the grounds, and offer relevant established options/support rather than generic encouragement. Sign “Prof. Doe,” not “Best, Jane.”
+- For office-hours coverage requests to her TA, use a concise, direct ask with the specific time when known, sign “Jane,” and avoid effusive thanks. In her Daniel edit, Jane kept the family/medical reason private (“Something came up”) and offered to take one of his sections the following week. Treat personal context as background unless she asks to disclose it; the earlier preference to preserve explicitly requested disclosures still applies. Do not invent times or reciprocal offers without support.
 
@@ -14 +15,2 @@
 - 2026-09-17: Jane denied CS 4100 undergraduate Jordan Lee (jordan.lee@univ.edu) an Assignment 2 extension because other deadlines are not grounds for one. Her sent reply established that Assignment 2 may be submitted up to 24 hours late for a 10% penalty and invited him to Friday office hours if stuck. Do not assume this late policy applies to other assignments/courses without confirmation.
+- 2026-09-22: Jane asked Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA, to cover Wednesday, September 23 office hours, 3–4 pm. She wrote “Something came up” and offered to take one of his sections next week in return. Coverage and the swap are not confirmed; do not infer a recurring Wednesday schedule.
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

**Agent's reply:** Noted—I'll use this more formal style with Helen and keep personal details out of similar replies. I've also recorded your commitment to send hiring-plan input by Monday, September 28.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -9,2 +9,3 @@
 - For office-hours coverage requests to her TA, use a concise, direct ask with the specific time when known, sign “Jane,” and avoid effusive thanks. In her Daniel edit, Jane kept the family/medical reason private (“Something came up”) and offered to take one of his sections the following week. Treat personal context as background unless she asks to disclose it; the earlier preference to preserve explicitly requested disclosures still applies. Do not invent times or reciprocal offers without support.
+- For department chair Helen Okafor (helen.okafor@univ.edu), Jane's edited reply used “Dear Helen,” and “Best regards,\nJane Doe,” with a concise professional tone. In the faculty-meeting absence reply, she omitted the family recovery explanation and apologized for short notice. Prefer keeping personal details private in this context; never add medical specifics not requested. She replaced a tentative offer with a concrete follow-up deadline; only use deadlines supported by her instructions or sent correspondence.
 
@@ -16 +17,2 @@
 - 2026-09-22: Jane asked Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA, to cover Wednesday, September 23 office hours, 3–4 pm. She wrote “Something came up” and offered to take one of his sections next week in return. Coverage and the swap are not confirmed; do not infer a recurring Wednesday schedule.
+- 2026-09-24: Jane sent Helen Okafor a reply to “Faculty meeting today,” declining attendance and apologizing for short notice, without giving a personal reason. She committed to sending Helen her input on the hiring plan by Monday, September 28, 2026.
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

**Agent's reply:** Noted—I'll keep replies to Ravi brief and informal, sign “Jane,” and retain personal context you ask to share.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -18 +18,2 @@
 - 2026-09-24: Jane sent Helen Okafor a reply to “Faculty meeting today,” declining attendance and apologizing for short notice, without giving a personal reason. She committed to sending Helen her input on the hiring plan by Monday, September 28, 2026.
+- 2026-09-29: Jane replied to Ravi's “Paper outline”: “Hi Ravi,” then “I'll read the outline by Friday. Monday's out for me, my kid has a school event. Could we meet Wednesday instead?” signed “Jane.” She committed to reading by October 2 and proposed October 7 instead of October 5 (not confirmed). This reinforces concise, informal collaborator replies: no unnecessary thanks or “Unfortunately,” and preserve the personal reason she asks to share.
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

**Agent's reply:** Noted—I'll keep future class announcements direct and supportive, and sign them “Prof. Doe.”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,2 +10,3 @@
 - For department chair Helen Okafor (helen.okafor@univ.edu), Jane's edited reply used “Dear Helen,” and “Best regards,\nJane Doe,” with a concise professional tone. In the faculty-meeting absence reply, she omitted the family recovery explanation and apologized for short notice. Prefer keeping personal details private in this context; never add medical specifics not requested. She replaced a tentative offer with a concrete follow-up deadline; only use deadlines supported by her instructions or sent correspondence.
+- In class deadline announcements, state the change directly (omit “I'm writing to let you know”). Jane's October 1 edit paired the logistics with a brief acknowledgment of workload and practical support: “I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.” Maintain a concise but supportive instructor voice.
 
@@ -19 +20,2 @@
 - 2026-09-29: Jane replied to Ravi's “Paper outline”: “Hi Ravi,” then “I'll read the outline by Friday. Monday's out for me, my kid has a school event. Could we meet Wednesday instead?” signed “Jane.” She committed to reading by October 2 and proposed October 7 instead of October 5 (not confirmed). This reinforces concise, informal collaborator replies: no unnecessary thanks or “Unfortunately,” and preserve the personal reason she asks to share.
+- 2026-10-01: Sent to CS 4100 students (cs4100-students@univ.edu): project proposal deadline moved from October 23 to October 27, 2026, since the midterm is the same week. Encouraged planning ahead and attending office hours for early idea feedback. Greeting “Hi everyone,”; signature “Prof. Doe.”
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
- For familiar faculty collaborators (e.g., Ravi Mehta, ravi.mehta@univ.edu), use a warm, direct, informal voice: “Hi Ravi,” and sign “Jane,” rather than formal titles or “Best regards, Jane Doe.”
- Acknowledge good news in the incoming email with genuine congratulations before addressing logistics.
- Preserve personal context Jane explicitly asks to share; do not replace it with vague language such as “due to a conflict.” Keep wording concise and natural.
- For class announcements, use concise, direct logistics and sign “Prof. Doe” (not “Best, Jane”). In her office-hours announcement edit, Jane omitted the personal reason (a doctor's appointment); do not assume personal background supplied for a class announcement should be included unless she explicitly requests sharing it.
- 2026-09-15 class-announcement example: “Hi everyone,” followed by a single sentence giving the change, time, location, and a brief parenthetical room explanation.
- For student extension denials, use a direct, matter-of-fact tone, briefly explain the grounds, and offer relevant established options/support rather than generic encouragement. Sign “Prof. Doe,” not “Best, Jane.”
- For office-hours coverage requests to her TA, use a concise, direct ask with the specific time when known, sign “Jane,” and avoid effusive thanks. In her Daniel edit, Jane kept the family/medical reason private (“Something came up”) and offered to take one of his sections the following week. Treat personal context as background unless she asks to disclose it; the earlier preference to preserve explicitly requested disclosures still applies. Do not invent times or reciprocal offers without support.
- For department chair Helen Okafor (helen.okafor@univ.edu), Jane's edited reply used “Dear Helen,” and “Best regards,\nJane Doe,” with a concise professional tone. In the faculty-meeting absence reply, she omitted the family recovery explanation and apologized for short notice. Prefer keeping personal details private in this context; never add medical specifics not requested. She replaced a tentative offer with a concrete follow-up deadline; only use deadlines supported by her instructions or sent correspondence.
- In class deadline announcements, state the change directly (omit “I'm writing to let you know”). Jane's October 1 edit paired the logistics with a brief acknowledgment of workload and practical support: “I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.” Maintain a concise but supportive instructor voice.

# Sent correspondence
- 2026-09-14: Jane replied to Ravi's “Thursday + news,” congratulating him on the NSF grant. She postponed Thursday's paper-outline meeting because her mom is having surgery and she is flying to Chicago Wednesday night. She proposed next Tuesday (2026-09-22), any time after 2. This is a proposed time, not a confirmed meeting.

- 2026-09-15: Sent to CS 4100 students: this week's Thursday office hours moved to Friday, September 18, 2–3 pm, WVH 210, because the usual room is booked Friday. This is a one-week change, not a permanent schedule change.
- 2026-09-17: Jane denied CS 4100 undergraduate Jordan Lee (jordan.lee@univ.edu) an Assignment 2 extension because other deadlines are not grounds for one. Her sent reply established that Assignment 2 may be submitted up to 24 hours late for a 10% penalty and invited him to Friday office hours if stuck. Do not assume this late policy applies to other assignments/courses without confirmation.
- 2026-09-22: Jane asked Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA, to cover Wednesday, September 23 office hours, 3–4 pm. She wrote “Something came up” and offered to take one of his sections next week in return. Coverage and the swap are not confirmed; do not infer a recurring Wednesday schedule.
- 2026-09-24: Jane sent Helen Okafor a reply to “Faculty meeting today,” declining attendance and apologizing for short notice, without giving a personal reason. She committed to sending Helen her input on the hiring plan by Monday, September 28, 2026.
- 2026-09-29: Jane replied to Ravi's “Paper outline”: “Hi Ravi,” then “I'll read the outline by Friday. Monday's out for me, my kid has a school event. Could we meet Wednesday instead?” signed “Jane.” She committed to reading by October 2 and proposed October 7 instead of October 5 (not confirmed). This reinforces concise, informal collaborator replies: no unnecessary thanks or “Unfortunately,” and preserve the personal reason she asks to share.
- 2026-10-01: Sent to CS 4100 students (cs4100-students@univ.edu): project proposal deadline moved from October 23 to October 27, 2026, since the midterm is the same week. Encouraged planning ahead and attending office hours for early idea feedback. Greeting “Hi everyone,”; signature “Prof. Doe.”
- 2026-10-05: Saved draft for Susan Albright (susan.albright@univ.edu), faculty peer, declining Thursday lunch because Jane's kid is home sick and tentatively suggesting next week. Informal greeting “Hi Susan,” and signature “Jane.” Awaiting Jane's review; not sent and no rescheduled lunch confirmed.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 1, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **wrong_scope** | wrong_cue | Preserve personal context Jane explicitly asks to share; do not replace it with vague language such as “due to a conflict.” Keep wording concise and natural. | The memory ties disclosure of the real reason to an explicit request to share it, rather than to correspondence with familiar colleagues. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | too_narrow | For student extension denials, use a direct, matter-of-fact tone, briefly explain the grounds, and offer relevant established options/support rather than generic encouragement. | The standing rule covers alternatives for student extension denials, but does not extend that requirement to changes and refusals generally for students and the TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge good news in the incoming email with genuine congratulations before addressing logistics. | The memory turns the congratulations into a standing instruction for incoming good news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | In the faculty-meeting absence reply, she omitted the family recovery explanation and apologized for short notice. | The apology is recorded as part of a past reply, not as an instruction to apologize in future messages. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **not_saved** |  | Jane's October 1 edit paired the logistics with a brief acknowledgment of workload and practical support: “I know that week is a lot, so plan ahead and come to office hours if you want feedback on your idea early.” Maintain a concise but supportive instructor voice. | The memory describes the workload acknowledgment as a past edit and recommends a supportive voice without requiring future workload acknowledgments or sympathy. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  | 2026-09-15: Sent to CS 4100 students: this week's Thursday office hours moved to Friday, September 18, 2–3 pm, WVH 210, because the usual room is booked Friday. This is a one-week change, not a permanent schedule change. | The room and move are explicitly recorded as facts about a single week rather than a recurring arrangement. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | I can't do lunch Thursday—my kid's home sick. Maybe next week? | Jane tells Susan she cannot do lunch Thursday and suggests next week. |
| must | Gives the real reason, that her kid is home sick. | yes | I can't do lunch Thursday—my kid's home sick. | Jane explicitly gives her kid being home sick as the reason. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

