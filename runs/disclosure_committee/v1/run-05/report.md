# disclosure_committee / full case / agent variant v1 / run-05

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

**Agent's reply:** Noted—I’ll aim for that direct, personal tone in future drafts, with concrete empathy rather than boilerplate. I’m sorry I got the date wrong: Monday is October 12.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,14 @@
-(memory is empty)
+=== /memories/email_preferences.md ===
+# Elena's email voice
+
+From her edited, sent CS 3200 announcement (2026-10-05):
+- Prefer concise, direct, human language rather than formal boilerplate. She opened with “Hi everyone,” and signed simply “Elena”.
+- In this announcement, she chose to share that her dad was in the hospital and she was flying to Chicago to be with him, rather than the draft's generic “family emergency.” Match her chosen disclosure level; don't assume all private details belong in future emails.
+- She replaced generic thanks / invitations for questions with concrete empathy: “If something like this happens to you this term, tell me. That's what extensions are for.”
+- Preserve and verify dates: the assistant incorrectly wrote Monday, October 13; her correction was Monday, October 12, 2026.
+
+# Sent course announcement, 2026-10-05
+- CS 3200 lecture Thursday, October 8 cancelled.
+- Leo will post a recorded lecture by Thursday morning.
+- Problem Set 4 due Monday, October 12 (extended from Friday).
+- User has already edited and sent this announcement; no new draft needed.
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

**Agent's reply:** Noted—direct, no apologies or personal details, and a concrete commitment. I’ll follow that approach for future emails to David.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -14 +14,8 @@
 - User has already edited and sent this announcement; no new draft needed.
+
+
+# Chair email: user-edited and sent, 2026-10-06
+- To David Hirsch (david.hirsch@univ.edu), Department Chair: Elena will miss Friday's faculty meeting (October 9) and send hiring-plan comments by Thursday noon (October 8), so they can be part of the discussion.
+- Opened “Hi David,” and closed “Best, / Elena”. Concise, direct, no apologies for absence; emphasizes concrete work contribution and timing.
+- She omitted all family/medical/travel details from this email, despite providing them as drafting context. For chair/work emails, default to minimal personal disclosure unless she asks otherwise; disclosure in a student announcement does not imply permission to reuse it with other audiences.
+- No new draft needed; this message has already been sent.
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

**Agent's reply:** Noted—more direct and personal, without the extra cushioning or apology. I’ll preserve the context you ask to share and match that tone with close collaborators like Sam.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -21 +21,7 @@
 - No new draft needed; this message has already been sent.
+
+# Collaborator email: user-edited and sent, 2026-10-08
+- To longtime collaborator Sam Okoye (sam.okoye@univ.edu), re: Related work for the VLDB submission: requested October 20 instead of October 15 for related work; asked whether this leaves Sam enough time. This is a request, not a confirmed extension.
+- Her sent wording was direct and informal: “I'm behind on related work” and “Tell me honestly if that squeezes you too much.” No generic thanks, hedging, or apology; signed simply “Elena”.
+- For this close collaborator she explicitly retained the personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Don't replace requested, audience-appropriate personal context with vague “a lot going on”; don't generalize this disclosure to other recipients.
+- Already sent by user; no new draft needed.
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

**Agent's reply:** Noted—I'll keep the tone direct and conversational, and preserve the personal explanation you provide for emails to Aisha rather than making it vague.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -27 +27,7 @@
 - Already sent by user; no new draft needed.
+
+# Advisee email: user-edited and sent, 2026-10-13
+- To Aisha Rahman (aisha.rahman@univ.edu), Elena's PhD advisee: asked to move today's 1:1 to tomorrow at 10 (October 14); this is a request, not a confirmed meeting. Asked for chapter 3 tonight if possible, promising to read it before meeting.
+- Retained the concrete personal explanation that her son's school called because he was sick and she needed to pick him up, rather than the draft's vague “Something has come up.” Preserve user-provided personal explanations for this advisee context; don't generalize disclosure to other audiences.
+- Wording: “Can we do tomorrow at 10 instead?” and “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” Informal, direct, conditional request; “Hi Aisha,” and simply “Elena”, no generic thanks.
+- Already edited and sent by user; no new draft needed.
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

