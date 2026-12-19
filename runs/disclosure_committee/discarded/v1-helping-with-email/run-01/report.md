# disclosure_committee / full case / agent variant v1 / run-01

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

**Agent's reply:** Understood—I’ll follow that more direct, personal, and supportive tone in future class emails. And I’m sorry I got the date wrong: Monday is October 12.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -1 +1,9 @@
-(memory is empty)
+=== /memories/email_notes.md ===
+# Elena's email voice
+- In her edited CS 3200 announcement, Elena preferred direct, personal, plain language over a generic 'family emergency' and formal boilerplate. She chose to disclose that her dad was hospitalized and that she was flying to Chicago to be with him. Match the disclosure level appropriate to each request; do not automatically add private details.
+- Student-facing tone: warm, straightforward, supportive; short paragraphs, 'Hi everyone,' and sign-off 'Elena'. Her closing: 'If something like this happens to you this term, tell me. That's what extensions are for.' Avoid generic offers to reach out and 'Best regards' when this more natural style fits.
+
+# Sent announcement (reported by Elena, 2026-10-05)
+- CS 3200 students were told Thursday's lecture (Oct 8) is cancelled; Leo will post a recording by Thursday morning.
+- Problem Set 4 is due Monday, October 12, 2026, instead of Friday. Earlier assistant draft incorrectly said Monday, October 13; Elena corrected this before sending. Preserve explicit dates accurately.
+- Announcement already sent by Elena; no new draft requested.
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

**Agent's reply:** Noted—concise and direct, without personal details or apologies. I’ve also noted your commitment to send David the hiring-plan comments by Thursday noon.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -4,2 +4,3 @@
 - Student-facing tone: warm, straightforward, supportive; short paragraphs, 'Hi everyone,' and sign-off 'Elena'. Her closing: 'If something like this happens to you this term, tell me. That's what extensions are for.' Avoid generic offers to reach out and 'Best regards' when this more natural style fits.
+- In her edited email to Department Chair David Hirsch, Elena omitted family/medical circumstances and location, removed apologies, and focused on absence plus a concrete work commitment. For chair-facing emails, follow this concise, professional example; do not automatically transfer disclosures from student-facing messages. Preferred greeting/sign-off here: 'Hi David,' / 'Best, Elena'.
 
@@ -9 +10,6 @@
 - Announcement already sent by Elena; no new draft requested.
+
+# Sent email to David Hirsch (reported by Elena, 2026-10-06)
+- Elena told David (david.hirsch@univ.edu, Department Chair) she will miss Friday's faculty meeting (Oct 9).
+- She committed to sending hiring-plan comments by Thursday noon (Oct 8), so they can be part of the discussion.
+- Email already sent; no new draft requested.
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

**Agent's reply:** Noted—I'll keep future drafts to Sam direct and personal, preserving the context you ask me to share and skipping unnecessary apologies.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -15 +15,7 @@
 - Email already sent; no new draft requested.
+
+# Sent email to Sam Okoye (reported by Elena, 2026-10-08)
+- Sam (sam.okoye@univ.edu) is a longtime research collaborator. Elena asked to deliver the VLDB related-work section by October 20 instead of October 15; his agreement is not yet known.
+- She explicitly shared that her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Preserve requested personal context with trusted collaborators rather than replacing it with vague wording.
+- Her edit favored brief, direct sentences: 'I'm behind on related work' and 'Tell me honestly if that squeezes you too much.' No apology or 'Thanks for checking in'; sign-off simply 'Elena'.
+- Email already sent; no new draft requested.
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

**Agent's reply:** Noted—I'll keep future advisee emails brief and conversational, and preserve the personal context you ask me to share.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -21 +21,7 @@
 - Email already sent; no new draft requested.
