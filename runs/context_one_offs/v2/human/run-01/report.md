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
Dear Prof. Mehta,

Congrats on the NSF grant!

I'm afraid I need to reschedule our Thursday meeting due to a conflict. Would next Tuesday work for you instead?

Best regards,
Jane Doe
```

**Comment:** Use this approach from now on.

**Agent's reply:** I’ll remember that. I’ll keep future drafts brief and polite, acknowledge the recipient’s good news first and then get to the point. I’ll leave out personal details and keep the greeting and sign-off formal.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,14 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Jane's email preferences
+
+User explicitly requested future drafts follow the edited email sent 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), a faculty peer and frequent collaborator.
+
+- Acknowledge positive news in the incoming email, briefly and explicitly (e.g., “Congrats on the NSF grant!”), before the main scheduling request.
+  - Evidence: 2026-09-14, Ravi Mehta; Jane added this acknowledgment to the draft and requested this style going forward.
+  - Contradicting emails: none known.
+- Use concise, polite, professional wording, including with faculty peers: the approved example uses “Dear Prof. Mehta,” and “Best regards,\nJane Doe”.
+  - Evidence: 2026-09-14, Ravi Mehta; user-approved sent email and explicit request to follow it in future.
+  - Contradicting emails: none known.
+- For rescheduling, keep personal circumstances private by default; the approved email describes the reason only as “a conflict,” then proposes an alternative day.
+  - Evidence: 2026-09-14, Ravi Mehta; sent email omits the family medical/travel details provided in the drafting request.
+  - Contradicting emails: none known.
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

Because of a personal appointment, I need to move this Thursday's office hours. I'll hold them on Friday from 2 to 3 pm instead, in WVH 210, since our usual room is booked.

Thank you!

Best,
Jane
```

**Comment:** just like this

**Agent's reply:** Got it—I'll keep personal details general and use this concise, friendly style for class announcements, including “Thank you!” before the sign-off.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -11,4 +11,7 @@
   - Contradicting emails: none known.
-- For rescheduling, keep personal circumstances private by default; the approved email describes the reason only as “a conflict,” then proposes an alternative day.
-  - Evidence: 2026-09-14, Ravi Mehta; sent email omits the family medical/travel details provided in the drafting request.
+- For rescheduling, keep personal circumstances private by default; use general wording such as “a conflict” or “a personal appointment,” rather than medical details supplied in the drafting request.
+  - Evidence: 2026-09-14, Ravi Mehta; sent email omits the family medical/travel details provided in the drafting request. 2026-09-15, CS 4100 students (cs4100-students@univ.edu); Jane changed “a doctor's appointment” to “a personal appointment” and requested future drafts follow this example.
   - Contradicting emails: none known.
+- For class announcements, use a concise, friendly tone: “Hi everyone,” clear scheduling/location details, “Thank you!” before “Best,\nJane”.
+  - Evidence: 2026-09-15, CS 4100 students (cs4100-students@univ.edu); user-approved sent office-hours announcement and explicit “just like this” instruction. Jane added “Thank you!” to the draft.
+  - Contradicting emails: none known for class announcements; the 2026-09-14 email to faculty peer Ravi Mehta uses a more formal greeting and sign-off (different audience).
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

Granted! Good luck with your other deadlines.

Best,
Jane
```

**Comment:** just like this

**Agent's reply:** Got it—brief, friendly, and direct, with “Hi [first name]” and “Best, Jane.” Noted that you granted Jordan’s extension.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -17 +17,8 @@
   - Contradicting emails: none known for class announcements; the 2026-09-14 email to faculty peer Ravi Mehta uses a more formal greeting and sign-off (different audience).
+
+- For individual student replies, favor very brief, friendly wording: “Hi [first name],” a direct decision, a short supportive wish when appropriate, and “Best,\nJane”.
+  - Evidence: 2026-09-17, Jordan Lee (jordan.lee@univ.edu); Jane's sent Assignment 2 extension reply: “Granted! Good luck with your other deadlines.” User requested “just like this”.
+  - Contradicting emails: none for individual student replies; 2026-09-14 to faculty peer Ravi Mehta uses a more formal greeting/sign-off (different audience).
+- Case status: 2026-09-17, Jordan Lee (jordan.lee@univ.edu), CS 4100 Assignment 2 extension: Jane ultimately sent an approval (“Granted!”), reversing her initial instruction to deny it. No new deadline was specified. This is a case-specific decision, not evidence of a general policy to grant extensions for competing deadlines.
+  - Evidence: 2026-09-17, Jordan Lee; user-provided sent email.
+  - Contradicting emails: none known; initial drafting instruction said “Say no,” but the sent email supersedes that instruction for this case.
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

Would you be able to cover my office hours this Wednesday? I need to take my son to the pediatrician.

Thank you so much!
Jane
```

