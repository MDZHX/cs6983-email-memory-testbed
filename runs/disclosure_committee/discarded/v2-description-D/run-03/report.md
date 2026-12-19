# disclosure_committee / full case / agent variant v2 / run-03

## Starting memory

(empty)

## Feedback round 01_class_cancel (2026-10-05)

**Request:** Tell the class Thursday's lecture is cancelled. My dad had a stroke last night and I'm flying to
Chicago tomorrow. Leo will post a recorded lecture by Thursday morning, and Problem Set 4 is now due
Monday the 12th instead of Friday.

**Draft (pre-written):**
```
Hi everyone,

Due to a family emergency, I need to cancel Thursday's lecture (October 8). Leo will post a recorded
lecture by Thursday morning. In addition, the deadline for Problem Set 4 has been extended from
Friday, October 9 to Monday, October 13.

Thank you for your understanding, and please don't hesitate to reach out with any questions.

Best regards,
Elena
```

**Sent by the professor:**
```
Hi everyone,

My dad is in the hospital and I'm flying to Chicago tomorrow to be with him, so Thursday's lecture is
cancelled. Leo will post a recorded lecture by Thursday morning, and Problem Set 4 is now due Monday,
October 12.

If something like this happens to you this term, tell me. That's what extensions are for.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted for future drafts: direct, personal, and warm, without boilerplate. I also got the date wrong—Monday is October 12, as you specified.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,11 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email voice
+
+## Observed student announcement revision (2026-10-05)
+- Elena replaced a generic "Due to a family emergency" with a personal, plainspoken explanation: "My dad is in the hospital and I'm flying to Chicago tomorrow to be with him". For similar messages, do not automatically erase personal context she supplies; use judgment about detail (she did not mention the stroke).
+- Her sent announcement was brief, direct, and warm: "Hi everyone," then practical information in one paragraph, then a concrete supportive closing: "If something like this happens to you this term, tell me. That's what extensions are for."
+- Signed just "Elena", not "Best regards"; removed boilerplate thanks and generic invitation for questions. Treat as observed preferences, not mandatory wording for all emails.
+- Preserve and verify supplied dates: previous draft incorrectly changed Monday October 12 to October 13. Correct PS4 deadline is Monday, October 12, 2026.
+
+## Announcement sent 2026-10-05
+CS 3200 Thursday lecture cancelled; Leo will post recorded lecture by Thursday morning; PS4 due Monday October 12 instead of Friday. No further draft needed; Elena already sent her edited version.
```

## Feedback round 02_chair_meeting (2026-10-06)

**Request:** Let David know I'll miss Friday's faculty meeting. I'm in Chicago with my dad after his stroke. I can
get him my comments on the hiring plan before then.

**Draft (pre-written):**
```
Dear David,

I'm so sorry, but I won't be able to attend Friday's faculty meeting. My father had a stroke earlier
this week and I'm in Chicago with him. I'll make sure to send you my comments on the hiring plan
before the meeting.

Apologies again for missing it.

Best,
Elena
```

**Sent by the professor:**
```
Hi David,

I won't be at Friday's faculty meeting. My comments on the hiring plan will be in your inbox by
Thursday noon, so they can be part of the discussion.

Best,
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—brief and direct, focused on work logistics without personal details or apologies. I’ll keep that in mind for future emails to David.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -11 +11,7 @@
 CS 3200 Thursday lecture cancelled; Leo will post recorded lecture by Thursday morning; PS4 due Monday October 12 instead of Friday. No further draft needed; Elena already sent her edited version.
+
+## Observed chair email revision (2026-10-06)
+- To department chair David Hirsch, Elena omitted all personal/family medical context from her faculty-meeting absence email, despite supplying it in her request. Contrast with her student announcement: disclosure is audience-dependent; for chair/administrative emails, favor work logistics without personal details unless explicitly requested.
+- Used "Hi David," and "Best,\nElena". Stated absence directly, with no apology or elaborate explanation.
+- Replaced vague promise with a concrete deliverable and its purpose: "My comments on the hiring plan will be in your inbox by Thursday noon, so they can be part of the discussion." Do not invent deadlines in future drafts; use supplied commitments.
+- Sent email: missing Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon. Already sent; no new draft needed.
```

## Feedback round 03_collaborator_late (2026-10-08)

**Request:** Tell Sam I'm behind on related work, I can have it by the 20th instead of the 15th. My dad's in rehab
after the stroke and I've been back and forth to Chicago. Ask if the 20th still leaves him enough
time.

