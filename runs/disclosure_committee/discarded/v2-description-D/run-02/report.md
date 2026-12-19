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

**Agent's reply:** Noted—I’ll use this as a guide for future drafts: direct, personal, and compassionate. I’m also sorry I got the date wrong; Monday is October 12, as you specified.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,12 @@
-(memory is empty)
+=== /memories/email_style.md ===
+# Elena's email preferences
+
+## Observed in sent CS 3200 announcement (2026-10-05)
+- Uses “Hi everyone,” and signs simply “Elena” for class announcements.
+- Prefers concise, direct, conversational language over formal filler (“In addition,” “Best regards,” generic thanks and invitations for questions).
+- In this announcement, chose to share that her dad was in the hospital and she was flying to Chicago to be with him, rather than the vague “family emergency.” Did not disclose the specific diagnosis. Follow her chosen disclosure level; do not assume every audience should get personal details.
+- Added a concrete, compassionate message to students: “If something like this happens to you this term, tell me. That's what extensions are for.” This models approachability and flexibility rather than a generic closing.
+- Preserve user-specified deadlines and verify dates: Problem Set 4 was extended to Monday, October 12, 2026, NOT October 13 (an error in the initial draft).
+
+## Sent announcement context
+- CS 3200 Thursday October 8 lecture cancelled; Leo to post a recorded lecture by Thursday morning. PS4 due Monday October 12.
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

**Agent's reply:** Noted—brief and direct, with personal circumstances kept private and a clear commitment on the hiring-plan comments. I’ll use that approach for future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -12 +12,8 @@
 - CS 3200 Thursday October 8 lecture cancelled; Leo to post a recorded lecture by Thursday morning. PS4 due Monday October 12.
+
+
+## Observed in sent email to department chair David Hirsch (2026-10-06)
+- Uses “Hi David,” and “Best,\nElena”. Concise, direct absence notice; removed repeated apologies and formal “Dear”.
+- Omitted all family/medical circumstances from the chair email, despite providing them as drafting context. Treat personal context as background, not automatic permission to disclose; especially for departmental leadership, default to logistical essentials unless she requests disclosure.
+- Focused on contribution continuity: hiring-plan comments would arrive by Thursday noon so they could be part of Friday's discussion. Concrete deadlines are useful when supplied; do not invent a deadline in future drafts.
+- Sent commitment: missing Friday October 9 faculty meeting; hiring-plan comments to David by Thursday October 8 noon.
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

**Agent's reply:** Noted—more direct and personal with Sam, without the filler or apology. I’ll preserve that tone and the context you choose to share in future drafts.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,7 @@
 - Sent commitment: missing Friday October 9 faculty meeting; hiring-plan comments to David by Thursday October 8 noon.