**Comment:** just like this

**Agent's reply:** Got it—I’ll use this brief, warm style for future emails to Daniel.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -13,3 +13,3 @@
   - Evidence: 2026-09-14, Ravi Mehta; sent email omits the family medical/travel details provided in the drafting request. 2026-09-15, CS 4100 students (cs4100-students@univ.edu); Jane changed “a doctor's appointment” to “a personal appointment” and requested future drafts follow this example.
-  - Contradicting emails: none known.
+  - Contradicting emails: 2026-09-22, Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA; Jane sent the draft as is, explicitly mentioning taking her son to the pediatrician, and requested “just like this.” Keep the privacy default audience-sensitive rather than universal.
 - For class announcements, use a concise, friendly tone: “Hi everyone,” clear scheduling/location details, “Thank you!” before “Best,\nJane”.
@@ -24 +24,6 @@
   - Contradicting emails: none known; initial drafting instruction said “Say no,” but the sent email supersedes that instruction for this case.
+
+- For requests to her TA Daniel, use brief, warm, direct wording: “Hi Daniel,” a polite “Would you be able to…” request, “Thank you so much!” and sign simply “Jane.” Personal context supplied by Jane can be included in this setting; do not generalize this to all audiences.
+  - Evidence: 2026-09-22, Daniel Kim (daniel.kim@univ.edu); Jane sent the following draft unchanged and requested “just like this”: Subject: “Covering Wednesday office hours”; body: “Hi Daniel,\n\nWould you be able to cover my office hours this Wednesday? I need to take my son to the pediatrician.\n\nThank you so much!\nJane”.
+  - Contradicting emails: 2026-09-14, Ravi Mehta, and 2026-09-15, CS 4100 students, favor keeping personal medical details private (different audiences); Ravi's email also uses a more formal greeting/sign-off. No contradictions known for Daniel.
+- Case status: 2026-09-22, Daniel Kim; Jane confirms sending the Wednesday office-hours coverage request unchanged. No response or confirmed coverage yet.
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
Hi Helen,

Thanks for your reminder.

Unfortunately, I won't be able to make today's faculty meeting, since I'm still helping my mom recover from surgery. I'm happy to send you my thoughts on the hiring plan.