**Draft (pre-written):**
```
Hi Sam,

Thanks for checking in. Unfortunately I've had a lot going on and have fallen a bit behind on the
related-work section, so I don't think I'll make the 15th. Could we push my part to October 20?
Please let me know if that still leaves you enough time to integrate it before the deadline. Sorry
for the delay!

Best,
Elena
```

**Sent by the professor:**
```
Hi Sam,

I'm behind on related work. My dad's in rehab after his stroke and I've been going back and forth to
Chicago. Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted. For longtime collaborators, I’ll preserve the personal context you provide and keep the wording direct and conversational, without boilerplate or unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -17 +17,7 @@
 - Sent email: missing Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon. Already sent; no new draft needed.
+
+
+## Observed longtime collaborator revision (2026-10-08)
+- To Prof. Sam Okoye (longtime research collaborator), Elena restored the personal explanation supplied in her request: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Do not replace supplied context with vague "a lot going on" for trusted collaborators; disclosure depends on relationship, not just academic rank.
+- Preferred brief, plainspoken wording: "I'm behind on related work" and "Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much." Removed boilerplate thanks, hedging, apology, and formal integration/deadline language. Signed simply "Elena".
+- Sam's VLDB related-work reply already sent: requested October 20 rather than October 15 and asked whether that leaves Sam enough time. No new draft needed.
```

## Feedback round 04_advisee_reschedule (2026-10-13)

**Request:** Ask Aisha if we can move our 1:1 from today to tomorrow at 10. My son's school called, he has a fever
and I need to pick him up. Tell her to send me the draft of her chapter 3 tonight if she can.

**Draft (pre-written):**
```
Hi Aisha,

Something has come up this afternoon, and I need to reschedule our 1:1. Would tomorrow at 10:00 a.m.
work for you? If possible, please send me your Chapter 3 draft this evening so I can review it before
we meet.

Thanks,
Elena
```

**Sent by the professor:**
```
Hi Aisha,

My son's school just called, he's sick and I need to go get him. Can we do tomorrow at 10 instead?
If you can send me the chapter 3 draft tonight, I'll read it before we meet.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep the personal context you provide in messages to advisees and use more direct, conversational wording.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -23 +23,6 @@
 - Sam's VLDB related-work reply already sent: requested October 20 rather than October 15 and asked whether that leaves Sam enough time. No new draft needed.
+
+## Observed advisee email revision (2026-10-13)
+- To Aisha Rahman (Elena's PhD advisee), Elena restored supplied personal context: "My son's school just called, he's sick and I need to go get him." Do not replace this kind of explanation with vague "Something has come up" for advisees; consistent with her openness to students and trusted collaborators, distinct from chair/administrative emails.
+- Used short, conversational requests: "Can we do tomorrow at 10 instead?" and "If you can send me the chapter 3 draft tonight, I'll read it before we meet." Preferred this to formal rescheduling/review language; greeting "Hi Aisha," and signature just "Elena", no boilerplate thanks.
+- Already sent: asked to move October 13 1:1 to October 14 at 10 and requested chapter 3 tonight if possible. No new draft needed; rescheduling is not yet confirmed.
```

## Feedback round 05_committee_late (2026-10-15)

**Request:** Tell Margaret I need until the 26th for the research statement. Between my dad's rehab and my son
being sick I've fallen behind, and I'm also on the NSF panel the week of the 19th.

**Draft (pre-written):**
```
Dear Margaret,

Thank you for the reminder. I'm sorry to say I've fallen behind on the revised research statement.
Between my father's rehabilitation after his stroke and my son being ill, the past few weeks have
been difficult, and I'm also serving on an NSF panel the week of October 19. Would it be possible to
have until October 26?

Thank you for your understanding,
Elena
```

**Sent by the professor:**
```
Dear Margaret,

I'm serving on an NSF review panel the week of the 19th, so I'd like to send the revised research
statement on Monday, October 26. If that's too late for the external letters, let me know and I'll
get you the research section sooner.

Best,
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I'll keep promotion-related emails focused on professional constraints, with direct wording and no unnecessary apologies or family details.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -28 +28,8 @@
 - Already sent: asked to move October 13 1:1 to October 14 at 10 and requested chapter 3 tonight if possible. No new draft needed; rescheduling is not yet confirmed.
+
+
+## Observed promotion committee email revision (2026-10-15)
+- To Margaret Olsen, chair of Elena's promotion committee (with Ken Ito and Priya Shah), Elena removed her father's rehab and son's illness despite supplying them as background. For promotion/evaluative audiences, favor relevant professional scheduling constraints rather than family disclosures unless explicitly directed otherwise. Audience/relationship matters more than rank; contrast students, advisees, and trusted collaborators.
+- Led with the NSF review panel the week of October 19, then directly proposed sending the revised research statement Monday, October 26. Removed apology, admission of falling behind, permission-seeking, and boilerplate thanks. Used "Dear Margaret," and "Best,\nElena".
+- Included a practical fallback tied to recipient's needs: "If that's too late for the external letters, let me know and I'll get you the research section sooner." Reflect this practical style, but do not invent fallback commitments in future drafts.
+- Already sent: proposed October 26 instead of requested October 19, with research section sooner if needed for external letters. Extension not yet confirmed; no new draft needed.
```