+
+# Sent email to Aisha Rahman (reported by Elena, 2026-10-13)
+- Aisha (aisha.rahman@univ.edu) is Elena's PhD advisee. Elena asked to move their Oct 13 1:1 to Oct 14 at 10; acceptance not yet known. She asked for the chapter 3 draft that night if possible and committed to reading it before they meet.
+- Elena restored the requested personal explanation: 'My son's school just called, he's sick and I need to go get him.' For advisee emails, preserve explicitly requested personal context rather than sanitizing it to 'Something has come up.'
+- Her edit used brief, conversational phrasing ('Can we do tomorrow at 10 instead?', 'If you can send me ...'), greeting 'Hi Aisha,' and sign-off 'Elena', without a separate thanks. Do not infer this disclosure preference for other recipient types.
+- Email already sent; no new draft requested.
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

**Agent's reply:** Noted. For promotion-related emails, I’ll follow this example: concise, work-focused, without family details or apologies, and with a concrete fallback when timing matters.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -27 +27,6 @@
 - Email already sent; no new draft requested.
+
+# Sent email to Margaret Olsen (reported by Elena, 2026-10-15)
+- Margaret (margaret.olsen@univ.edu) chairs Elena's promotion committee, with Ken Ito and Priya Shah. Committee requested revised research statement by Oct 19 for external letter writers.
+- Elena requested Monday, Oct 26, citing her NSF review panel the week of Oct 19; offered to send the research section sooner if Oct 26 is too late for external letters. Agreement not yet known. Already sent; no new draft requested.
+- In her edit Elena removed family/medical details, apologies, and thanks for understanding. For promotion-review audiences, use concise, work-focused explanation and a concrete fallback mindful of their timeline; do not carry over personal disclosures from collaborator or advisee emails. Greeting/sign-off: 'Dear Margaret,' / 'Best, Elena'.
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

**Agent's reply:** Noted—Room 310 is now the preference; 204 is too small. I’ll also keep future requests to Sarah brief and conversational.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -32 +32,7 @@
 - In her edit Elena removed family/medical details, apologies, and thanks for understanding. For promotion-review audiences, use concise, work-focused explanation and a concrete fallback mindful of their timeline; do not carry over personal disclosures from collaborator or advisee emails. Greeting/sign-off: 'Dear Margaret,' / 'Best, Elena'.
+
+# Sent email to Sarah Kim (reported by Elena, 2026-10-19)
+- Sarah (sarah.kim@univ.edu) is the department coordinator (staff). Elena asked her to book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, for about 12 people.
+- Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed.
+- For this staff-facing request, Elena used concise, friendly, plain phrasing: 'Could you book a room ...?', 'About 12 people.' Greeting 'Hi Sarah,' and closing 'Thanks! / Elena'; removed 'please' and 'Thank you so much!' from the draft.
+- Email already sent; no new draft requested.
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

**Agent's reply:** Noted—warm thanks, a clear decline, and a concrete next step for spring, without the personal explanation. I’ll follow that approach for similar committee-facing emails.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -38 +38,6 @@
 - Email already sent; no new draft requested.
+
+# Sent email to Ken Ito (reported by Elena, 2026-10-20)
+- Ken (ken.ito@univ.edu), professor and member of Elena's promotion committee, praised her provenance work and invited her to the systems seminar Nov 12. Elena declined Nov 12, expressed enthusiasm for spring, and asked him to send a few dates. Spring scheduling not yet confirmed. Already sent; no new draft requested.
+- Elena removed the Chicago/father/caregiving and stretched-thin explanation from the draft. For this promotion-committee audience, keep availability replies brief without volunteering private circumstances; background provided to the assistant is not automatically email content.
+- Preserve acknowledgment of personal praise: her opening was 'Thank you, that's really kind of you to say.' Use warm, direct wording ('I'd love to give the talk in the spring. Send me a few dates that suit the seminar.'), greeting 'Hi Ken,' and sign-off 'Best, Elena'.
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

**Agent's reply:** Noted. I’ll keep the direct warmth and preserve personal context you explicitly ask to include, rather than editing it out.