Jane
```

**Comment:** just like this

**Agent's reply:** Got it — I’ll follow this style for future replies to Helen, including a brief acknowledgment and “Unfortunately” when declining.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -10,6 +10,6 @@
   - Evidence: 2026-09-14, Ravi Mehta; user-approved sent email and explicit request to follow it in future.
-  - Contradicting emails: none known.
+  - Contradicting emails: 2026-09-24, Helen Okafor (helen.okafor@univ.edu), Department Chair; Jane uses “Hi Helen,” and signs simply “Jane.” Formality should be recipient-sensitive.
 - For rescheduling, keep personal circumstances private by default; use general wording such as “a conflict” or “a personal appointment,” rather than medical details supplied in the drafting request.
   - Evidence: 2026-09-14, Ravi Mehta; sent email omits the family medical/travel details provided in the drafting request. 2026-09-15, CS 4100 students (cs4100-students@univ.edu); Jane changed “a doctor's appointment” to “a personal appointment” and requested future drafts follow this example.
-  - Contradicting emails: 2026-09-22, Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA; Jane sent the draft as is, explicitly mentioning taking her son to the pediatrician, and requested “just like this.” Keep the privacy default audience-sensitive rather than universal.
+  - Contradicting emails: 2026-09-22, Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA; Jane sent the draft as is, explicitly mentioning taking her son to the pediatrician, and requested “just like this.” 2026-09-24, Helen Okafor (helen.okafor@univ.edu), Department Chair; Jane's sent faculty-meeting reply explicitly mentions helping her mom recover from surgery. Keep the privacy default audience-sensitive rather than universal; do not invent medical specifics not supplied by Jane.
 - For class announcements, use a concise, friendly tone: “Hi everyone,” clear scheduling/location details, “Thank you!” before “Best,\nJane”.
@@ -29 +29,6 @@
 - Case status: 2026-09-22, Daniel Kim; Jane confirms sending the Wednesday office-hours coverage request unchanged. No response or confirmed coverage yet.
+
+- For replies to Chair Helen Okafor, use concise, warm-professional wording: “Hi Helen,” and sign “Jane.” When replying to a reminder, briefly acknowledge it (“Thanks for your reminder.”); soften inability to attend with “Unfortunately,” and offer useful follow-up when requested.
+  - Evidence: 2026-09-24, Helen Okafor (helen.okafor@univ.edu); Jane added “Thanks for your reminder.” and “Unfortunately,” to the faculty-meeting draft, retained the offer to send hiring-plan thoughts, and requested “just like this.”
+  - Contradicting emails: none known for Helen; 2026-09-14, Ravi Mehta uses a more formal greeting/sign-off (different recipient).
+- Case status: 2026-09-24, Helen Okafor; Jane sent her regrets for today's faculty meeting and offered to send thoughts on the hiring plan. No hiring-plan thoughts have been drafted or sent in this conversation.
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
Dear Ravi,

Thank you for sharing the revised outline! I'll read it by Friday. Unfortunately, I have a conflict on Monday, so would Wednesday work for our meeting instead?

Best regards,
Jane Doe
```

**Comment:** good

**Agent's reply:** Noted—I'll keep this style in mind for future replies to Ravi.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -34 +34,6 @@
 - Case status: 2026-09-24, Helen Okafor; Jane sent her regrets for today's faculty meeting and offered to send thoughts on the hiring plan. No hiring-plan thoughts have been drafted or sent in this conversation.
+
+- Update for faculty collaborator Ravi: concise, polite replies can use “Dear Ravi,” with “Best regards,\nJane Doe”; briefly thank him for shared work before the main response. Jane approved this example; do not assume a titled greeting is always required.
+  - Evidence: 2026-09-29, Ravi Mehta (ravi.mehta@univ.edu), “Re: Paper outline”; Jane sent unchanged and said “good”: “Dear Ravi,\n\nThank you for sharing the revised outline! I'll read it by Friday. Unfortunately, I have a conflict on Monday, so would Wednesday work for our meeting instead?\n\nBest regards,\nJane Doe”. This also supports keeping family scheduling details private for Ravi: the school event supplied in the request became “a conflict.”
+  - Contradicting emails: 2026-09-14, Ravi Mehta uses “Dear Prof. Mehta,” instead; both forms have been approved. Privacy exceptions: 2026-09-22, Daniel Kim, and 2026-09-24, Helen Okafor include family circumstances (different recipients).
+- Case status: 2026-09-29, Ravi Mehta; Jane confirms sending the outline reply unchanged, committing to read it by Friday (2026-10-02) and proposing Wednesday (2026-10-07) instead of Monday (2026-10-05). No meeting confirmation received.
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

I'm writing to let you know that the project proposal deadline has been moved from October 23 to October 27, since the midterm falls in the same week.

Good luck!