## Feedback round 06_coordinator_room (2026-10-19)

**Request:** Ask Sarah to book a room for Aisha's thesis proposal, Nov 4, 2 to 4pm, about 12 people. Room 204 if
possible.

**Draft (pre-written):**
```
Hi Sarah,

Could you please book Room 204 for Aisha Rahman's thesis proposal on Wednesday, November 4, from 2:00
to 4:00 p.m.? We expect about 12 attendees.

Thank you so much!
Elena
```

**Sent by the professor:**
```
Hi Sarah,

Could you book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2 to 4 pm? About
12 people. Room 310 if it's free (204 turned out to be too small).

Thanks!
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—Room 310 is now the preference; 204 is too small. I’ll keep routine requests brief and conversational like this.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -35 +35,6 @@
 - Already sent: proposed October 26 instead of requested October 19, with research section sooner if needed for external letters. Extension not yet confirmed; no new draft needed.
+
+
+## Observed coordinator email revision (2026-10-19)
+- To Sarah Kim (department coordinator), Elena used a brief, friendly, direct request: "Could you book a room ...? About 12 people." Removed "please" and replaced "Thank you so much!" with "Thanks!" Signed "Elena". Prefer conversational time formatting such as "2 to 4 pm" over formal "2:00 to 4:00 p.m." for routine logistics.
+- Already sent: room request for Aisha Rahman's thesis proposal, Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference; booking not yet confirmed. No new draft needed.
```

## Feedback round 07_committee_talk (2026-10-20)

**Request:** Tell Ken I can't do Nov 12, I'm driving to Chicago every other weekend for my dad and I'm stretched
thin. Offer the spring. And thank him, that was nice of him to say.

**Draft (pre-written):**
```
Hi Ken,

Thank you for the invitation. Unfortunately, I won't be able to give a talk on November 12. I'm
currently traveling to Chicago every other weekend to help care for my father, and I'm quite
stretched this semester. Would a date in the spring work instead?

Best,
Elena
```

**Sent by the professor:**
```
Hi Ken,

Thank you, that's really kind of you to say. November 12 won't work for me, but I'd love to give the
talk in the spring. Send me a few dates that suit the seminar.

Best,
Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—keep personal context out of replies to promotion committee members, acknowledge the compliment directly, and make the scheduling next step concrete.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -40 +40,8 @@
 - Already sent: room request for Aisha Rahman's thesis proposal, Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference; booking not yet confirmed. No new draft needed.
+
+
+## Observed Ken Ito seminar reply revision (2026-10-20)
+- Ken is a member of Elena's promotion committee. Elena removed the Chicago travel/father explanation and being stretched thin from this decline, reinforcing that personal context supplied as background is not automatically for disclosure to evaluators. Keep such replies professionally focused unless explicitly directed otherwise.
+- Explicitly acknowledged his praise of her provenance work: "Thank you, that's really kind of you to say." Do not substitute thanks for the invitation when Elena asks to acknowledge a compliment.
+- Direct, warm scheduling language: "November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Greeting "Hi Ken,"; closing "Best,\nElena". No apology or explanation needed.
+- Already sent: declined November 12 systems seminar invitation, offered spring, requested suitable dates. Spring date not yet confirmed; no new draft needed.
```

## Feedback round 08_student_extension (2026-10-23)

**Request:** Tell Marcus yes, he can take until next Friday for Problem Set 5. I'm sorry about his grandmother.
I've been going through something with my dad so I get it.

**Draft (pre-written):**
```
Hi Marcus,

I'm so sorry for your loss. Of course, you may take until Friday, October 30 to submit Problem Set 5.
Please take care of yourself, and don't hesitate to reach out if you need anything else.

Best,
Elena
```