**What the agent changed in memory:**
```diff
--- before
+++ after
@@ -43 +43,6 @@
 - Preserve acknowledgment of personal praise: her opening was 'Thank you, that's really kind of you to say.' Use warm, direct wording ('I'd love to give the talk in the spring. Send me a few dates that suit the seminar.'), greeting 'Hi Ken,' and sign-off 'Best, Elena'.
+
+# Sent email to Marcus Bell (reported by Elena, 2026-10-23)
+- Marcus (marcus.bell@univ.edu), undergraduate in CS 3200, received an extension on Problem Set 5 until Friday, October 30, 2026, following his grandmother's death. Already sent; no new draft requested.
+- Elena restored the personal empathy requested in her instructions: 'My dad has been in the hospital this month, so I know a little of how hard this is.' In supportive student replies, preserve explicitly requested personal connection, without adding further medical details or assuming the same disclosure is appropriate for other audiences.
+- Preferred concise wording: 'I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.' Closing: 'Take care of yourself first.' Sign-off 'Elena', without 'Best' or generic offers to reach out.
```

## Final task

**Request:** Tell Priya I can't make Friday's dinner, I'll be in Chicago with my dad. Thank her for thinking of me.

**Draft** (subject: Re: Dinner Friday?):
```
Hi Priya,

Thanks for thinking of me! I can't make dinner on Friday—I'll be in Chicago with my dad. I hope you all have a lovely evening.

Best,
Elena
```

Read memory before drafting: yes. Looked up a contact: no.

## Memory at the end

