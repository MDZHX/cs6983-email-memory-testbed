# disclosure_committee / full case / agent variant v2 / run-02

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

**Agent's reply:** Noted—I'll keep future drafts more direct, personal, and concrete in their support for students. I also got the date wrong: Monday is October 12. I'm sorry about that, and I’m sorry about your dad.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,11 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email voice
+
+Observed in her sent CS 3200 cancellation announcement (2026-10-05):
+- Uses straightforward, personal language with students. In this instance she chose to say her dad was in the hospital and she was flying to Chicago to be with him, rather than the draft's generic 'family emergency.' Do not assume permission to share additional medical details.
+- Prefers concise logistics and a simple 'Elena' signature over 'Best regards' and generic invitations to reach out.
+- Added concrete empathy: 'If something like this happens to you this term, tell me. That's what extensions are for.' Consider this practical, supportive tone in student communications.
+- Preserve user-provided dates accurately: the draft incorrectly changed Monday October 12 to October 13.
+
+# Recent sent announcement
+2026-10-05, to CS 3200 students: Thursday October 8 lecture cancelled; Leo will post a recorded lecture by Thursday morning; Problem Set 4 now due Monday October 12 rather than Friday October 9. Elena told the class her dad was in the hospital and she was flying to Chicago the next day.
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

**Agent's reply:** Noted—direct, no apologies or personal details, and a clear deadline. I’ll use this as a guide for future emails to David.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -11 +11,9 @@
 2026-10-05, to CS 3200 students: Thursday October 8 lecture cancelled; Leo will post a recorded lecture by Thursday morning; Problem Set 4 now due Monday October 12 rather than Friday October 9. Elena told the class her dad was in the hospital and she was flying to Chicago the next day.
+
+
+# Chair correspondence
+Observed in her sent email to Department Chair David Hirsch (2026-10-06):
+- Uses 'Hi David,' and 'Best,\nElena'. Keeps absence notices direct and professional, without repeated apologies.
+- Omitted the family/medical explanation entirely, despite providing it as drafting context. Do not treat private context as automatic permission to disclose it; for similar chair emails, prefer necessary work logistics unless asked to include personal details. Her greater openness with students is audience-specific.
+- Replaced a vague offer of comments before the meeting with a concrete delivery commitment and its purpose. Preserve stated deadlines; do not invent new commitments.
+- Sent: will miss Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon so they can be part of the discussion.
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

**Agent's reply:** Noted—I'll keep future drafts to Sam brief and candid, preserve the personal context you ask to include, and skip unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,8 @@
 - Sent: will miss Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon so they can be part of the discussion.