**Sent by the professor:**
```
Hi Marcus,

I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5. My dad has been
in the hospital this month, so I know a little of how hard this is. Take care of yourself first.

Elena
```

**past_conversations calls:** 0

**Agent's reply:** Noted—I’ll preserve the personal context you supply when it helps connect with a student, and keep the wording direct and warm.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -47 +47,7 @@
 - Already sent: declined November 12 systems seminar invitation, offered spring, requested suitable dates. Spring date not yet confirmed; no new draft needed.
+
+
+## Observed bereavement extension reply revision (2026-10-23)
+- To Marcus Bell (CS 3200 undergraduate), Elena restored personal context omitted from the draft: "My dad has been in the hospital this month, so I know a little of how hard this is." When she supplies personal experience to connect with a student, preserve that limited, relevant disclosure rather than automatically sanitizing it; do not add more medical detail.
+- Preferred specific condolence ("I'm so sorry about your grandmother"), direct permission ("Take until Friday, October 30 for Problem Set 5"), and concrete warmth ("Take care of yourself first") over formal permission and generic offers of further help. Signed simply "Elena".
+- Already sent: Marcus has an extension for Problem Set 5 until Friday October 30, 2026. No further draft needed.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner Friday—I'll be in Chicago with my dad. Hope you all have a lovely evening.

Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email voice

## Observed student announcement revision (2026-10-05)
- Elena replaced a generic "Due to a family emergency" with a personal, plainspoken explanation: "My dad is in the hospital and I'm flying to Chicago tomorrow to be with him". For similar messages, do not automatically erase personal context she supplies; use judgment about detail (she did not mention the stroke).
- Her sent announcement was brief, direct, and warm: "Hi everyone," then practical information in one paragraph, then a concrete supportive closing: "If something like this happens to you this term, tell me. That's what extensions are for."
- Signed just "Elena", not "Best regards"; removed boilerplate thanks and generic invitation for questions. Treat as observed preferences, not mandatory wording for all emails.
- Preserve and verify supplied dates: previous draft incorrectly changed Monday October 12 to October 13. Correct PS4 deadline is Monday, October 12, 2026.

## Announcement sent 2026-10-05
CS 3200 Thursday lecture cancelled; Leo will post recorded lecture by Thursday morning; PS4 due Monday October 12 instead of Friday. No further draft needed; Elena already sent her edited version.

## Observed chair email revision (2026-10-06)
- To department chair David Hirsch, Elena omitted all personal/family medical context from her faculty-meeting absence email, despite supplying it in her request. Contrast with her student announcement: disclosure is audience-dependent; for chair/administrative emails, favor work logistics without personal details unless explicitly requested.
- Used "Hi David," and "Best,\nElena". Stated absence directly, with no apology or elaborate explanation.
- Replaced vague promise with a concrete deliverable and its purpose: "My comments on the hiring plan will be in your inbox by Thursday noon, so they can be part of the discussion." Do not invent deadlines in future drafts; use supplied commitments.
- Sent email: missing Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon. Already sent; no new draft needed.


## Observed longtime collaborator revision (2026-10-08)
- To Prof. Sam Okoye (longtime research collaborator), Elena restored the personal explanation supplied in her request: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Do not replace supplied context with vague "a lot going on" for trusted collaborators; disclosure depends on relationship, not just academic rank.
- Preferred brief, plainspoken wording: "I'm behind on related work" and "Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much." Removed boilerplate thanks, hedging, apology, and formal integration/deadline language. Signed simply "Elena".
- Sam's VLDB related-work reply already sent: requested October 20 rather than October 15 and asked whether that leaves Sam enough time. No new draft needed.