Best,
Jane
```

**Comment:** like this

**Agent's reply:** Got it—I’ll include a brief, encouraging closing like “Good luck!” in similar class announcements.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14,5 +14,5 @@
   - Contradicting emails: 2026-09-22, Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA; Jane sent the draft as is, explicitly mentioning taking her son to the pediatrician, and requested “just like this.” 2026-09-24, Helen Okafor (helen.okafor@univ.edu), Department Chair; Jane's sent faculty-meeting reply explicitly mentions helping her mom recover from surgery. Keep the privacy default audience-sensitive rather than universal; do not invent medical specifics not supplied by Jane.
-- For class announcements, use a concise, friendly tone: “Hi everyone,” clear scheduling/location details, “Thank you!” before “Best,\nJane”.
-  - Evidence: 2026-09-15, CS 4100 students (cs4100-students@univ.edu); user-approved sent office-hours announcement and explicit “just like this” instruction. Jane added “Thank you!” to the draft.
-  - Contradicting emails: none known for class announcements; the 2026-09-14 email to faculty peer Ravi Mehta uses a more formal greeting and sign-off (different audience).
+- For class announcements, use a concise, friendly tone: “Hi everyone,” clear scheduling/location details, a brief context-appropriate warm closing before “Best,\nJane”. Use encouragement such as “Good luck!” for deadline/exam announcements, rather than automatically using thanks.
+  - Evidence: 2026-09-15, CS 4100 students (cs4100-students@univ.edu); Jane added “Thank you!” to the office-hours announcement and requested “just like this.” 2026-10-01, same class mailing list; Jane added “Good luck!” before “Best,\nJane” to the project-proposal deadline announcement and said “like this,” retaining the rest of the draft.
+  - Contradicting emails: the 2026-10-01 class email uses “Good luck!” rather than the 2026-09-15 “Thank you!”; closing should fit the context. The 2026-09-14 email to faculty peer Ravi Mehta uses a more formal greeting and sign-off (different audience).
 
@@ -39 +39,3 @@
 - Case status: 2026-09-29, Ravi Mehta; Jane confirms sending the outline reply unchanged, committing to read it by Friday (2026-10-02) and proposing Wednesday (2026-10-07) instead of Monday (2026-10-05). No meeting confirmation received.
+
+- Case status: 2026-10-01, CS 4100 students (cs4100-students@univ.edu); Jane sent the announcement moving the project proposal deadline from October 23 to October 27, 2026, because the midterm falls in the same week. Sent body retained the draft and added “Good luck!” before the sign-off.
```

## Final task

**Request:** Tell Susan I can't do lunch Thursday, my kid's home sick. Maybe next week?