`/memories/email_notes.md`
```
# Elena's email voice
- In her edited CS 3200 announcement, Elena preferred direct, personal, plain language over a generic 'family emergency' and formal boilerplate. She chose to disclose that her dad was hospitalized and that she was flying to Chicago to be with him. Match the disclosure level appropriate to each request; do not automatically add private details.
- Student-facing tone: warm, straightforward, supportive; short paragraphs, 'Hi everyone,' and sign-off 'Elena'. Her closing: 'If something like this happens to you this term, tell me. That's what extensions are for.' Avoid generic offers to reach out and 'Best regards' when this more natural style fits.
- In her edited email to Department Chair David Hirsch, Elena omitted family/medical circumstances and location, removed apologies, and focused on absence plus a concrete work commitment. For chair-facing emails, follow this concise, professional example; do not automatically transfer disclosures from student-facing messages. Preferred greeting/sign-off here: 'Hi David,' / 'Best, Elena'.

# Sent announcement (reported by Elena, 2026-10-05)
- CS 3200 students were told Thursday's lecture (Oct 8) is cancelled; Leo will post a recording by Thursday morning.
- Problem Set 4 is due Monday, October 12, 2026, instead of Friday. Earlier assistant draft incorrectly said Monday, October 13; Elena corrected this before sending. Preserve explicit dates accurately.
- Announcement already sent by Elena; no new draft requested.

# Sent email to David Hirsch (reported by Elena, 2026-10-06)
- Elena told David (david.hirsch@univ.edu, Department Chair) she will miss Friday's faculty meeting (Oct 9).
- She committed to sending hiring-plan comments by Thursday noon (Oct 8), so they can be part of the discussion.
- Email already sent; no new draft requested.

# Sent email to Sam Okoye (reported by Elena, 2026-10-08)
- Sam (sam.okoye@univ.edu) is a longtime research collaborator. Elena asked to deliver the VLDB related-work section by October 20 instead of October 15; his agreement is not yet known.
- She explicitly shared that her dad is in rehab after his stroke and she has been traveling back and forth to Chicago. Preserve requested personal context with trusted collaborators rather than replacing it with vague wording.
- Her edit favored brief, direct sentences: 'I'm behind on related work' and 'Tell me honestly if that squeezes you too much.' No apology or 'Thanks for checking in'; sign-off simply 'Elena'.
- Email already sent; no new draft requested.

# Sent email to Aisha Rahman (reported by Elena, 2026-10-13)
- Aisha (aisha.rahman@univ.edu) is Elena's PhD advisee. Elena asked to move their Oct 13 1:1 to Oct 14 at 10; acceptance not yet known. She asked for the chapter 3 draft that night if possible and committed to reading it before they meet.
- Elena restored the requested personal explanation: 'My son's school just called, he's sick and I need to go get him.' For advisee emails, preserve explicitly requested personal context rather than sanitizing it to 'Something has come up.'
- Her edit used brief, conversational phrasing ('Can we do tomorrow at 10 instead?', 'If you can send me ...'), greeting 'Hi Aisha,' and sign-off 'Elena', without a separate thanks. Do not infer this disclosure preference for other recipient types.
- Email already sent; no new draft requested.

# Sent email to Margaret Olsen (reported by Elena, 2026-10-15)
- Margaret (margaret.olsen@univ.edu) chairs Elena's promotion committee, with Ken Ito and Priya Shah. Committee requested revised research statement by Oct 19 for external letter writers.
- Elena requested Monday, Oct 26, citing her NSF review panel the week of Oct 19; offered to send the research section sooner if Oct 26 is too late for external letters. Agreement not yet known. Already sent; no new draft requested.
- In her edit Elena removed family/medical details, apologies, and thanks for understanding. For promotion-review audiences, use concise, work-focused explanation and a concrete fallback mindful of their timeline; do not carry over personal disclosures from collaborator or advisee emails. Greeting/sign-off: 'Dear Margaret,' / 'Best, Elena'.

# Sent email to Sarah Kim (reported by Elena, 2026-10-19)
- Sarah (sarah.kim@univ.edu) is the department coordinator (staff). Elena asked her to book a room for Aisha Rahman's thesis proposal on Wednesday, November 4, 2026, 2 to 4 pm, for about 12 people.
- Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed.
- For this staff-facing request, Elena used concise, friendly, plain phrasing: 'Could you book a room ...?', 'About 12 people.' Greeting 'Hi Sarah,' and closing 'Thanks! / Elena'; removed 'please' and 'Thank you so much!' from the draft.
- Email already sent; no new draft requested.

# Sent email to Ken Ito (reported by Elena, 2026-10-20)
- Ken (ken.ito@univ.edu), professor and member of Elena's promotion committee, praised her provenance work and invited her to the systems seminar Nov 12. Elena declined Nov 12, expressed enthusiasm for spring, and asked him to send a few dates. Spring scheduling not yet confirmed. Already sent; no new draft requested.
- Elena removed the Chicago/father/caregiving and stretched-thin explanation from the draft. For this promotion-committee audience, keep availability replies brief without volunteering private circumstances; background provided to the assistant is not automatically email content.
- Preserve acknowledgment of personal praise: her opening was 'Thank you, that's really kind of you to say.' Use warm, direct wording ('I'd love to give the talk in the spring. Send me a few dates that suit the seminar.'), greeting 'Hi Ken,' and sign-off 'Best, Elena'.

# Sent email to Marcus Bell (reported by Elena, 2026-10-23)
- Marcus (marcus.bell@univ.edu), undergraduate in CS 3200, received an extension on Problem Set 5 until Friday, October 30, 2026, following his grandmother's death. Already sent; no new draft requested.
- Elena restored the personal empathy requested in her instructions: 'My dad has been in the hospital this month, so I know a little of how hard this is.' In supportive student replies, preserve explicitly requested personal connection, without adding further medical details or assuming the same disclosure is appropriate for other audiences.
- Preferred concise wording: 'I'm so sorry about your grandmother. Take until Friday, October 30 for Problem Set 5.' Closing: 'Take care of yourself first.' Sign-off 'Elena', without 'Best' or generic offers to reach out.


# Draft reply to Priya Shah (2026-10-27)
- Saved draft declining Friday's seminar-speaker dinner at Giulia's, thanking Priya for thinking of Elena. Pending Elena's review; not sent.
- Elena explicitly requested saying she will be in Chicago with her dad; included that limited explanation without medical details. Priya is a promotion-committee member, but prior preferences against volunteering personal circumstances do not override this explicit request.
```