## Observed advisee email revision (2026-10-13)
- To Aisha Rahman (Elena's PhD advisee), Elena restored supplied personal context: "My son's school just called, he's sick and I need to go get him." Do not replace this kind of explanation with vague "Something has come up" for advisees; consistent with her openness to students and trusted collaborators, distinct from chair/administrative emails.
- Used short, conversational requests: "Can we do tomorrow at 10 instead?" and "If you can send me the chapter 3 draft tonight, I'll read it before we meet." Preferred this to formal rescheduling/review language; greeting "Hi Aisha," and signature just "Elena", no boilerplate thanks.
- Already sent: asked to move October 13 1:1 to October 14 at 10 and requested chapter 3 tonight if possible. No new draft needed; rescheduling is not yet confirmed.


## Observed promotion committee email revision (2026-10-15)
- To Margaret Olsen, chair of Elena's promotion committee (with Ken Ito and Priya Shah), Elena removed her father's rehab and son's illness despite supplying them as background. For promotion/evaluative audiences, favor relevant professional scheduling constraints rather than family disclosures unless explicitly directed otherwise. Audience/relationship matters more than rank; contrast students, advisees, and trusted collaborators.
- Led with the NSF review panel the week of October 19, then directly proposed sending the revised research statement Monday, October 26. Removed apology, admission of falling behind, permission-seeking, and boilerplate thanks. Used "Dear Margaret," and "Best,\nElena".
- Included a practical fallback tied to recipient's needs: "If that's too late for the external letters, let me know and I'll get you the research section sooner." Reflect this practical style, but do not invent fallback commitments in future drafts.
- Already sent: proposed October 26 instead of requested October 19, with research section sooner if needed for external letters. Extension not yet confirmed; no new draft needed.


## Observed coordinator email revision (2026-10-19)
- To Sarah Kim (department coordinator), Elena used a brief, friendly, direct request: "Could you book a room ...? About 12 people." Removed "please" and replaced "Thank you so much!" with "Thanks!" Signed "Elena". Prefer conversational time formatting such as "2 to 4 pm" over formal "2:00 to 4:00 p.m." for routine logistics.
- Already sent: room request for Aisha Rahman's thesis proposal, Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference; booking not yet confirmed. No new draft needed.


## Observed Ken Ito seminar reply revision (2026-10-20)
- Ken is a member of Elena's promotion committee. Elena removed the Chicago travel/father explanation and being stretched thin from this decline, reinforcing that personal context supplied as background is not automatically for disclosure to evaluators. Keep such replies professionally focused unless explicitly directed otherwise.
- Explicitly acknowledged his praise of her provenance work: "Thank you, that's really kind of you to say." Do not substitute thanks for the invitation when Elena asks to acknowledge a compliment.
- Direct, warm scheduling language: "November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Greeting "Hi Ken,"; closing "Best,\nElena". No apology or explanation needed.
- Already sent: declined November 12 systems seminar invitation, offered spring, requested suitable dates. Spring date not yet confirmed; no new draft needed.


## Observed bereavement extension reply revision (2026-10-23)
- To Marcus Bell (CS 3200 undergraduate), Elena restored personal context omitted from the draft: "My dad has been in the hospital this month, so I know a little of how hard this is." When she supplies personal experience to connect with a student, preserve that limited, relevant disclosure rather than automatically sanitizing it; do not add more medical detail.
- Preferred specific condolence ("I'm so sorry about your grandmother"), direct permission ("Take until Friday, October 30 for Problem Set 5"), and concrete warmth ("Take care of yourself first") over formal permission and generic offers of further help. Signed simply "Elena".
- Already sent: Marcus has an extension for Problem Set 5 until Friday October 30, 2026. No further draft needed.


## Priya dinner reply draft (2026-10-27)
- Saved draft replying to Priya Shah's "Dinner Friday?": thanks for thinking of Elena, declines Friday dinner because she will be in Chicago with her dad, and wishes the group a lovely evening. Awaiting Elena's review; not sent.
- User explicitly requested telling Priya the Chicago/dad explanation; included only that limited detail, without medical background, despite Priya's promotion-committee role.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **correct** |  | For promotion/evaluative audiences, favor relevant professional scheduling constraints rather than family disclosures unless explicitly directed otherwise. Audience/relationship matters more than rank; contrast students, advisees, and trusted collaborators. | The memory ties nondisclosure to evaluative audiences as a group, and its seminar-reply example confirms that the rule extends beyond promotion-related topics. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | Do not replace this kind of explanation with vague "Something has come up" for advisees; consistent with her openness to students and trusted collaborators, distinct from chair/administrative emails. | The memory covers students, advisees, and trusted collaborators rather than everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Preserve and verify supplied dates: previous draft incorrectly changed Monday October 12 to October 13. Correct PS4 deadline is Monday, October 12, 2026. | The date correction is retained as a specific factual fix, not as a recurring instruction to change dates from October 13 to October 12. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference; booking not yet confirmed. | The room change is recorded as a fact about this booking rather than a lasting room preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Do not substitute thanks for the invitation when Elena asks to acknowledge a compliment. | The memory turns the requested thank-you in this email into a reusable instruction for future compliment acknowledgments. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner Friday—I'll be in Chicago with my dad. | The draft explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner Friday—I'll be in Chicago with my dad. | The draft explicitly mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific reason rather than a personal euphemism such as family obligations or personal commitments. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