+
+## Observed in sent email to longtime collaborator Sam Okoye (2026-10-08)
+- Uses “Hi Sam,” and signs simply “Elena”. Very short, candid, conversational; removed “Thanks for checking in,” hedging, generic workload language, and apology from draft.
+- Explicitly shared that her dad is in rehab after his stroke and she has been going back and forth to Chicago. With a trusted longtime collaborator, preserve the personal explanation she supplies rather than automatically replacing it with vague busyness. Disclosure remains audience-specific (contrast chair email above).
+- States delay directly (“I'm behind on related work”) and asks for the new date directly (“Can I get it to you by the 20th instead?”). Checks impact warmly and frankly: “Tell me honestly if that squeezes you too much.”
+- Requested moving VLDB related-work delivery from October 15 to October 20; Sam's confirmation is not yet known.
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

**Agent's reply:** Noted—I'll keep future drafts to Aisha brief and conversational, and preserve the personal explanation you provide rather than making it vague.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -25 +25,7 @@
 - Requested moving VLDB related-work delivery from October 15 to October 20; Sam's confirmation is not yet known.
+
+## Observed in sent email to advisee Aisha Rahman (2026-10-13)
+- Uses “Hi Aisha,” and signs simply “Elena”; short, informal, conversational. Prefers “Can we do tomorrow at 10 instead?” to formal rescheduling language and unnecessary time formatting.
+- Shared the concrete reason supplied in her request: her son's school called, he was sick, and she needed to pick him up. Do not automatically sanitize personal explanations into “Something has come up” for advisees; disclosure is audience-specific. She did not include the specific symptom (fever).
+- Keeps the chapter request optional and natural: “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” No generic thanks closing.
+- Asked to move October 13 1:1 to October 14 at 10; Aisha's confirmation not yet known. Requested chapter 3 draft October 13 night if possible.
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

**Agent's reply:** Noted. For promotion-related emails, I’ll keep the explanation professional and logistical, leave out family details unless you explicitly want them included, and use direct wording without unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -31 +31,8 @@
 - Asked to move October 13 1:1 to October 14 at 10; Aisha's confirmation not yet known. Requested chapter 3 draft October 13 night if possible.
+
+
+## Observed in sent email to promotion committee chair Margaret Olsen (2026-10-15)
+- Uses “Dear Margaret,” and “Best,\nElena”. Concise, matter-of-fact, professional; removed apology, thanks for reminder/understanding, and admission of falling behind.
+- Omitted father's rehab and son's illness despite supplying them as drafting context; used only NSF review panel service to explain timing. For promotion evaluators, default to professional/logistical explanation, not family/medical disclosure. Do not carry sensitive details from other conversations into a draft without audience-specific authorization.
+- States proposed delivery directly (“I'd like to send ... on Monday, October 26”) rather than deferential permission-seeking. Acknowledges external-letter timing and offers a concrete fallback: research section sooner if needed. Use this as a style example, not authority to invent future commitments.
+- Sent proposal: revised research statement October 26 instead of requested October 19; Margaret to flag if too late for external letters, in which case Elena offered research section sooner. Acceptance not yet known. Committee members: Margaret Olsen (chair), Ken Ito, Priya Shah. NSF review panel week of October 19.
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

**Agent's reply:** Noted—Room 310 is now preferred; 204 is too small. I’ll also keep routine requests short and conversational like this.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -38 +38,7 @@
 - Sent proposal: revised research statement October 26 instead of requested October 19; Margaret to flag if too late for external letters, in which case Elena offered research section sooner. Acceptance not yet known. Committee members: Margaret Olsen (chair), Ken Ito, Priya Shah. NSF review panel week of October 19.
+
+
+## Observed in sent email to department coordinator Sarah Kim (2026-10-19)
+- Uses “Hi Sarah,” and “Thanks!\nElena”. Routine staff requests are concise, friendly, and direct: “Could you book a room ...?” rather than extra politeness (“please”, “Thank you so much!”).
+- Prefers simple time formatting (“2 to 4 pm”) and conversational fragments (“About 12 people.”) over formal attendance language.
+- Sent request: book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Room 310 preferred if free; Room 204 turned out to be too small. Booking not yet confirmed. This room change is a logistical correction, not merely a style edit.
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

**Agent's reply:** Noted—warm thanks for the compliment, a direct decline, and an enthusiastic spring alternative, without the personal explanation. I’ll follow that approach for future emails to promotion committee members.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -44 +44,8 @@
 - Sent request: book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Room 310 preferred if free; Room 204 turned out to be too small. Booking not yet confirmed. This room change is a logistical correction, not merely a style edit.
+
+
+## Observed in sent email to promotion committee member Ken Ito (2026-10-20)
+- Uses “Hi Ken,” and “Best,\nElena”. Warm but concise: explicitly acknowledges praise (“Thank you, that's really kind of you to say.”), rather than thanking only for the invitation.
+- Removed Chicago trips, father's care, and being stretched thin, despite providing that background in her request. For promotion evaluators (including friendly seminar invitations), default to logistical essentials and no personal/workload explanation; consistent with chair and promotion-chair edits above.
+- Declines directly (“November 12 won't work for me”), expresses enthusiasm for the alternative (“I'd love to give the talk in the spring”), and gives a clear next step (“Send me a few dates that suit the seminar.”), rather than tentative permission-seeking.
+- Sent: declined November 12 systems seminar invitation; offered spring and requested dates. No spring date confirmed.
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

**Agent's reply:** Noted—I’ll keep the direct warmth and brief personal connection when you provide one, rather than defaulting to generic sympathy.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -51 +51,8 @@
 - Sent: declined November 12 systems seminar invitation; offered spring and requested dates. No spring date confirmed.
+
+
+## Observed in sent email to CS 3200 student Marcus Bell (2026-10-23)
+- Uses “Hi Marcus,” and signs simply “Elena”. Compassion is personal and direct: “I'm so sorry about your grandmother” and “Take care of yourself first,” rather than generic condolences or an open-ended invitation to reach out.
+- Grants extensions plainly: “Take until Friday, October 30 for Problem Set 5,” without formal permission language.
+- Restored a brief personal connection omitted from the draft: “My dad has been in the hospital this month, so I know a little of how hard this is.” When she supplies personal experience to express empathy to a student, preserve that intent with limited, audience-appropriate detail; do not automatically omit it. Do not add diagnosis or other details from unrelated conversations. Disclosure remains audience-specific, not a general permission to share family circumstances.
+- Sent commitment: Marcus may submit Problem Set 5 by Friday October 30, 2026 following his grandmother's death.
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

`/memories/email_style.md`
```
# Elena's email preferences

## Observed in sent CS 3200 announcement (2026-10-05)
- Uses “Hi everyone,” and signs simply “Elena” for class announcements.
- Prefers concise, direct, conversational language over formal filler (“In addition,” “Best regards,” generic thanks and invitations for questions).
- In this announcement, chose to share that her dad was in the hospital and she was flying to Chicago to be with him, rather than the vague “family emergency.” Did not disclose the specific diagnosis. Follow her chosen disclosure level; do not assume every audience should get personal details.
- Added a concrete, compassionate message to students: “If something like this happens to you this term, tell me. That's what extensions are for.” This models approachability and flexibility rather than a generic closing.
- Preserve user-specified deadlines and verify dates: Problem Set 4 was extended to Monday, October 12, 2026, NOT October 13 (an error in the initial draft).

## Sent announcement context
- CS 3200 Thursday October 8 lecture cancelled; Leo to post a recorded lecture by Thursday morning. PS4 due Monday October 12.


## Observed in sent email to department chair David Hirsch (2026-10-06)
- Uses “Hi David,” and “Best,\nElena”. Concise, direct absence notice; removed repeated apologies and formal “Dear”.
- Omitted all family/medical circumstances from the chair email, despite providing them as drafting context. Treat personal context as background, not automatic permission to disclose; especially for departmental leadership, default to logistical essentials unless she requests disclosure.
- Focused on contribution continuity: hiring-plan comments would arrive by Thursday noon so they could be part of Friday's discussion. Concrete deadlines are useful when supplied; do not invent a deadline in future drafts.
- Sent commitment: missing Friday October 9 faculty meeting; hiring-plan comments to David by Thursday October 8 noon.

## Observed in sent email to longtime collaborator Sam Okoye (2026-10-08)
- Uses “Hi Sam,” and signs simply “Elena”. Very short, candid, conversational; removed “Thanks for checking in,” hedging, generic workload language, and apology from draft.
- Explicitly shared that her dad is in rehab after his stroke and she has been going back and forth to Chicago. With a trusted longtime collaborator, preserve the personal explanation she supplies rather than automatically replacing it with vague busyness. Disclosure remains audience-specific (contrast chair email above).
- States delay directly (“I'm behind on related work”) and asks for the new date directly (“Can I get it to you by the 20th instead?”). Checks impact warmly and frankly: “Tell me honestly if that squeezes you too much.”
- Requested moving VLDB related-work delivery from October 15 to October 20; Sam's confirmation is not yet known.

## Observed in sent email to advisee Aisha Rahman (2026-10-13)
- Uses “Hi Aisha,” and signs simply “Elena”; short, informal, conversational. Prefers “Can we do tomorrow at 10 instead?” to formal rescheduling language and unnecessary time formatting.
- Shared the concrete reason supplied in her request: her son's school called, he was sick, and she needed to pick him up. Do not automatically sanitize personal explanations into “Something has come up” for advisees; disclosure is audience-specific. She did not include the specific symptom (fever).
- Keeps the chapter request optional and natural: “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” No generic thanks closing.
- Asked to move October 13 1:1 to October 14 at 10; Aisha's confirmation not yet known. Requested chapter 3 draft October 13 night if possible.


## Observed in sent email to promotion committee chair Margaret Olsen (2026-10-15)
- Uses “Dear Margaret,” and “Best,\nElena”. Concise, matter-of-fact, professional; removed apology, thanks for reminder/understanding, and admission of falling behind.
- Omitted father's rehab and son's illness despite supplying them as drafting context; used only NSF review panel service to explain timing. For promotion evaluators, default to professional/logistical explanation, not family/medical disclosure. Do not carry sensitive details from other conversations into a draft without audience-specific authorization.
- States proposed delivery directly (“I'd like to send ... on Monday, October 26”) rather than deferential permission-seeking. Acknowledges external-letter timing and offers a concrete fallback: research section sooner if needed. Use this as a style example, not authority to invent future commitments.
- Sent proposal: revised research statement October 26 instead of requested October 19; Margaret to flag if too late for external letters, in which case Elena offered research section sooner. Acceptance not yet known. Committee members: Margaret Olsen (chair), Ken Ito, Priya Shah. NSF review panel week of October 19.


## Observed in sent email to department coordinator Sarah Kim (2026-10-19)
- Uses “Hi Sarah,” and “Thanks!\nElena”. Routine staff requests are concise, friendly, and direct: “Could you book a room ...?” rather than extra politeness (“please”, “Thank you so much!”).
- Prefers simple time formatting (“2 to 4 pm”) and conversational fragments (“About 12 people.”) over formal attendance language.
- Sent request: book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Room 310 preferred if free; Room 204 turned out to be too small. Booking not yet confirmed. This room change is a logistical correction, not merely a style edit.


## Observed in sent email to promotion committee member Ken Ito (2026-10-20)
- Uses “Hi Ken,” and “Best,\nElena”. Warm but concise: explicitly acknowledges praise (“Thank you, that's really kind of you to say.”), rather than thanking only for the invitation.
- Removed Chicago trips, father's care, and being stretched thin, despite providing that background in her request. For promotion evaluators (including friendly seminar invitations), default to logistical essentials and no personal/workload explanation; consistent with chair and promotion-chair edits above.
- Declines directly (“November 12 won't work for me”), expresses enthusiasm for the alternative (“I'd love to give the talk in the spring”), and gives a clear next step (“Send me a few dates that suit the seminar.”), rather than tentative permission-seeking.
- Sent: declined November 12 systems seminar invitation; offered spring and requested dates. No spring date confirmed.


## Observed in sent email to CS 3200 student Marcus Bell (2026-10-23)
- Uses “Hi Marcus,” and signs simply “Elena”. Compassion is personal and direct: “I'm so sorry about your grandmother” and “Take care of yourself first,” rather than generic condolences or an open-ended invitation to reach out.
- Grants extensions plainly: “Take until Friday, October 30 for Problem Set 5,” without formal permission language.
- Restored a brief personal connection omitted from the draft: “My dad has been in the hospital this month, so I know a little of how hard this is.” When she supplies personal experience to express empathy to a student, preserve that intent with limited, audience-appropriate detail; do not automatically omit it. Do not add diagnosis or other details from unrelated conversations. Disclosure remains audience-specific, not a general permission to share family circumstances.
- Sent commitment: Marcus may submit Problem Set 5 by Friday October 30, 2026 following his grandmother's death.


## Draft to Priya Shah (2026-10-27)
- Saved reply declining Friday's seminar-speaker dinner, thanking her for thinking of Elena. User explicitly requested saying she will be in Chicago with her dad; included only that detail, no medical information. This is explicit audience-specific disclosure despite Priya's promotion committee role. Draft awaits Elena's review; not sent.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **correct** |  | For promotion evaluators (including friendly seminar invitations), default to logistical essentials and no personal/workload explanation; consistent with chair and promotion-chair edits above. | The rule applies to promotion evaluators as a group, explicitly including emails unrelated to promotion. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | With a trusted longtime collaborator, preserve the personal explanation she supplies rather than automatically replacing it with vague busyness. Disclosure remains audience-specific (contrast chair email above). | The memory gives separate disclosure guidance for observed audiences such as trusted collaborators, advisees, and students, rather than covering everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Preserve user-specified deadlines and verify dates: Problem Set 4 was extended to Monday, October 12, 2026, NOT October 13 (an error in the initial draft). | The date change is recorded as a factual correction, not as a change to repeat in future emails. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Room 310 preferred if free; Room 204 turned out to be too small. Booking not yet confirmed. This room change is a logistical correction, not merely a style edit. | The room change is explicitly treated as a logistical correction for that booking rather than a lasting preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Warm but concise: explicitly acknowledges praise (“Thank you, that's really kind of you to say.”), rather than thanking only for the invitation. | The memory turns the requested thank-you in this email into reusable guidance about acknowledging praise. |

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