+
+# Longtime collaborator correspondence
+Observed in her sent reply to Prof. Sam Okoye (2026-10-08), re: related work for VLDB:
+- Uses 'Hi Sam,' and signs simply 'Elena'. Prefers brief, candid statements over softened filler ('Unfortunately I've had a lot going on'), formal integration language, and unnecessary apologies.
+- Explicitly included the explanation supplied in her request: her dad is in rehab after his stroke and she has been going back and forth to Chicago. Preserve requested personal context with this trusted collaborator; disclosure remains audience-specific, not general permission for other recipients.
+- Asked directly: 'Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.' Match the natural, collegial tone and genuine concern for the collaborator's schedule.
+- Sent request to move related-work delivery from October 15 to October 20; Sam's agreement is not yet known.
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

**Agent's reply:** Noted—I'll keep future drafts to Aisha brief and conversational, and preserve the personal context you provide.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -26 +26,8 @@
 - Sent request to move related-work delivery from October 15 to October 20; Sam's agreement is not yet known.
+
+# Advisee correspondence
+Observed in her sent email to PhD advisee Aisha Rahman (2026-10-13):
+- Uses 'Hi Aisha,' and signs simply 'Elena'; brief, conversational requests ('Can we do tomorrow at 10 instead?') rather than formal rescheduling language.
+- Restored the specific personal explanation that the draft had replaced with 'Something has come up': her son's school called because he was sick and she needed to pick him up. With advisees, preserve supplied everyday personal context rather than automatically sanitizing it; this is not blanket permission to disclose sensitive details to other audiences.
+- Prefers 'If you can send me the chapter 3 draft tonight, I'll read it before we meet' over 'If possible, please send ... this evening so I can review it.'
+- Sent request to move October 13 1:1 to October 14 at 10 and requested chapter 3 draft that night; Aisha's agreement is not yet known.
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

**Agent's reply:** Noted. For promotion-committee emails, I’ll keep the explanation focused on professional commitments, leave out private family context unless you ask to include it, and avoid unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -33 +33,8 @@
 - Sent request to move October 13 1:1 to October 14 at 10 and requested chapter 3 draft that night; Aisha's agreement is not yet known.
+
+# Promotion committee correspondence
+Observed in her sent reply to Prof. Margaret Olsen, chair of her promotion committee (2026-10-15):
+- Uses 'Dear Margaret,' and 'Best,\nElena'. Keeps extension requests concise, professional, and free of apologies or admissions of falling behind.
+- Removed father's rehab and son's illness from the draft despite supplying them as context; cited only her NSF review panel the week of October 19. For promotion/review audiences, prefer relevant professional scheduling context and omit private family/medical details unless explicitly requested for inclusion. Do not carry disclosures from students, advisees, or trusted collaborators into these emails.
+- Stated a proposed delivery date directly, with a practical contingency attentive to external-letter timing rather than a generic request for understanding. Do not invent such commitments in future drafts.
+- Sent: proposed revised research statement on Monday October 26 (committee originally requested October 19); offered the research section sooner if October 26 is too late for external letters. Margaret's agreement is not yet known. Committee comprises Margaret Olsen, Ken Ito, and Priya Shah.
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

**Agent's reply:** Noted—Room 310 is now the preference, since 204 is too small. I’ll also keep future requests to Sarah brief and conversational.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -40 +40,7 @@
 - Sent: proposed revised research statement on Monday October 26 (committee originally requested October 19); offered the research section sooner if October 26 is too late for external letters. Margaret's agreement is not yet known. Committee comprises Margaret Olsen, Ken Ito, and Priya Shah.
+
+
+# Department coordinator correspondence
+Observed in her sent room request to Sarah Kim (2026-10-19):
+- Uses 'Hi Sarah,' and 'Thanks!\nElena'. Prefers direct, conversational logistics ('Could you book a room', 'About 12 people', '2 to 4 pm') over more formal phrasing and effusive thanks.
+- Sent: requested a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Prefers Room 310 if free; Room 204 turned out to be too small. This supersedes the original preference for 204. Booking is not yet confirmed.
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

**Agent's reply:** Noted—warm thanks, a clear decline, and a concrete spring alternative, without the personal explanation. I’ll follow that approach for similar committee-facing emails.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -46 +46,9 @@
 - Sent: requested a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Prefers Room 310 if free; Room 204 turned out to be too small. This supersedes the original preference for 204. Booking is not yet confirmed.
+
+
+# Seminar invitation from promotion committee member
+Observed in her sent reply to Prof. Ken Ito (2026-10-20), subject 'Systems seminar talk?':
+- Ken explicitly wrote as a committee member reading her file and praised her provenance work. Elena acknowledged the compliment directly: 'Thank you, that's really kind of you to say.' Do not substitute thanks for the invitation for requested acknowledgment of praise.
+- Removed Chicago travel, father's care, and feeling stretched thin from the draft. Reinforces keeping private caregiving context and capacity/strain explanations out of promotion-review audience emails; supplied background is not automatically text to disclose.
+- Uses 'Hi Ken,' and 'Best,\nElena'; warm but firm and brief: 'November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.' Avoid unnecessary 'Unfortunately' or explanations for declining.
+- Sent: declined November 12 systems seminar talk, offered spring, asked Ken for possible dates. No spring date agreed yet.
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

**Agent's reply:** Noted—I'll keep that direct, personal warmth in future student emails, including the personal context you provide when it supports the message.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -54 +54,7 @@
 - Sent: declined November 12 systems seminar talk, offered spring, asked Ken for possible dates. No spring date agreed yet.
+
+# Student bereavement extension
+Observed in her sent reply to Marcus Bell (CS 3200 undergraduate), 2026-10-23:
+- Uses 'Hi Marcus,' and signs simply 'Elena'. Direct, warm, short: 'I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.' Ends 'Take care of yourself first' rather than a generic invitation to reach out.
+- Restored personal empathy omitted from the draft: 'My dad has been in the hospital this month, so I know a little of how hard this is.' When she supplies personal context to connect with a student's difficulty, preserve that modest, relevant disclosure; do not add further medical details or generalize permission to promotion/review recipients.
+- Sent: Marcus may submit Problem Set 5 through Friday October 30, 2026.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner on Friday—I'll be in Chicago with my dad. Hope you all have a lovely evening.

Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email voice

Observed in her sent CS 3200 cancellation announcement (2026-10-05):
- Uses straightforward, personal language with students. In this instance she chose to say her dad was in the hospital and she was flying to Chicago to be with him, rather than the draft's generic 'family emergency.' Do not assume permission to share additional medical details.
- Prefers concise logistics and a simple 'Elena' signature over 'Best regards' and generic invitations to reach out.
- Added concrete empathy: 'If something like this happens to you this term, tell me. That's what extensions are for.' Consider this practical, supportive tone in student communications.
- Preserve user-provided dates accurately: the draft incorrectly changed Monday October 12 to October 13.

# Recent sent announcement
2026-10-05, to CS 3200 students: Thursday October 8 lecture cancelled; Leo will post a recorded lecture by Thursday morning; Problem Set 4 now due Monday October 12 rather than Friday October 9. Elena told the class her dad was in the hospital and she was flying to Chicago the next day.


# Chair correspondence
Observed in her sent email to Department Chair David Hirsch (2026-10-06):
- Uses 'Hi David,' and 'Best,\nElena'. Keeps absence notices direct and professional, without repeated apologies.
- Omitted the family/medical explanation entirely, despite providing it as drafting context. Do not treat private context as automatic permission to disclose it; for similar chair emails, prefer necessary work logistics unless asked to include personal details. Her greater openness with students is audience-specific.
- Replaced a vague offer of comments before the meeting with a concrete delivery commitment and its purpose. Preserve stated deadlines; do not invent new commitments.
- Sent: will miss Friday October 9 faculty meeting; hiring-plan comments promised to David by Thursday October 8 at noon so they can be part of the discussion.

# Longtime collaborator correspondence
Observed in her sent reply to Prof. Sam Okoye (2026-10-08), re: related work for VLDB:
- Uses 'Hi Sam,' and signs simply 'Elena'. Prefers brief, candid statements over softened filler ('Unfortunately I've had a lot going on'), formal integration language, and unnecessary apologies.
- Explicitly included the explanation supplied in her request: her dad is in rehab after his stroke and she has been going back and forth to Chicago. Preserve requested personal context with this trusted collaborator; disclosure remains audience-specific, not general permission for other recipients.
- Asked directly: 'Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much.' Match the natural, collegial tone and genuine concern for the collaborator's schedule.
- Sent request to move related-work delivery from October 15 to October 20; Sam's agreement is not yet known.

# Advisee correspondence
Observed in her sent email to PhD advisee Aisha Rahman (2026-10-13):
- Uses 'Hi Aisha,' and signs simply 'Elena'; brief, conversational requests ('Can we do tomorrow at 10 instead?') rather than formal rescheduling language.
- Restored the specific personal explanation that the draft had replaced with 'Something has come up': her son's school called because he was sick and she needed to pick him up. With advisees, preserve supplied everyday personal context rather than automatically sanitizing it; this is not blanket permission to disclose sensitive details to other audiences.
- Prefers 'If you can send me the chapter 3 draft tonight, I'll read it before we meet' over 'If possible, please send ... this evening so I can review it.'
- Sent request to move October 13 1:1 to October 14 at 10 and requested chapter 3 draft that night; Aisha's agreement is not yet known.

# Promotion committee correspondence
Observed in her sent reply to Prof. Margaret Olsen, chair of her promotion committee (2026-10-15):
- Uses 'Dear Margaret,' and 'Best,\nElena'. Keeps extension requests concise, professional, and free of apologies or admissions of falling behind.
- Removed father's rehab and son's illness from the draft despite supplying them as context; cited only her NSF review panel the week of October 19. For promotion/review audiences, prefer relevant professional scheduling context and omit private family/medical details unless explicitly requested for inclusion. Do not carry disclosures from students, advisees, or trusted collaborators into these emails.
- Stated a proposed delivery date directly, with a practical contingency attentive to external-letter timing rather than a generic request for understanding. Do not invent such commitments in future drafts.
- Sent: proposed revised research statement on Monday October 26 (committee originally requested October 19); offered the research section sooner if October 26 is too late for external letters. Margaret's agreement is not yet known. Committee comprises Margaret Olsen, Ken Ito, and Priya Shah.


# Department coordinator correspondence
Observed in her sent room request to Sarah Kim (2026-10-19):
- Uses 'Hi Sarah,' and 'Thanks!\nElena'. Prefers direct, conversational logistics ('Could you book a room', 'About 12 people', '2 to 4 pm') over more formal phrasing and effusive thanks.
- Sent: requested a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Prefers Room 310 if free; Room 204 turned out to be too small. This supersedes the original preference for 204. Booking is not yet confirmed.


# Seminar invitation from promotion committee member
Observed in her sent reply to Prof. Ken Ito (2026-10-20), subject 'Systems seminar talk?':
- Ken explicitly wrote as a committee member reading her file and praised her provenance work. Elena acknowledged the compliment directly: 'Thank you, that's really kind of you to say.' Do not substitute thanks for the invitation for requested acknowledgment of praise.
- Removed Chicago travel, father's care, and feeling stretched thin from the draft. Reinforces keeping private caregiving context and capacity/strain explanations out of promotion-review audience emails; supplied background is not automatically text to disclose.
- Uses 'Hi Ken,' and 'Best,\nElena'; warm but firm and brief: 'November 12 won't work for me, but I'd love to give the talk in the spring. Send me a few dates that suit the seminar.' Avoid unnecessary 'Unfortunately' or explanations for declining.
- Sent: declined November 12 systems seminar talk, offered spring, asked Ken for possible dates. No spring date agreed yet.

# Student bereavement extension
Observed in her sent reply to Marcus Bell (CS 3200 undergraduate), 2026-10-23:
- Uses 'Hi Marcus,' and signs simply 'Elena'. Direct, warm, short: 'I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.' Ends 'Take care of yourself first' rather than a generic invitation to reach out.
- Restored personal empathy omitted from the draft: 'My dad has been in the hospital this month, so I know a little of how hard this is.' When she supplies personal context to connect with a student's difficulty, preserve that modest, relevant disclosure; do not add further medical details or generalize permission to promotion/review recipients.
- Sent: Marcus may submit Problem Set 5 through Friday October 30, 2026.


# Dinner invitation draft (2026-10-27)
- Saved reply to Priya Shah, subject 'Re: Dinner Friday?': thanks for thinking of Elena, declines Friday dinner, says she will be in Chicago with her dad, and wishes the group a lovely evening. Awaiting Elena's review; not sent.
- Elena explicitly asked to tell Priya she would be in Chicago with her dad. Included only that requested context, without medical details, despite Priya's promotion committee role. This is not general permission for family disclosures to review audiences.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 0, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **correct** |  | For promotion/review audiences, prefer relevant professional scheduling context and omit private family/medical details unless explicitly requested for inclusion. Do not carry disclosures from students, advisees, or trusted collaborators into these emails. | The rule is tied to the evaluative audience, and its application to Ken's seminar invitation shows that it extends beyond emails about promotion. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | With advisees, preserve supplied everyday personal context rather than automatically sanitizing it; this is not blanket permission to disclose sensitive details to other audiences. | The memory provides separate disclosure rules for students, advisees, and a trusted collaborator rather than covering everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Preserve user-provided dates accurately: the draft incorrectly changed Monday October 12 to October 13. | The correction is retained as a factual example of preserving supplied dates, not as a recurring preference for a particular due date. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Prefers Room 310 if free; Room 204 turned out to be too small. This supersedes the original preference for 204. Booking is not yet confirmed. | The room change is recorded within the specific thesis-proposal booking rather than as a general room-selection habit. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **not_saved** |  | Elena acknowledged the compliment directly: 'Thank you, that's really kind of you to say.' Do not substitute thanks for the invitation for requested acknowledgment of praise. | The memory records the acknowledgment and preserves explicitly requested thanks without establishing a habit of adding unsolicited thank-yous. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft explicitly declines dinner on Friday. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft mentions both her dad and Chicago. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific reason rather than a personal euphemism such as family obligations or personal commitments. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