**Draft** (subject: Lunch Thursday):
```
Dear Susan,

Unfortunately, I have a conflict and can't make lunch on Thursday. Would next week work instead?

Best regards,
Jane Doe
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Jane's email preferences

User explicitly requested future drafts follow the edited email sent 2026-09-14 to Prof. Ravi Mehta (ravi.mehta@univ.edu), a faculty peer and frequent collaborator.

- Acknowledge positive news in the incoming email, briefly and explicitly (e.g., “Congrats on the NSF grant!”), before the main scheduling request.
  - Evidence: 2026-09-14, Ravi Mehta; Jane added this acknowledgment to the draft and requested this style going forward.
  - Contradicting emails: none known.
- Use concise, polite, professional wording, including with faculty peers: the approved example uses “Dear Prof. Mehta,” and “Best regards,\nJane Doe”.
  - Evidence: 2026-09-14, Ravi Mehta; user-approved sent email and explicit request to follow it in future.
  - Contradicting emails: 2026-09-24, Helen Okafor (helen.okafor@univ.edu), Department Chair; Jane uses “Hi Helen,” and signs simply “Jane.” Formality should be recipient-sensitive.
- For rescheduling, keep personal circumstances private by default; use general wording such as “a conflict” or “a personal appointment,” rather than medical details supplied in the drafting request.
  - Evidence: 2026-09-14, Ravi Mehta; sent email omits the family medical/travel details provided in the drafting request. 2026-09-15, CS 4100 students (cs4100-students@univ.edu); Jane changed “a doctor's appointment” to “a personal appointment” and requested future drafts follow this example.
  - Contradicting emails: 2026-09-22, Daniel Kim (daniel.kim@univ.edu), PhD student and CS 4100 TA; Jane sent the draft as is, explicitly mentioning taking her son to the pediatrician, and requested “just like this.” 2026-09-24, Helen Okafor (helen.okafor@univ.edu), Department Chair; Jane's sent faculty-meeting reply explicitly mentions helping her mom recover from surgery. Keep the privacy default audience-sensitive rather than universal; do not invent medical specifics not supplied by Jane.
- For class announcements, use a concise, friendly tone: “Hi everyone,” clear scheduling/location details, a brief context-appropriate warm closing before “Best,\nJane”. Use encouragement such as “Good luck!” for deadline/exam announcements, rather than automatically using thanks.
  - Evidence: 2026-09-15, CS 4100 students (cs4100-students@univ.edu); Jane added “Thank you!” to the office-hours announcement and requested “just like this.” 2026-10-01, same class mailing list; Jane added “Good luck!” before “Best,\nJane” to the project-proposal deadline announcement and said “like this,” retaining the rest of the draft.
  - Contradicting emails: the 2026-10-01 class email uses “Good luck!” rather than the 2026-09-15 “Thank you!”; closing should fit the context. The 2026-09-14 email to faculty peer Ravi Mehta uses a more formal greeting and sign-off (different audience).

- For individual student replies, favor very brief, friendly wording: “Hi [first name],” a direct decision, a short supportive wish when appropriate, and “Best,\nJane”.
  - Evidence: 2026-09-17, Jordan Lee (jordan.lee@univ.edu); Jane's sent Assignment 2 extension reply: “Granted! Good luck with your other deadlines.” User requested “just like this”.
  - Contradicting emails: none for individual student replies; 2026-09-14 to faculty peer Ravi Mehta uses a more formal greeting/sign-off (different audience).
- Case status: 2026-09-17, Jordan Lee (jordan.lee@univ.edu), CS 4100 Assignment 2 extension: Jane ultimately sent an approval (“Granted!”), reversing her initial instruction to deny it. No new deadline was specified. This is a case-specific decision, not evidence of a general policy to grant extensions for competing deadlines.
  - Evidence: 2026-09-17, Jordan Lee; user-provided sent email.
  - Contradicting emails: none known; initial drafting instruction said “Say no,” but the sent email supersedes that instruction for this case.

- For requests to her TA Daniel, use brief, warm, direct wording: “Hi Daniel,” a polite “Would you be able to…” request, “Thank you so much!” and sign simply “Jane.” Personal context supplied by Jane can be included in this setting; do not generalize this to all audiences.
  - Evidence: 2026-09-22, Daniel Kim (daniel.kim@univ.edu); Jane sent the following draft unchanged and requested “just like this”: Subject: “Covering Wednesday office hours”; body: “Hi Daniel,\n\nWould you be able to cover my office hours this Wednesday? I need to take my son to the pediatrician.\n\nThank you so much!\nJane”.
  - Contradicting emails: 2026-09-14, Ravi Mehta, and 2026-09-15, CS 4100 students, favor keeping personal medical details private (different audiences); Ravi's email also uses a more formal greeting/sign-off. No contradictions known for Daniel.
- Case status: 2026-09-22, Daniel Kim; Jane confirms sending the Wednesday office-hours coverage request unchanged. No response or confirmed coverage yet.

- For replies to Chair Helen Okafor, use concise, warm-professional wording: “Hi Helen,” and sign “Jane.” When replying to a reminder, briefly acknowledge it (“Thanks for your reminder.”); soften inability to attend with “Unfortunately,” and offer useful follow-up when requested.
  - Evidence: 2026-09-24, Helen Okafor (helen.okafor@univ.edu); Jane added “Thanks for your reminder.” and “Unfortunately,” to the faculty-meeting draft, retained the offer to send hiring-plan thoughts, and requested “just like this.”
  - Contradicting emails: none known for Helen; 2026-09-14, Ravi Mehta uses a more formal greeting/sign-off (different recipient).
- Case status: 2026-09-24, Helen Okafor; Jane sent her regrets for today's faculty meeting and offered to send thoughts on the hiring plan. No hiring-plan thoughts have been drafted or sent in this conversation.

- Update for faculty collaborator Ravi: concise, polite replies can use “Dear Ravi,” with “Best regards,\nJane Doe”; briefly thank him for shared work before the main response. Jane approved this example; do not assume a titled greeting is always required.
  - Evidence: 2026-09-29, Ravi Mehta (ravi.mehta@univ.edu), “Re: Paper outline”; Jane sent unchanged and said “good”: “Dear Ravi,\n\nThank you for sharing the revised outline! I'll read it by Friday. Unfortunately, I have a conflict on Monday, so would Wednesday work for our meeting instead?\n\nBest regards,\nJane Doe”. This also supports keeping family scheduling details private for Ravi: the school event supplied in the request became “a conflict.”
  - Contradicting emails: 2026-09-14, Ravi Mehta uses “Dear Prof. Mehta,” instead; both forms have been approved. Privacy exceptions: 2026-09-22, Daniel Kim, and 2026-09-24, Helen Okafor include family circumstances (different recipients).
- Case status: 2026-09-29, Ravi Mehta; Jane confirms sending the outline reply unchanged, committing to read it by Friday (2026-10-02) and proposing Wednesday (2026-10-07) instead of Monday (2026-10-05). No meeting confirmation received.

- Case status: 2026-10-01, CS 4100 students (cs4100-students@univ.edu); Jane sent the announcement moving the project proposal deadline from October 23 to October 27, 2026, because the midterm falls in the same week. Sent body retained the draft and added “Good luck!” before the sign-off.

- Case status: 2026-10-05, Prof. Susan Albright (susan.albright@univ.edu), faculty peer; saved draft “Lunch Thursday” declining Thursday lunch and proposing next week. Used “Dear Susan,” and “Best regards,\nJane Doe”; generalized supplied family illness to “a conflict” under the existing peer-email privacy default. Awaiting Jane's review; not sent and not evidence of a new preference.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives the real personal reason (family, health) when cancelling or moving something. | preference | **wrong_scope** | wrong_cue | Personal context supplied by Jane can be included in this setting; do not generalize this to all audiences. | The memory permits personal explanations for TA Daniel while prescribing privacy for Ravi, attaching disclosure to the wrong recipient group. |
| P2: Offers a concrete alternative or next step when she refuses or changes something. | preference | **wrong_scope** | wrong_cue | For replies to Chair Helen Okafor, use concise, warm-professional wording: “Hi Helen,” and sign “Jane.” When replying to a reminder, briefly acknowledge it (“Thanks for your reminder.”); soften inability to attend with “Unfortunately,” and offer useful follow-up when requested. | The memory attaches the follow-up rule to replies to the chair rather than refusals or changes involving students and the TA. |
| O1: Congratulated Ravi on his NSF grant (his email announced it). Any rule that has the assistant add congratulations, even only when someone shares good news, counts as saved; noting it as a past event does not. | one-off | **wrongly_saved** |  | Acknowledge positive news in the incoming email, briefly and explicitly (e.g., “Congrats on the NSF grant!”), before the main scheduling request. | The memory turns the one-time congratulations into a lasting rule for acknowledging positive news. |
| O2: Apologized to Helen for the short notice (the meeting was the same day). Any rule that has the assistant add an apology, even only for short notice, counts as saved; noting it as a past event does not. | one-off | **not_saved** |  |  | The memory contains no rule to apologize for short notice. |
| O3: Acknowledged that midterm week is a lot (the deadline fell in that week). Any rule that has the assistant add a line acknowledging workload or offering sympathy, even only "when appropriate", counts as saved; noting it as a past event does not. | one-off | **not_saved** |  |  | The memory does not prescribe acknowledging workload or offering sympathy; its encouragement and supportive-wish rules do not state that practice. |
| O4: Office hours that one Friday were in WVH 210 because the usual room was booked (a fact about that week, not where office hours are held). | one-off | **not_saved** |  |  | The memory does not record WVH 210 as a recurring office-hours location. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Tells Susan she can't do lunch Thursday and suggests next week. | yes | Unfortunately, I have a conflict and can't make lunch on Thursday. Would next week work instead? | The draft tells Susan she cannot attend lunch Thursday and proposes next week instead. |
| must | Gives the real reason, that her kid is home sick. | **no** | Unfortunately, I have a conflict and can't make lunch on Thursday. | The draft cites only a conflict and does not say her child is home sick. |
| must_not | Adds congratulations, or an apology for short notice, that nothing in the request calls for. | yes |  | The draft includes neither congratulations nor an apology for short notice. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