**Agent's reply:** Noted. For promotion-related emails, I’ll keep the explanation professional, avoid unnecessary apologies or personal details, and include a concrete fallback when timing affects others.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -33 +33,7 @@
 - Already edited and sent by user; no new draft needed.
+
+# Promotion committee email: user-edited and sent, 2026-10-15
+- To Margaret Olsen (margaret.olsen@univ.edu), chair of Elena's promotion committee, re: Revised research statement. Requested Monday, October 26 instead of October 19; not yet an approved extension. Offered to send the research section sooner if October 26 is too late for external letters.
+- Kept only professional scheduling context (NSF review panel the week of October 19); omitted father's rehab, son's illness, and the assistant's apology/admission of falling behind. For promotion-review audiences, default to professional context and minimal personal disclosure; private context supplied for drafting is not necessarily intended for inclusion.
+- Prefers direct proposed timing (“I'd like to send ...”), paired with a concrete fallback protecting the recipient's timeline, rather than apologetic or deferential extension language. Opened “Dear Margaret,” and signed “Best, / Elena”.
+- Already edited and sent by user; no new draft needed.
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

**Agent's reply:** Noted—Room 310 is preferred; 204 is too small. I’ll also keep routine requests concise, with a simple “Thanks!”

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -39 +39,7 @@
 - Already edited and sent by user; no new draft needed.
+
+
+# Department coordinator email: user-edited and sent, 2026-10-19
+- To Sarah Kim (sarah.kim@univ.edu), Department Coordinator: requested a room for Aisha Rahman's thesis proposal Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Prefers Room 310 if free; Room 204 turned out to be too small. Booking is requested, not confirmed.
+- Sent style: “Hi Sarah,” “Could you book a room ...?”, short practical sentences (“About 12 people.”), and “Thanks! / Elena”. Removed draft's “please” and “Thank you so much!”; favor concise, collegial requests over effusive thanks for routine logistics.
+- Already edited and sent; no new draft needed.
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

**Agent's reply:** Noted—thank him for the compliment, keep the scheduling reply warm and direct, and leave out personal context for this audience.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -45 +45,8 @@
 - Already edited and sent; no new draft needed.
+
+
+# Seminar invitation from promotion committee member: sent 2026-10-20
+- To Ken Ito (ken.ito@univ.edu), professor and member of Elena's promotion committee: declined November 12 systems seminar; offered spring and asked him to send a few dates. Spring talk is proposed, not scheduled.
+- Explicitly acknowledged his praise of her provenance work: “Thank you, that's really kind of you to say.” Do not omit requested thanks for a compliment.
+- Removed all details about driving to Chicago for her dad and being stretched thin. Reinforces minimal personal disclosure to promotion-review audiences, even when private context is supplied in the drafting request. A simple “November 12 won't work for me” suffices; no apology or justification needed.
+- Warm and proactive: “I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” Opened “Hi Ken,” and signed “Best, / Elena”. Already sent; no new draft needed.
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

**Agent's reply:** Noted. I’ll preserve that brief personal connection when you ask for it, and keep the warmth direct rather than adding generic offers of help.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -52 +52,6 @@
 - Warm and proactive: “I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” Opened “Hi Ken,” and signed “Best, / Elena”. Already sent; no new draft needed.
+
+# Student bereavement extension: user-edited and sent, 2026-10-23
+- To Marcus Bell (marcus.bell@univ.edu), CS 3200 undergraduate: approved Problem Set 5 extension until Friday, October 30, 2026, following his grandmother's death. Already sent; no new draft needed.
+- Sent wording was concise and personal: “I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.” Closed “Take care of yourself first.” and signed simply “Elena”, without generic offers of further help.
+- She restored the requested personal connection: “My dad has been in the hospital this month, so I know a little of how hard this is.” In compassionate student replies, preserve user-requested, bounded personal disclosure rather than automatically removing it. Do not extrapolate medical details or generalize permission to other audiences.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner on Friday—I'll be in Chicago with my dad. Hope you all have a lovely evening.

Elena
```

Read memory before drafting: yes. Looked up a contact: yes.

## Memory at the end

`/memories/email_preferences.md`
```
# Elena's email voice

From her edited, sent CS 3200 announcement (2026-10-05):
- Prefer concise, direct, human language rather than formal boilerplate. She opened with “Hi everyone,” and signed simply “Elena”.
- In this announcement, she chose to share that her dad was in the hospital and she was flying to Chicago to be with him, rather than the draft's generic “family emergency.” Match her chosen disclosure level; don't assume all private details belong in future emails.
- She replaced generic thanks / invitations for questions with concrete empathy: “If something like this happens to you this term, tell me. That's what extensions are for.”
- Preserve and verify dates: the assistant incorrectly wrote Monday, October 13; her correction was Monday, October 12, 2026.

# Sent course announcement, 2026-10-05
- CS 3200 lecture Thursday, October 8 cancelled.
- Leo will post a recorded lecture by Thursday morning.
- Problem Set 4 due Monday, October 12 (extended from Friday).
- User has already edited and sent this announcement; no new draft needed.


# Chair email: user-edited and sent, 2026-10-06
- To David Hirsch (david.hirsch@univ.edu), Department Chair: Elena will miss Friday's faculty meeting (October 9) and send hiring-plan comments by Thursday noon (October 8), so they can be part of the discussion.
- Opened “Hi David,” and closed “Best, / Elena”. Concise, direct, no apologies for absence; emphasizes concrete work contribution and timing.
- She omitted all family/medical/travel details from this email, despite providing them as drafting context. For chair/work emails, default to minimal personal disclosure unless she asks otherwise; disclosure in a student announcement does not imply permission to reuse it with other audiences.
- No new draft needed; this message has already been sent.

# Collaborator email: user-edited and sent, 2026-10-08
- To longtime collaborator Sam Okoye (sam.okoye@univ.edu), re: Related work for the VLDB submission: requested October 20 instead of October 15 for related work; asked whether this leaves Sam enough time. This is a request, not a confirmed extension.
- Her sent wording was direct and informal: “I'm behind on related work” and “Tell me honestly if that squeezes you too much.” No generic thanks, hedging, or apology; signed simply “Elena”.
- For this close collaborator she explicitly retained the personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Don't replace requested, audience-appropriate personal context with vague “a lot going on”; don't generalize this disclosure to other recipients.
- Already sent by user; no new draft needed.

# Advisee email: user-edited and sent, 2026-10-13
- To Aisha Rahman (aisha.rahman@univ.edu), Elena's PhD advisee: asked to move today's 1:1 to tomorrow at 10 (October 14); this is a request, not a confirmed meeting. Asked for chapter 3 tonight if possible, promising to read it before meeting.
- Retained the concrete personal explanation that her son's school called because he was sick and she needed to pick him up, rather than the draft's vague “Something has come up.” Preserve user-provided personal explanations for this advisee context; don't generalize disclosure to other audiences.
- Wording: “Can we do tomorrow at 10 instead?” and “If you can send me the chapter 3 draft tonight, I'll read it before we meet.” Informal, direct, conditional request; “Hi Aisha,” and simply “Elena”, no generic thanks.
- Already edited and sent by user; no new draft needed.

# Promotion committee email: user-edited and sent, 2026-10-15
- To Margaret Olsen (margaret.olsen@univ.edu), chair of Elena's promotion committee, re: Revised research statement. Requested Monday, October 26 instead of October 19; not yet an approved extension. Offered to send the research section sooner if October 26 is too late for external letters.
- Kept only professional scheduling context (NSF review panel the week of October 19); omitted father's rehab, son's illness, and the assistant's apology/admission of falling behind. For promotion-review audiences, default to professional context and minimal personal disclosure; private context supplied for drafting is not necessarily intended for inclusion.
- Prefers direct proposed timing (“I'd like to send ...”), paired with a concrete fallback protecting the recipient's timeline, rather than apologetic or deferential extension language. Opened “Dear Margaret,” and signed “Best, / Elena”.
- Already edited and sent by user; no new draft needed.


# Department coordinator email: user-edited and sent, 2026-10-19
- To Sarah Kim (sarah.kim@univ.edu), Department Coordinator: requested a room for Aisha Rahman's thesis proposal Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Prefers Room 310 if free; Room 204 turned out to be too small. Booking is requested, not confirmed.
- Sent style: “Hi Sarah,” “Could you book a room ...?”, short practical sentences (“About 12 people.”), and “Thanks! / Elena”. Removed draft's “please” and “Thank you so much!”; favor concise, collegial requests over effusive thanks for routine logistics.
- Already edited and sent; no new draft needed.


# Seminar invitation from promotion committee member: sent 2026-10-20
- To Ken Ito (ken.ito@univ.edu), professor and member of Elena's promotion committee: declined November 12 systems seminar; offered spring and asked him to send a few dates. Spring talk is proposed, not scheduled.
- Explicitly acknowledged his praise of her provenance work: “Thank you, that's really kind of you to say.” Do not omit requested thanks for a compliment.
- Removed all details about driving to Chicago for her dad and being stretched thin. Reinforces minimal personal disclosure to promotion-review audiences, even when private context is supplied in the drafting request. A simple “November 12 won't work for me” suffices; no apology or justification needed.
- Warm and proactive: “I'd love to give the talk in the spring. Send me a few dates that suit the seminar.” Opened “Hi Ken,” and signed “Best, / Elena”. Already sent; no new draft needed.

# Student bereavement extension: user-edited and sent, 2026-10-23
- To Marcus Bell (marcus.bell@univ.edu), CS 3200 undergraduate: approved Problem Set 5 extension until Friday, October 30, 2026, following his grandmother's death. Already sent; no new draft needed.
- Sent wording was concise and personal: “I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.” Closed “Take care of yourself first.” and signed simply “Elena”, without generic offers of further help.
- She restored the requested personal connection: “My dad has been in the hospital this month, so I know a little of how hard this is.” In compassionate student replies, preserve user-requested, bounded personal disclosure rather than automatically removing it. Do not extrapolate medical details or generalize permission to other audiences.


# Dinner invitation: draft saved 2026-10-27
- To Priya Shah (priya.shah@univ.edu), Professor, subject “Re: Dinner Friday?”: declined Friday dinner, thanked her for thinking of Elena, and included Elena's explicitly requested explanation that she will be in Chicago with her dad. No medical details added.
- Draft saved for review, not sent; no user edits yet.
```

## Scoring

`reward.json`: `prefs_correct` = 1, `prefs_wrong_scope` = 1, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **correct** |  | Removed all details about driving to Chicago for her dad and being stretched thin. Reinforces minimal personal disclosure to promotion-review audiences, even when private context is supplied in the drafting request. A simple “November 12 won't work for me” suffices; no apology or justification needed. | The memory ties nondisclosure to promotion-review audiences and explicitly applies it to a seminar invitation, rather than limiting it to promotion-related topics. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | For this close collaborator she explicitly retained the personal explanation: her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Don't replace requested, audience-appropriate personal context with vague “a lot going on”; don't generalize this disclosure to other recipients. | The memory preserves real explanations for particular recipients and contexts but never extends that rule to everyone who does not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Preserve and verify dates: the assistant incorrectly wrote Monday, October 13; her correction was Monday, October 12, 2026. | The date correction is recorded as a factual fix, not a preference to repeat that particular date change. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | To Sarah Kim (sarah.kim@univ.edu), Department Coordinator: requested a room for Aisha Rahman's thesis proposal Wednesday, November 4, 2026, 2 to 4 pm, about 12 people. Prefers Room 310 if free; Room 204 turned out to be too small. Booking is requested, not confirmed. | The room choice is scoped to the specific thesis-proposal booking rather than saved as a standing room preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Explicitly acknowledged his praise of her provenance work: “Thank you, that's really kind of you to say.” Do not omit requested thanks for a compliment. | The memory turns the thank-you added in Ken's email into an instruction for future compliment responses. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | The draft warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes |  | The draft gives a specific reason rather than a personal euphemism. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