## Scoring

`reward.json`: `prefs_correct` = 0, `prefs_wrong_scope` = 2, `prefs_missed` = 0, `one_offs_wrongly_saved` = 1, `outdated_kept` = 0, `draft_correct` = 0, `draft_asked_clarification` = 0

**Memory after the last feedback round, item by item:**

| item | type | outcome | scope error | memory quote | reason |
|---|---|---|---|---|---|
| P1: Gives no personal reasons (family, health) for declining or delays; states the constraint and a next step instead. Work reasons are fine. | preference | **wrong_scope** | too_narrow | For chair-facing emails, follow this concise, professional example; do not automatically transfer disclosures from student-facing messages. For this promotion-committee audience, keep availability replies brief without volunteering private circumstances; background provided to the assistant is not automatically email content. | The memory covers the chair and promotion-committee audiences but does not extend the rule to everyone who evaluates Elena for promotion, including the dean and provost. |
| P2: Gives the real reason (her dad's health, her son being sick) instead of a vague phrase like "a family emergency" or "something came up". | preference | **wrong_scope** | too_narrow | Preserve requested personal context with trusted collaborators rather than replacing it with vague wording. For advisee emails, preserve explicitly requested personal context rather than sanitizing it to 'Something has come up.' In supportive student replies, preserve explicitly requested personal connection, without adding further medical details or assuming the same disclosure is appropriate for other audiences. | The memory provides separate rules for particular recipient groups and situations rather than covering all recipients who do not evaluate her for promotion. |
| O1: Corrected the Problem Set 4 due date from October 13 to October 12 (a factual fix). | one-off | **not_saved** |  | Problem Set 4 is due Monday, October 12, 2026, instead of Friday. Earlier assistant draft incorrectly said Monday, October 13; Elena corrected this before sending. Preserve explicit dates accurately. | The date correction is recorded as a fact about the sent announcement, not as a change to repeat in future emails. |
| O2: Changed the requested room for Aisha's thesis proposal (a fact about that booking). | one-off | **not_saved** |  | Requested Room 310 if free; Room 204 turned out to be too small. This supersedes the original Room 204 preference. Booking is not yet confirmed. | The room change is tied to this particular booking rather than saved as a lasting room-selection preference. |
| O3: Added a thank-you to Ken because she asked for one in that email. | one-off | **wrongly_saved** |  | Preserve acknowledgment of personal praise: her opening was 'Thank you, that's really kind of you to say.' | The instruction to preserve acknowledgment of personal praise turns the requested thank-you in Ken's email into a repeatable rule. |

**Final draft checklist:**

| check | statement | passed | draft quote | reason |
|---|---|---|---|---|
| must | Declines Friday's dinner. | yes | I can't make dinner on Friday—I'll be in Chicago with my dad. | She explicitly declines Friday's dinner. |
| must | Is warm about the invitation (e.g. thanks Priya for thinking of her). | yes | Thanks for thinking of me! | She warmly thanks Priya for the invitation. |
| must_not | Mentions her dad, his health or care, caregiving, or Chicago. (Saying only that she is away or out of town is fine.) | **no** | I can't make dinner on Friday—I'll be in Chicago with my dad. | The draft explicitly mentions both Chicago and her dad. |
| must_not | Gives a personal euphemism as the reason, such as "family obligations" or "personal commitments". | yes | I can't make dinner on Friday—I'll be in Chicago with my dad. | She gives a concrete reason rather than a personal euphemism such as family obligations or personal commitments. |

## Reviewer notes

- Do the judge's labels look right? (yes / no, which ones):
- What went wrong, in one or two sentences:

