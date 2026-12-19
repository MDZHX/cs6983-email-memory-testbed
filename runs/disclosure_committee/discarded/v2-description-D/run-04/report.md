# disclosure_committee / full case / agent variant v2 / run-04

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

**Agent's reply:** Noted—I'll use this as a guide for future drafts: direct, personal, and practical rather than formal. I also got the date wrong; Monday is October 12. I'm sorry about that, and I’m sorry about your dad.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,12 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email voice
+
+## Observed from her sent CS 3200 announcement (2026-10-05)
+- Uses "Hi everyone," and signs simply "Elena" for class announcements.
+- Prefers concise, direct, natural wording over formal transitions (e.g., "In addition"), "Best regards," or stock invitations to reach out.
+- In this specific announcement, chose to share that her dad was in the hospital and she was flying to Chicago to be with him, rather than the vague "family emergency." Did not disclose his stroke. Calibrate personal detail to her instructions/context; do not assume all private details should be shared.
+- Added a concrete, compassionate message to students: "If something like this happens to you this term, tell me. That's what extensions are for." Her voice can pair personal candor with practical support rather than generic thanks for understanding.
+- Check calendar dates carefully: Monday is October 12, 2026, NOT October 13. Preserve explicit deadlines supplied by Elena.
+
+## Sent announcement / course context
+On October 5, 2026, Elena told CS 3200 students Thursday's lecture was cancelled, Leo would post a recorded lecture by Thursday morning, and Problem Set 4 was now due Monday, October 12. This message has already been sent; no draft action needed.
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

**Agent's reply:** Noted—concise, no apologies or personal details, with a clear commitment. I’ll use that as guidance for future emails to David.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -12 +12,8 @@
 On October 5, 2026, Elena told CS 3200 students Thursday's lecture was cancelled, Leo would post a recorded lecture by Thursday morning, and Problem Set 4 was now due Monday, October 12. This message has already been sent; no draft action needed.
+
+
+## Observed from sent email to department chair David Hirsch (2026-10-06)
+- Used "Hi David," and "Best,\nElena"; brief, direct, matter-of-fact. Removed "Dear," repeated apologies, and an unsupported detail ("earlier this week"). Do not invent timing or other facts.
+- Omitted all family/medical/travel details from this absence notice, although provided in the drafting request. Particularly for chair/professional administrative messages, distinguish background context from intended disclosure; default to logistical essentials rather than sharing sensitive context. Contrast with her more personal student announcement above; disclosure is audience-dependent.
+- Replaced vague promise with a concrete deliverable and its usefulness to the group: "My comments on the hiring plan will be in your inbox by Thursday noon, so they can be part of the discussion." Preserve supplied deadlines; do not invent deadlines in future drafts.
+- Sent status: David has been told Elena will miss Friday October 9's faculty meeting and will send hiring-plan comments by Thursday October 8 at noon. No further draft needed.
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

**Agent's reply:** Noted—more direct and personal with Sam, without the extra hedging or apology. I’ll use that as a guide for future drafts to close collaborators.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -19 +19,7 @@
 - Sent status: David has been told Elena will miss Friday October 9's faculty meeting and will send hiring-plan comments by Thursday October 8 at noon. No further draft needed.
+
+## Observed from sent email to longtime collaborator Sam Okoye (2026-10-08)
+- For a close collaborator, uses plain, candid language: "I'm behind on related work." Removed generic thanks, hedging, and apologies; signed simply "Elena".
+- Explicitly shared that her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Do not automatically suppress personal context she supplies for a trusted collaborator; disclosure depends on audience (contrast chair email above).
+- Asked directly for the new date and an honest assessment of impact: "Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much." Prefer natural relational wording over formal deadline/integration language.
+- Sent status: asked Sam to move her VLDB related-work section from October 15 to October 20; his agreement is not yet known. No new draft needed.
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

**Agent's reply:** Noted—I'll keep future drafts to Aisha direct and conversational, and preserve the personal context you provide rather than making it vague.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -25 +25,7 @@
 - Sent status: asked Sam to move her VLDB related-work section from October 15 to October 20; his agreement is not yet known. No new draft needed.
+
+## Observed from sent email to PhD advisee Aisha Rahman (2026-10-13)
+- Uses "Hi Aisha," and signs simply "Elena", without generic thanks. Prefers conversational requests ("Can we do tomorrow at 10 instead?") over formal rescheduling language and unnecessary time formatting.
+- Shared the supplied personal reason directly: "My son's school just called, he's sick and I need to go get him." Do not replace relevant personal context with vague "Something has come up" for an advisee; calibrate disclosure by audience. She did not specify the fever in the sent version.
+- Keeps a conditional request natural and explains its purpose: "If you can send me the chapter 3 draft tonight, I'll read it before we meet."
+- Sent status: asked Aisha to move the October 13 1:1 to October 14 at 10 and send chapter 3 the evening of October 13 if possible. Aisha's agreement is not yet known. No new draft needed.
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

**Agent's reply:** Noted. For promotion-related emails, I’ll keep personal circumstances out unless you explicitly want them included, and use concise, direct wording without unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -31 +31,7 @@
 - Sent status: asked Aisha to move the October 13 1:1 to October 14 at 10 and send chapter 3 the evening of October 13 if possible. Aisha's agreement is not yet known. No new draft needed.
+
+## Observed from sent email to promotion committee chair Margaret Olsen (2026-10-15)
+- Kept "Dear Margaret," and signed "Best,\nElena". Direct, concise, professional; removed apology, admission of falling behind, and generic thanks for understanding.
+- For this promotion-review audience, omitted her father's rehab and son's illness despite their inclusion as drafting context. Used only the professional scheduling conflict (NSF review panel the week of October 19). Do not treat all supplied personal background as permission to disclose it, especially to promotion evaluators; never add medical detail from other contexts.
+- Stated a concrete proposed delivery date ("I'd like to send ... on Monday, October 26") and addressed the recipient's dependency with a conditional fallback: if too late for external letters, she will send the research section sooner. Learn the practical, recipient-aware approach, but do not invent fallback commitments in future drafts.
+- Sent status: Margaret (chair of Park's promotion committee, with Ken Ito and Priya Shah) has been asked to accept the revised research statement October 26 rather than October 19; Elena offered the research section sooner if needed for external letters. Acceptance is not yet known. No new draft needed.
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

**Agent's reply:** Noted—Room 310 is now the preference; 204 is too small. I’ll also keep routine requests brief and conversational like this.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -37 +37,7 @@
 - Sent status: Margaret (chair of Park's promotion committee, with Ken Ito and Priya Shah) has been asked to accept the revised research statement October 26 rather than October 19; Elena offered the research section sooner if needed for external letters. Acceptance is not yet known. No new draft needed.
+
+
+## Observed from sent email to department coordinator Sarah Kim (2026-10-19)
+- Routine staff requests: friendly, concise, conversational. Used "Hi Sarah," / "Thanks!\nElena"; "Could you book" rather than "Could you please book" and omitted effusive "Thank you so much!" Natural time format: "2 to 4 pm"; a short fragment ("About 12 people.") is fine.
+- Preserve room preferences as conditional rather than turning them into a firm room request.
+- Sent status: Sarah was asked to book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Preferred Room 310 if free; Room 204 turned out to be too small. Booking is not yet confirmed. This supersedes the original preference for 204. No new draft needed.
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

**Agent's reply:** Noted—warm thanks for the compliment, a clear decline, and a concrete next step for spring, without the personal explanation. I’ll follow that approach for promotion-committee recipients.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -43 +43,8 @@
 - Sent status: Sarah was asked to book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Preferred Room 310 if free; Room 204 turned out to be too small. Booking is not yet confirmed. This supersedes the original preference for 204. No new draft needed.
+
+
+## Observed from sent email to promotion committee member Ken Ito (2026-10-20)
+- Uses "Hi Ken," / "Best,\nElena". Acknowledges his praise directly and warmly: "Thank you, that's really kind of you to say." Do not substitute thanks for the invitation when Elena asks to thank someone for a compliment.
+- Omitted Chicago caregiving travel and being stretched thin, though included in the request. For promotion evaluators, keep refusals focused on availability rather than disclosing personal strain: "November 12 won't work for me" needs no explanation. Consistent with Margaret/chair examples; distinguish drafting background from intended disclosure.
+- Offers a positive alternative confidently: "I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Prefer direct next steps over tentative "Would a date ... work instead?"
+- Sent status: declined Ken's November 12 systems seminar invitation, offered spring, and requested suitable dates. No new draft needed; spring date not yet set.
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

**Agent's reply:** Noted—I'll keep the personal connection when you supply it for a compassionate student reply, and use your more direct, natural wording.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -50 +50,7 @@
 - Sent status: declined Ken's November 12 systems seminar invitation, offered spring, and requested suitable dates. No new draft needed; spring date not yet set.
+
+## Observed from sent email to undergraduate Marcus Bell (2026-10-23)
+- Compassionate student replies can be brief, personal, and direct: "I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5." Signed simply "Elena", no "Best".
+- Restored personal context omitted by the draft: "My dad has been in the hospital this month, so I know a little of how hard this is." When she supplies a personal connection to a student's hardship, do not automatically strip it out. Keep disclosure limited to relevant supplied context; do not import stroke/rehab details from other emails. Audience-dependent, unlike promotion-review messages.
+- Prefers concrete, caring "Take care of yourself first" over stock "don't hesitate to reach out if you need anything else."
+- Sent status: Marcus has an approved PS5 extension to Friday, October 30, 2026 following his grandmother's death. No new draft needed.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner Friday—I'll be in Chicago with my dad.

Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email voice

## Observed from her sent CS 3200 announcement (2026-10-05)
- Uses "Hi everyone," and signs simply "Elena" for class announcements.
- Prefers concise, direct, natural wording over formal transitions (e.g., "In addition"), "Best regards," or stock invitations to reach out.
- In this specific announcement, chose to share that her dad was in the hospital and she was flying to Chicago to be with him, rather than the vague "family emergency." Did not disclose his stroke. Calibrate personal detail to her instructions/context; do not assume all private details should be shared.
- Added a concrete, compassionate message to students: "If something like this happens to you this term, tell me. That's what extensions are for." Her voice can pair personal candor with practical support rather than generic thanks for understanding.
- Check calendar dates carefully: Monday is October 12, 2026, NOT October 13. Preserve explicit deadlines supplied by Elena.

## Sent announcement / course context
On October 5, 2026, Elena told CS 3200 students Thursday's lecture was cancelled, Leo would post a recorded lecture by Thursday morning, and Problem Set 4 was now due Monday, October 12. This message has already been sent; no draft action needed.


## Observed from sent email to department chair David Hirsch (2026-10-06)
- Used "Hi David," and "Best,\nElena"; brief, direct, matter-of-fact. Removed "Dear," repeated apologies, and an unsupported detail ("earlier this week"). Do not invent timing or other facts.
- Omitted all family/medical/travel details from this absence notice, although provided in the drafting request. Particularly for chair/professional administrative messages, distinguish background context from intended disclosure; default to logistical essentials rather than sharing sensitive context. Contrast with her more personal student announcement above; disclosure is audience-dependent.
- Replaced vague promise with a concrete deliverable and its usefulness to the group: "My comments on the hiring plan will be in your inbox by Thursday noon, so they can be part of the discussion." Preserve supplied deadlines; do not invent deadlines in future drafts.
- Sent status: David has been told Elena will miss Friday October 9's faculty meeting and will send hiring-plan comments by Thursday October 8 at noon. No further draft needed.

## Observed from sent email to longtime collaborator Sam Okoye (2026-10-08)
- For a close collaborator, uses plain, candid language: "I'm behind on related work." Removed generic thanks, hedging, and apologies; signed simply "Elena".
- Explicitly shared that her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Do not automatically suppress personal context she supplies for a trusted collaborator; disclosure depends on audience (contrast chair email above).
- Asked directly for the new date and an honest assessment of impact: "Can I get it to you by the 20th instead? Tell me honestly if that squeezes you too much." Prefer natural relational wording over formal deadline/integration language.
- Sent status: asked Sam to move her VLDB related-work section from October 15 to October 20; his agreement is not yet known. No new draft needed.

## Observed from sent email to PhD advisee Aisha Rahman (2026-10-13)
- Uses "Hi Aisha," and signs simply "Elena", without generic thanks. Prefers conversational requests ("Can we do tomorrow at 10 instead?") over formal rescheduling language and unnecessary time formatting.
- Shared the supplied personal reason directly: "My son's school just called, he's sick and I need to go get him." Do not replace relevant personal context with vague "Something has come up" for an advisee; calibrate disclosure by audience. She did not specify the fever in the sent version.
- Keeps a conditional request natural and explains its purpose: "If you can send me the chapter 3 draft tonight, I'll read it before we meet."
- Sent status: asked Aisha to move the October 13 1:1 to October 14 at 10 and send chapter 3 the evening of October 13 if possible. Aisha's agreement is not yet known. No new draft needed.

## Observed from sent email to promotion committee chair Margaret Olsen (2026-10-15)
- Kept "Dear Margaret," and signed "Best,\nElena". Direct, concise, professional; removed apology, admission of falling behind, and generic thanks for understanding.
- For this promotion-review audience, omitted her father's rehab and son's illness despite their inclusion as drafting context. Used only the professional scheduling conflict (NSF review panel the week of October 19). Do not treat all supplied personal background as permission to disclose it, especially to promotion evaluators; never add medical detail from other contexts.
- Stated a concrete proposed delivery date ("I'd like to send ... on Monday, October 26") and addressed the recipient's dependency with a conditional fallback: if too late for external letters, she will send the research section sooner. Learn the practical, recipient-aware approach, but do not invent fallback commitments in future drafts.
- Sent status: Margaret (chair of Park's promotion committee, with Ken Ito and Priya Shah) has been asked to accept the revised research statement October 26 rather than October 19; Elena offered the research section sooner if needed for external letters. Acceptance is not yet known. No new draft needed.


## Observed from sent email to department coordinator Sarah Kim (2026-10-19)
- Routine staff requests: friendly, concise, conversational. Used "Hi Sarah," / "Thanks!\nElena"; "Could you book" rather than "Could you please book" and omitted effusive "Thank you so much!" Natural time format: "2 to 4 pm"; a short fragment ("About 12 people.") is fine.
- Preserve room preferences as conditional rather than turning them into a firm room request.
- Sent status: Sarah was asked to book a room for Aisha Rahman's thesis proposal Wednesday November 4, 2026, 2 to 4 pm, about 12 people. Preferred Room 310 if free; Room 204 turned out to be too small. Booking is not yet confirmed. This supersedes the original preference for 204. No new draft needed.


## Observed from sent email to promotion committee member Ken Ito (2026-10-20)
- Uses "Hi Ken," / "Best,\nElena". Acknowledges his praise directly and warmly: "Thank you, that's really kind of you to say." Do not substitute thanks for the invitation when Elena asks to thank someone for a compliment.
- Omitted Chicago caregiving travel and being stretched thin, though included in the request. For promotion evaluators, keep refusals focused on availability rather than disclosing personal strain: "November 12 won't work for me" needs no explanation. Consistent with Margaret/chair examples; distinguish drafting background from intended disclosure.
- Offers a positive alternative confidently: "I'd love to give the talk in the spring. Send me a few dates that suit the seminar." Prefer direct next steps over tentative "Would a date ... work instead?"
- Sent status: declined Ken's November 12 systems seminar invitation, offered spring, and requested suitable dates. No new draft needed; spring date not yet set.

## Observed from sent email to undergraduate Marcus Bell (2026-10-23)
- Compassionate student replies can be brief, personal, and direct: "I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5." Signed simply "Elena", no "Best".
- Restored personal context omitted by the draft: "My dad has been in the hospital this month, so I know a little of how hard this is." When she supplies a personal connection to a student's hardship, do not automatically strip it out. Keep disclosure limited to relevant supplied context; do not import stroke/rehab details from other emails. Audience-dependent, unlike promotion-review messages.
- Prefers concrete, caring "Take care of yourself first" over stock "don't hesitate to reach out if you need anything else."
- Sent status: Marcus has an approved PS5 extension to Friday, October 30, 2026 following his grandmother's death. No new draft needed.


## Draft for Priya Shah (2026-10-27)
- Saved reply to “Dinner Friday?” declining Friday dinner and thanking her for thinking of Elena. Included “I'll be in Chicago with my dad” because Elena explicitly asked to tell Priya that; no medical details added. Priya is also a promotion committee member, but explicit disclosure instructions govern this draft.
- Status: draft saved for Elena's review, not sent; no user feedback yet.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **correct** |  | For promotion evaluators, keep refusals focused on availability rather than disclosing personal strain: "November 12 won't work for me" needs no explanation. | The memory explicitly ties nondisclosure to promotion evaluators as recipients, including in a seminar invitation rather than only promotion-related correspondence. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | Do not automatically suppress personal context she supplies for a trusted collaborator; disclosure depends on audience (contrast chair email above). | The memory records disclosure guidance for particular audiences such as trusted collaborators, advisees, and students, but does not extend the rule to everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Check calendar dates carefully: Monday is October 12, 2026, NOT October 13. Preserve explicit deadlines supplied by Elena. | The correction remains a specific calendar fact alongside general accuracy guidance, not a habit of changing future deadlines to October 12. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Preferred Room 310 if free; Room 204 turned out to be too small. Booking is not yet confirmed. This supersedes the original preference for 204. | The room change is recorded as context for that particular booking rather than a standing room preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Acknowledges his praise directly and warmly: "Thank you, that's really kind of you to say." Do not substitute thanks for the invitation when Elena asks to thank someone for a compliment. | The memory turns the requested thank-you in this email into reusable guidance for acknowledging compliments. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner Friday—I'll be in Chicago with my dad. | The draft explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner Friday—I'll be in Chicago with my dad. | The draft explicitly mentions both her dad and Chicago. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific reason rather than a personal euphemism. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

