# Transcript: the Shelf example

The worked example of the interactive prompts, run on one idea in one sitting. Each prompt is a
session. Session turns are numbered `<prompt>-s<n>`. Designer turns are numbered `<prompt>-<n>`, and
these are the numbers the pages' traces use: `[t:02-9]` on a page points at **Designer (02-9)**
below. `[t:kit]` marks a fixed line of the kit, which no turn produced.

The designer starts with this idea and nothing more decided:

> **Shelf**: a small web application where a reading group keeps a shared list of books. A member
> adds a book, says who suggested it, and marks it read with a one-line note. A facilitator sets
> the next meeting's book and can remove a book. Anyone with the link can see the list; only
> members and the facilitator can change it. Out of scope: buying books, ratings, more than one
> group per list. Later: a reminder before each meeting.

(The name "Shelf" is the designer's label for this transcript. The session never asks for it, and
it appears on no page.)

---

## Session 01: `01_product.md`

**Session (01-s1):** Who is it for? (who = ______) What outcome do they want? (outcome = ______)
What does the application let them do? (does = ______)

**Designer (01-1):** who = a small reading group: its members, and the facilitator who runs the
meetings. outcome = one shared list of the books they have suggested and read, and everyone knowing
which book the next meeting is about. does = a member adds a book and says who suggested it, and
marks a book read with a one-line note; the facilitator sets the next meeting's book and can remove
a book; anyone with the link can see the list; only members and the facilitator can change it.

**Session (01-s2):** **Step 2, Purpose (P1).**

*Explain.* One sentence of purpose anchors every later decision. An outcome you can observe is what
tells the builder when the work is done.

*Draft.*

> Helps a small reading group keep one shared list of the books it has suggested and read, and
> know the next meeting's book, by letting members add books and mark them read and letting the
> facilitator set the next meeting's book. [t:01-1]
> Today [BRACKETS: what the problem costs the group now, in time or effort]. [t:?]
> It works when [BRACKETS: the observable outcome that shows it works]. [t:?]

Example (not for the page): "Helps a small reading group agree on its next book by collecting each
member's picks and showing the one most chose."

*Your turn.* P1: what problem does it solve, for whom, and which observable outcome shows it works?

**Designer (01-2):** Today the list lives in a chat thread and in one person's notebook.
Suggestions get lost in the scroll, and before every meeting someone has to ask what we are reading
next. It works when anyone who opens the link sees every suggested book with who suggested it,
which books the group has read with their notes, and the next meeting's book, without asking
anyone.

**Session (01-s3):** Revised draft, no brackets left:

> Helps a small reading group keep one shared list of the books it has suggested and read, and
> know the next meeting's book, by letting members add books and mark them read and letting the
> facilitator set the next meeting's book. [t:01-1]
> Today the list lives in a chat thread and in one person's notebook, so suggestions get lost and
> someone has to ask before every meeting what the group is reading next. [t:01-2]
> It works when anyone who opens the link sees every suggested book with who suggested it, which
> books the group has read with their notes, and the next meeting's book, without asking anyone.
> [t:01-2]

*Reflect.* Captured: purpose, problem and outcome.

**Step 3, Users (P2).**

*Explain.* A kind of user found late is the costliest gap: it changes who may do what and what is
remembered.

*Draft.*

> - Member: adds books and marks them read. [t:01-1]
> - Facilitator: sets the next meeting's book and removes books. [t:01-1]
> - Visitor: anyone with the link, who sees the list. [t:01-1]

*Your turn.* P2: who are all the kinds of user, including anyone who administers it, or is it
stated to be single-user? You have named no one who administers it: who does?

**Designer (01-3):** Those three. The facilitator is also a member and can do anything a member
can. The application itself, for every group that uses it, is run by me as the operator: I host it
and look after it, and I take no part in any group's list.

**Session (01-s4):** Revised draft:

> - Member: adds books and marks them read. [t:01-1]
> - Facilitator: sets the next meeting's book and removes books, and can also do anything a member
>   can. [t:01-3]
> - Visitor: anyone with the link, who sees the list and changes nothing. [t:01-1]
> - Operator: hosts and looks after the application for every group that uses it, and takes no
>   part in any group's list. [t:01-3]

*Reflect.* Captured: 4 kinds of user.

**Step 4, Scope (P3).**

*Explain.* The In list fixes the capability pages and the roadmap, in this order. An explicit Out
and Later list stops scope from growing during the build.

*Draft.* In your words, in the order you gave them:

> ### In
> 1. Add a book [t:01-1]
> 2. Mark a book read [t:01-1]
> 3. Set the next meeting's book [t:01-1]
> 4. Remove a book [t:01-1]
> 5. See the list [t:01-1]
>
> ### Out
> - [BRACKETS: what is excluded]
>
> ### Later
> - [BRACKETS: what is deferred]

*Your turn.* P3: what is explicitly out of scope or deferred? And please confirm the order of the
In list: that order is the founding order.

**Designer (01-4):** Out: buying books; ratings; more than one group per list. Later: a reminder
before each meeting. For the order, put "See the list" first, since everything else shows up
there; then add, mark read, set the next meeting's book, remove.

**Session (01-s5):** Revised draft:

> ### In
> 1. See the list [t:01-4]
> 2. Add a book [t:01-4]
> 3. Mark a book read [t:01-4]
> 4. Set the next meeting's book [t:01-4]
> 5. Remove a book [t:01-4]
>
> ### Out
> - Buying books. [t:01-4]
> - Ratings. [t:01-4]
> - More than one group per list. [t:01-4]
>
> ### Later
> - A reminder before each meeting. [t:01-4]

*Reflect.* Captured: 5 capabilities in, 3 out, 1 later.

**Step 5, Assumptions and constraints (P12).**

*Explain.* An assumption that turns out wrong forces rework; stating it now lets the builder see
the risk. A binding constraint limits every choice the builder makes.

*Draft.*

> - [BRACKETS: what is assumed about users, and what happens if it is wrong]
> - [BRACKETS: what is assumed about inputs, and what happens if it is wrong]
> - [BRACKETS: what is assumed about outside services, and what happens if it is wrong]

*Your turn.* P12: what is assumed about users, inputs and outside services, and what happens if an
assumption is wrong? Which constraints bind (a deadline, a required technology)?

**Designer (01-5):** Users: a group is small, a handful of people up to about twenty, who know and
trust each other. If a group is larger, the list just gets longer and nothing else changes. Inputs:
members do not pretend to be one another. If someone does, they can change the list under another
member's name, and the facilitator has to remove the wrong entries. Outside services: it needs none
at all, not even email. If a group wants to be reminded, that is the Later item. No deadline and no
required technology: no constraint binds.

**Session (01-s6):** Revised draft:

> - A group is small, from a handful of people up to about twenty, who know and trust each other;
>   if a group is larger, the list is longer and nothing else changes. [t:01-5]
> - Members do not pretend to be one another; if one does, they can change the list under another
>   member's name, and the facilitator removes the wrong entries. [t:01-5]
> - The application needs no outside service, not even email; a group that wants reminders waits
>   for the Later item. [t:01-5]

Written to `notes.md`: `CARRY constraints.md#binding-constraints P12 none binds [t:01-5]`. Since
none binds, the page has no binding-constraints link line.

*Reflect.* Captured: 3 assumptions, 0 binding constraints carried.

**Step 6, Alignment check.** Read against the purpose sentence: "See the list" is the outcome
itself; "Add a book" and "Mark a book read" keep the list of suggested and read books; "Set the
next meeting's book" is the "know the next meeting's book" half; "Remove a book" keeps the list
right when a member has entered something wrong (your second assumption). Every capability serves
the purpose; nothing to keep, move or drop.

**Step 7, Save.** The session shows the whole page in the Output skeleton: the revised drafts of
steps 2 to 5 under `## Purpose`, `## Users`, `## Assumptions and constraints` and `## Scope`, with
the In list linking `capabilities/01_see_the_list.md` to `capabilities/05_remove_a_book.md`. (It is
not repeated here; it is `spec/product.md` word for word.) Say "all set" or "save it" to save.

**Designer (01-6):** All set.

**Session (01-s7):** Saved `spec/product.md`. Next prompt: `02_capabilities.md`.
DONE 01_product spec/product.md

---

## Session 02: `02_capabilities.md`

**Session (02-s1):** Read `spec/product.md`: five capabilities in the In list. `notes.md` holds one
carried line (`none binds`) and no forced case for this prompt.

**Step 1, Triggers (K1 to K11).**

*Explain.* A triggered family is owed by the spec. One that does not fire is kept as `Not owed`
with its reason, so the builder knows it was considered and not forgotten.

*Draft.* By the boundary table of the question list, section 3:

> - K1 fires: sharing between people and roles: "only members and the facilitator can change it" [t:01-1]
> - K2 fires: names of people are kept: "says who suggested it" [t:01-1]
> - K3 does not fire: no outside service is named: "it needs none at all, not even email" [t:01-5]
> - K4 does not fire: nobody is told anything outside the screen; reminders are deferred: "Later: a reminder before each meeting" [t:01-4]
> - K5 does not fire: no money is mentioned: "Out: buying books" [t:01-4]
> - K6 does not fire: no model, assistant or generated content; users create everything: "a member adds a book and says who suggested it" [t:01-1]
> - K7 [fires or not: whether the people with the link are the public, or only the group's own named people]: "anyone with the link can see the list" [t:01-1]
> - K8 does not fire: the list ships empty and users create all content: "a member adds a book and says who suggested it" [t:01-1]
> - K9 does not fire: no second language, currency, region or time zone is named: "a small reading group" [t:01-1]
> - K10 does not fire: no report, summary, download or export is named: "anyone with the link can see the list" [t:01-1]
> - K11 fires: others use it as a hosted service: "run by me as the operator: I host it" [t:01-3]

*Your turn.* Please confirm or change each line. K7: are the people with the link the public, or
only the group's own named people? No K4, K5, K6 or K8 fires, so no capability needs naming for
them.

**Designer (02-1):** K7: the link can be passed on to anyone, so treat the visitors as the public.
The rest looks good.

**Session (02-s2):** Written to `notes.md` under `## Triggers`, the K7 line as
`K7 fires: the link can be passed on to anyone, so the visitors are the public [t:02-1]`.

*Reflect.* Captured: K1, K2, K7, K11 fire; K3, K4, K5, K6, K8, K9, K10 do not.

### Capability 1: See the list (`spec/capabilities/01_see_the_list.md`)

**Step 2, Goal and main course (P4).**

*Explain.* The goal says what the user gets; the main course is the steps the user takes,
described as actions and results, never as screens.

*Draft.*

> Goal: Anyone who opens the list's link sees the group's whole list. [t:01-1]
> 1. A person opens the list's link. [t:01-1]
> 2. They see every suggested book with who suggested it, the books read with their notes, and the
>    next meeting's book, [BRACKETS: in what order]. [t:01-2]

Example (not for the page): "1. The member picks up to three books. 2. The member sees their picks
saved and the group's current leader."

*Your turn.* P4: what does See the list let the user do, and with what result? In what order do
the books appear?

**Designer (02-2):** Yes. The next meeting's book comes first. Then the books not yet read, newest
first, then the books read, most recently read first. Each book shows who suggested it, and a read
book shows its note.

**Session (02-s3):** Revised:

> Goal: Anyone who opens the list's link sees the group's whole list: the next meeting's book, the
> books not yet read and the books read. [t:02-2]
> 1. A person opens the list's link. [t:02-2]
> 2. They see the next meeting's book first, then the books not yet read, newest first, then the
>    books read, most recently read first. [t:02-2]
> 3. Each book shows who suggested it, and each read book shows its note. [t:02-2]

*Reflect.* Captured: goal and 3 steps.

**Step 3, Rules (P5).**

*Explain.* Unstated limits are the most common late change, and storage and error handling depend
on them.

*Draft.* `- [BRACKETS: what input See the list accepts, with which limits]`

*Your turn.* P5: what input does See the list accept, with which limits and rules?

**Designer (02-3):** It takes nothing: no search and no filter, the list is short. A visitor sees
exactly what a member sees, but cannot change anything.

**Session (02-s4):** Revised: `- The list takes no input: there is no search and no filter. [t:02-3]`
What a visitor may see and do is who may do what, which `04_access.md` writes; it is kept off this
page and taken from this turn there.

*Reflect.* Captured: 1 rule.

**Step 4, Triggered families.** No K4, K5, K6 or K8 fired, so nothing is asked here.
*Reflect.* Captured: no triggered family on See the list.

**Step 5, When something goes wrong (P6).**

*Explain.* The builder cannot invent what the user is told or how they recover without deciding on
your behalf.

*Draft.*

> - A link that matches no list: [BRACKETS: what the person sees; how they recover]
> - The list cannot be loaded: [BRACKETS: what the person sees; how they recover]

*Your turn.* P6: what happens when something goes wrong in See the list, what does the user see,
and how do they recover?

**Designer (02-4):** If the link does not match any list, or the list was deleted, the person is
told there is no list at that link and to ask their facilitator for the right one. If the list
cannot be loaded, they are told to try again in a moment.

**Session (02-s5):** Revised:

> - A link that matches no list, or a list that was deleted: the person is told there is no list at
>   that link and to ask their facilitator for the right one. [t:02-4]
> - The list cannot be loaded: the person is told to try again in a moment. [t:02-4]

*Reflect.* Captured: 2 failure cases.

**Step 6, Empty, none and waiting (P7).**

*Explain.* This family is deferrable; you may leave it open without harm to the rest.

*Draft.* `[BRACKETS: what is shown with no books yet, with no next meeting's book, and while loading]`

*Your turn.* P7: what does the screen show for See the list with no data yet, no results, or while
it waits?

**Designer (02-5):** With no books yet, say the list is empty, and invite a member to add the first
book. With no next meeting's book set, say none is set yet. While loading, just show that it is
loading.

**Session (02-s6):** Revised:

> - No books yet: the list says it is empty, and a member is invited to add the first book. [t:02-5]
> - No next meeting's book: the list says none is set yet. [t:02-5]
> - While loading: the list shows that it is loading. [t:02-5]

*Reflect.* Captured: empty, none and waiting.

**Step 7, Example and done when (P8).**

*Explain.* The example becomes the first failing test; each Done-when line becomes another.

*Draft.* `Input: [BRACKETS: one concrete list and who opens it]. Expected: [BRACKETS: what they see].`
Done when: the order of step 2; the notes of step 2; the no-list message of step 5; the empty and
none messages of step 6.

*Your turn.* P8: how will we know See the list works: an example with its expected result?

**Designer (02-6):** A list where "Middlemarch" is set for the next meeting, "Piranesi" was
suggested by Ana and is not read, and "Beloved" was suggested by Tom and is read with the note
"Hard, and worth it." A visitor opens the link and sees Middlemarch first as the next meeting's
book, then Piranesi with "suggested by Ana", then Beloved marked read with its note. The next
meeting's book is shown at the top only, not again below.

**Session (02-s7):** Revised: the example as you gave it, the Done-when lines as drafted, and in
the main course a fourth step: "The next meeting's book is not shown a second time among the books
below. [t:02-6]"

*Reflect.* Captured: one example, 4 done-when lines.

**Step 8, See also, then save.** Links: [List](../data.md#list), [Book](../data.md#book),
[Next meeting](../data.md#next-meeting), [Who may do what](../access.md#who-may-do-what) (K1
fired). `03_data_and_rules.md` and `04_access.md` create those headings. The session shows the
whole page as saved in `spec/capabilities/01_see_the_list.md`. Say "all set" or "save it".

**Designer (02-7):** All set.

**Session (02-s8):** Saved. Next capability: Add a book.

### Capability 2: Add a book (`spec/capabilities/02_add_a_book.md`)

**Step 2, Goal and main course (P4).**

*Explain.* The goal says what the user gets; the main course is actions and results, never screens.

*Draft.*

> Goal: A member adds a book to the list and says who suggested it. [t:01-1]
> 1. A member gives [BRACKETS: what they give for a book] and who suggested it. [t:01-1]
> 2. [BRACKETS: what the member sees once it is added]

*Your turn.* P4: what does Add a book let the user do, and with what result?

**Designer (02-8):** The member gives the title, the author and who suggested it, and then sees the
book on the list straight away, at the top of the books not yet read. A facilitator can add a book
too.

**Session (02-s9):** Revised:

> 1. A member gives the book's title, its author and who suggested it. [t:02-8]
> 2. The member sees the book on the list straight away, at the top of the books not yet read. [t:02-8]

Who may create a book is part of the book's life, which `data.md` owns: "a facilitator can add a
book too" goes there in `03_data_and_rules.md`, with this turn.

*Reflect.* Captured: goal and 2 steps.

**Step 3, Rules (P5).**

*Explain.* Unstated limits are the most common late change.

*Draft.*

> - Title: [BRACKETS: required? limit]
> - Author: [BRACKETS: required? limit]
> - Who suggested it: [BRACKETS: required? limit; typed in or chosen from the members?]

*Your turn.* P5: what input does Add a book accept, with which limits and rules?

**Designer (02-9):** Title is required, up to 200 characters. Author is optional, since some books
are anthologies, up to 100 characters. Who suggested it is required, a name typed in, up to 60
characters: it can be someone outside the group, so it is not picked from the members. The same
title and author cannot be on the list twice.

**Session (02-s10):** Revised:

> - Title: required, up to 200 characters. [t:02-9]
> - Author: optional, since some books are anthologies; up to 100 characters. [t:02-9]
> - Who suggested it: required, a name typed in, up to 60 characters; it may be someone outside the
>   group, so it is not chosen from the members. [t:02-9]
> - The same title and author cannot be on the list twice. [t:02-9]

*Reflect.* Captured: 4 rules.

**Step 4, Triggered families.** None fired. *Reflect.* Captured: no triggered family on Add a book.

**Step 5, When something goes wrong (P6).**

*Explain.* What the user is told, and how they recover, is yours to decide.

*Draft.*

> - A required field is missing or a field is too long: [BRACKETS]
> - The book is already on the list: [BRACKETS]
> - A visitor tries to add a book: [BRACKETS]
> - The book is not saved: [BRACKETS]

*Your turn.* P6: what happens when something goes wrong in Add a book, what does the user see, and
how do they recover?

**Designer (02-10):** Missing or too-long field: say which field and its limit, and keep what they
typed. Already on the list: say so and show where it is. A visitor who tries: they cannot; say only
members can add books and to ask the facilitator for the invite link. If the save fails: say it was
not saved and keep what they typed so they can try again.

**Session (02-s11):** Revised:

> - A required field is missing or a field is too long: the member is told which field and its
>   limit, and what they typed is kept. [t:02-10]
> - The book is already on the list: the member is told so and shown where it is. [t:02-10]
> - A visitor tries to add a book: they are told only members can add books and to ask the
>   facilitator for the invite link. [t:02-10]
> - The book is not saved: the member is told it was not saved, and what they typed is kept so they
>   can try again. [t:02-10]

*Reflect.* Captured: 4 failure cases.

**Step 6, Empty, none and waiting (P7).**

*Explain.* Deferrable; you may leave it open.

*Draft.* `[BRACKETS: what is shown while the book is being saved]`

*Your turn.* P7: what does the screen show for Add a book with no data yet, no results, or while it
waits?

**Designer (02-11):** While saving, show that it is saving; how it shows that is up to the builder.
Nothing else here.

**Session (02-s12):** Revised: `While saving, the member is shown that the book is being saved.
[t:02-11]` How it is shown is the builder's: noted for `left_to_builder.md`, with this turn.

*Reflect.* Captured: empty, none and waiting.

**Step 7, Example and done when (P8).**

*Explain.* The example becomes the first failing test.

*Draft.* `Input: [BRACKETS]. Expected: [BRACKETS].` Done when: the result of step 2; the four
recoveries of step 5.

*Your turn.* P8: how will we know Add a book works: an example with its expected result?

**Designer (02-12):** Ana adds "Piranesi" by Susanna Clarke, suggested by Tom: it appears at the top
of the books not yet read with "suggested by Tom". Then adding "piranesi" by "susanna clarke" is
refused as already on the list: capital letters don't make it a different book.

**Session (02-s13):** Revised: the example as given, and the rule of step 3 sharpened: "The same
title and author cannot be on the list twice; capital letters do not make a book different.
[t:02-12]" Done when: five lines.

*Reflect.* Captured: one example, 5 done-when lines.

**Step 8, See also, then save.** Links: [Book](../data.md#book),
[Who may do what](../access.md#who-may-do-what). The session shows the whole page as saved in
`spec/capabilities/02_add_a_book.md`. Say "all set" or "save it".

**Designer (02-13):** All set.

**Session (02-s14):** Saved. Next capability: Mark a book read.

### Capability 3: Mark a book read (`spec/capabilities/03_mark_a_book_read.md`)

**Step 2, Goal and main course (P4).**

*Explain.* The goal says what the user gets; the main course is actions and results.

*Draft.*

> Goal: A member marks a book read, with a one-line note. [t:01-1]
> 1. A member chooses a book and writes a one-line note. [t:01-1]
> 2. [BRACKETS: what they see afterwards; read for the group or for that member only?]

*Your turn.* P4: what does Mark a book read let the user do, and with what result?

**Designer (02-14):** It is marked read for the whole group, once, not per person. The member who
marks it writes the note, and the book moves to the books read with the note, the member's name and
the date it was marked.

**Session (02-s15):** Revised:

> Goal: A member marks a book the group has read, with a one-line note. [t:02-14]
> 1. A member chooses a book not yet read and writes a one-line note. [t:02-14]
> 2. The member sees the book move to the books read, with the note, the member's name and the date
>    it was marked. [t:02-14]

and for `## Rules`: "A book is marked read once, for the whole group, not once per person.
[t:02-14]"

*Reflect.* Captured: goal and 2 steps.

**Step 3, Rules (P5).**

*Explain.* Unstated limits are the most common late change.

*Draft.* `- Note: [BRACKETS: required? limit]` `- The date: [BRACKETS: typed or taken from the day?]`

*Your turn.* P5: what input does Mark a book read accept, with which limits and rules?

**Designer (02-15):** The note is required, one line, up to 140 characters. Only a book not yet read
can be marked. The date is the day it is marked; nobody types it.

**Session (02-s16):** Revised:

> - A book is marked read once, for the whole group, not once per person. [t:02-14]
> - Note: required, one line, up to 140 characters. [t:02-15]
> - Only a book not yet read can be marked read. [t:02-15]
> - The date is the day the book is marked; nobody types it. [t:02-15]

*Reflect.* Captured: 4 rules.

**Step 4, Triggered families.** None fired. *Reflect.* Captured: no triggered family on Mark a book
read.

**Step 5, When something goes wrong (P6).**

*Explain.* What the user is told, and how they recover, is yours to decide.

*Draft.*

> - The note is missing or too long: [BRACKETS]
> - Someone else marked the book read meanwhile: [BRACKETS]
> - The book was removed meanwhile: [BRACKETS]
> - A visitor tries: [BRACKETS]
> - The mark is not saved: [BRACKETS]

*Your turn.* P6: what happens when something goes wrong in Mark a book read, what does the user
see, and how do they recover?

**Designer (02-16):** Note missing or too long: say so and keep it. Already marked by someone else
meanwhile: say it was already marked read, and show their note. Removed meanwhile: say it is no
longer on the list. A visitor, or a failed save: the same as for adding.

**Session (02-s17):** Revised:

> - The note is missing or too long: the member is told so, and the note is kept. [t:02-16]
> - Another member marked the book read meanwhile: the member is told it was already marked read and
>   shown that member's note. [t:02-16]
> - The book was removed meanwhile: the member is told it is no longer on the list. [t:02-16]
> - A visitor tries to mark a book read: they are told only members can change the list and to ask
>   the facilitator for the invite link. [t:02-16]
> - The mark is not saved: the member is told it was not saved, and the note is kept so they can try
>   again. [t:02-16]

The visitor and failed-save lines now hold in two capabilities; `03_data_and_rules.md` will offer
to move them to `rules.md`.

*Reflect.* Captured: 5 failure cases.

**Step 6, Empty, none and waiting (P7).**

*Explain.* Deferrable.

*Draft.* `[BRACKETS: what is shown while the mark is being saved]`

*Your turn.* P7: what does the screen show for Mark a book read with no data yet, no results, or
while it waits?

**Designer (02-17):** Nothing beyond showing that it is saving, the same as for adding.

**Session (02-s18):** Revised: `While saving, the member is shown that the mark is being saved.
[t:02-17]`

*Reflect.* Captured: empty, none and waiting.

**Step 7, Example and done when (P8).**

*Explain.* The example becomes the first failing test.

*Draft.* `Input: [BRACKETS]. Expected: [BRACKETS].` Done when: the result of step 2 and the
recoveries of step 5.

*Your turn.* P8: how will we know Mark a book read works: an example with its expected result?

**Designer (02-18):** Tom marks "Piranesi" read with the note "Strange and lovely." Piranesi leaves
the books not yet read and appears first among the books read, with the note, "marked by Tom" and
today's date.

**Session (02-s19):** Revised: the example as given; Done when: six lines.

*Reflect.* Captured: one example, 6 done-when lines.

**Step 8, See also, then save.** Links: [Book](../data.md#book), [Member](../data.md#member),
[Who may do what](../access.md#who-may-do-what). The session shows the whole page as saved in
`spec/capabilities/03_mark_a_book_read.md`. Say "all set" or "save it".

**Designer (02-19):** All set.

**Session (02-s20):** Saved. Next capability: Set the next meeting's book.

### Capability 4: Set the next meeting's book (`spec/capabilities/04_set_the_next_meetings_book.md`)

**Step 2, Goal and main course (P4).**

*Explain.* The goal says what the user gets; the main course is actions and results.

*Draft.*

> Goal: The facilitator sets the next meeting's book. [t:01-1]
> 1. The facilitator chooses [BRACKETS: which books may be chosen; anything else given?]
> 2. [BRACKETS: what everyone sees afterwards]

*Your turn.* P4: what does Set the next meeting's book let the user do, and with what result?

**Designer (02-20):** The facilitator picks one book from the list that is not yet read, and gives
the meeting's date. Everyone then sees it at the top of the list with the date. Setting another book
replaces it; there is only ever one next meeting's book.

**Session (02-s21):** Revised:

> Goal: The facilitator sets which book the next meeting is about, and the meeting's date. [t:02-20]
> 1. The facilitator chooses a book from the list that is not yet read and gives the meeting's date. [t:02-20]
> 2. Everyone who opens the list sees that book at the top, with the date. [t:02-20]

and for `## Rules`: "There is only ever one next meeting's book; setting another replaces it.
[t:02-20]"

*Reflect.* Captured: goal and 2 steps.

**Step 3, Rules (P5).**

*Explain.* Unstated limits are the most common late change.

*Draft.* `- The book: [BRACKETS]` `- The date: [BRACKETS: required? which dates are allowed?]`

*Your turn.* P5: what input does Set the next meeting's book accept, with which limits and rules?

**Designer (02-21):** The book must be on the list and not yet read. The date is required and cannot
be in the past. Only the facilitator can set it.

**Session (02-s22):** Revised:

> - There is only ever one next meeting's book; setting another replaces it. [t:02-20]
> - The book must be on the list and not yet read. [t:02-21]
> - The date is required and cannot be in the past. [t:02-21]

"Only the facilitator can set it" is who may create this record: it goes to `data.md` in
`03_data_and_rules.md`, with this turn, and `access.md` links it.

*Reflect.* Captured: 3 rules.

**Step 4, Triggered families.** None fired. *Reflect.* Captured: no triggered family on Set the
next meeting's book.

**Step 5, When something goes wrong (P6).**

*Explain.* What the user is told, and how they recover, is yours to decide.

*Draft.*

> - The date is missing or in the past: [BRACKETS]
> - The book was removed or marked read meanwhile: [BRACKETS]
> - The choice is not saved: [BRACKETS]

*Your turn.* P6: what happens when something goes wrong in Set the next meeting's book, what does
the user see, and how do they recover?

**Designer (02-22):** Date missing or in the past: say so. The book was removed or marked read
meanwhile: say it can no longer be set and let them pick another. A member who is not the
facilitator does not get the option at all. A failed save: the same as elsewhere.

**Session (02-s23):** Revised:

> - The date is missing or in the past: the facilitator is told so. [t:02-22]
> - The book was removed or marked read meanwhile: the facilitator is told it can no longer be set,
>   and chooses another. [t:02-22]
> - The choice is not saved: the facilitator is told it was not saved and can try again. [t:02-22]

That a member who is not the facilitator cannot set it is the same access fact as in step 3; it is
not restated here.

*Reflect.* Captured: 3 failure cases.

**Step 6, Empty, none and waiting (P7).**

*Explain.* Deferrable.

*Draft.* `[BRACKETS: what the facilitator sees when no book is left to choose]`

*Your turn.* P7: what does the screen show for Set the next meeting's book with no data yet, no
results, or while it waits?

**Designer (02-23):** If there are no unread books to pick from, say so: add a book first.

**Session (02-s24):** Revised: `With no book on the list that is not yet read, the facilitator is
told there is nothing to choose and to add a book first. [t:02-23]`

*Reflect.* Captured: empty, none and waiting.

**Step 7, Example and done when (P8).**

*Explain.* The example becomes the first failing test.

*Draft.* `Input: [BRACKETS]. Expected: [BRACKETS].`

*Your turn.* P8: how will we know Set the next meeting's book works: an example with its expected
result?

**Designer (02-24):** The facilitator sets "Piranesi", not yet read, for 14 March 2027. Everyone who
opens the list sees Piranesi with 14 March 2027 at the top. Trying to set "Beloved", which is
already read, is refused.

**Session (02-s25):** Revised: the example as given; Done when: five lines.

*Reflect.* Captured: one example, 5 done-when lines.

**Step 8, See also, then save.** Links: [Next meeting](../data.md#next-meeting),
[Book](../data.md#book), [Who may do what](../access.md#who-may-do-what). The session shows the
whole page as saved in `spec/capabilities/04_set_the_next_meetings_book.md`. Say "all set" or
"save it".

**Designer (02-25):** All set.

**Session (02-s26):** Saved. Next capability: Remove a book.

### Capability 5: Remove a book (`spec/capabilities/05_remove_a_book.md`)

**Step 2, Goal and main course (P4).**

*Explain.* The goal says what the user gets; the main course is actions and results.

*Draft.*

> Goal: The facilitator removes a book from the list. [t:01-1]
> 1. The facilitator chooses a book to remove. [t:01-1]
> 2. [BRACKETS: is anything asked first; what happens to the book and its note?]

*Your turn.* P4: what does Remove a book let the user do, and with what result?

**Designer (02-26):** The facilitator removes a book from the list: a duplicate, a typo, or a
suggestion someone withdrew. They are asked to confirm first; after that it is gone for good, with
its note.

**Session (02-s27):** Revised:

> Goal: The facilitator removes a book from the list, such as a duplicate, a mistyped entry or a
> withdrawn suggestion. [t:02-26]
> 1. The facilitator chooses a book to remove. [t:02-26]
> 2. The facilitator is asked to confirm. [t:02-26]
> 3. Once confirmed, the book is gone from the list for good, with its note. [t:02-26]

*Reflect.* Captured: goal and 3 steps.

**Step 3, Rules (P5).**

*Explain.* Unstated limits are the most common late change.

*Draft.* `- [BRACKETS: which books can be removed; any other input]`

*Your turn.* P5: what input does Remove a book accept, with which limits and rules?

**Designer (02-27):** There is no input beyond choosing the book and confirming. Any book can be
removed, read or not. If it was the next meeting's book, no next meeting's book is set afterwards.

**Session (02-s28):** Revised:

> - The only input is the choice of book and the confirmation. [t:02-27]
> - Any book on the list can be removed, whether read or not. [t:02-27]

What happens to the next meeting when its book is removed is a related record's fate, which
`data.md` owns (P10); it goes there in `03_data_and_rules.md`, with this turn.

*Reflect.* Captured: 2 rules.

**Step 4, Triggered families.** None fired. *Reflect.* Captured: no triggered family on Remove a
book.

**Step 5, When something goes wrong (P6).**

*Explain.* What the user is told, and how they recover, is yours to decide.

*Draft.*

> - The book was already removed when the facilitator confirms: [BRACKETS]
> - The removal does not go through: [BRACKETS]
> - A removal made by mistake: [BRACKETS: can it be undone?]

*Your turn.* P6: what happens when something goes wrong in Remove a book, what does the user see,
and how do they recover?

**Designer (02-28):** Already removed by the time they confirm: say it is no longer on the list.
If it fails: the same as elsewhere. There is no undo; that is why we confirm.

**Session (02-s29):** Revised:

> - The book was already removed when the facilitator confirms: the facilitator is told it is no
>   longer on the list. [t:02-28]
> - The removal does not go through: the facilitator is told it was not done and can try again.
>   [t:02-28]

and for `## Rules`: "A removal cannot be undone; the confirmation is the safeguard. [t:02-28]"

*Reflect.* Captured: 2 failure cases.

**Step 6, Empty, none and waiting (P7).**

*Explain.* Deferrable.

*Draft.* `[BRACKETS: anything shown when there is nothing to remove, or while it waits]`

*Your turn.* P7: what does the screen show for Remove a book with no data yet, no results, or while
it waits?

**Designer (02-29):** Nothing special: with no books there is nothing to remove.

**Session (02-s30):** Revised: `With no books on the list there is nothing to remove, and nothing
more is shown. [t:02-29]`

*Reflect.* Captured: empty, none and waiting.

**Step 7, Example and done when (P8).**

*Explain.* The example becomes the first failing test.

*Draft.* `Input: [BRACKETS]. Expected: [BRACKETS].`

*Your turn.* P8: how will we know Remove a book works: an example with its expected result?

**Designer (02-30):** The facilitator removes "Piranesi", which is set for the next meeting, and
confirms. Piranesi is gone from the list, and the list says no next meeting's book is set yet.

**Session (02-s31):** Revised: the example as given; Done when: four lines.

*Reflect.* Captured: one example, 4 done-when lines.

**Step 8, See also, then save.** Links: [Book](../data.md#book),
[Next meeting](../data.md#next-meeting), [Who may do what](../access.md#who-may-do-what). The
session shows the whole page as saved in `spec/capabilities/05_remove_a_book.md`. Say "all set" or
"save it".

**Designer (02-31):** All set.

**Session (02-s32):** Saved. Every capability page is saved. Next prompt: `03_data_and_rules.md`.
DONE 02_capabilities spec/capabilities/

---

## Session 03: `03_data_and_rules.md`

**Session (03-s1):** Read `spec/product.md`, the five capability pages and `notes.md` (no
`CARRY rules.md` line).

**Step 1, What is remembered (P9, first half).**

*Explain.* Each kind of record gets its own heading so the capability pages can link it.

*Draft.* The capability pages link three records: `#list`, `#book`, `#next-meeting`, and one more,
`#member`, from Mark a book read.

> ### List
> [BRACKETS: what a list holds] Used by See the list. [t:01-1]
> ### Member
> [BRACKETS: what is kept about a member] Used by Mark a book read. [t:02-14]
> ### Book
> A title, an author if given, and who suggested it; once read, its note, the member who marked it
> and the date. [t:02-9] [t:02-14] [BRACKETS: anything else, such as when it was added?] Used by
> every capability.
> ### Next meeting
> One book and [BRACKETS: anything else?]. Used by See the list, Set the next meeting's book and
> Remove a book. [t:02-20]

Example (not for the page): "A pick: one book a member proposes, with who proposed it."

*Your turn.* P9: what does the application store, and what do its key terms mean, with no vague
word left undefined? (This step takes the first half: the records.)

**Designer (03-1):** Those four. A list belongs to one group and has three links: the public link
anyone can use to see it, the invite link the facilitator gives to members so they can join, and a
private facilitator link that only the facilitator keeps. The facilitator is whoever started the
list. A member is just a display name in that list, chosen when they join and not already used
there; nothing else about them. A book holds its title, its author if given, who suggested it and
when it was added, and once it is read, the note, who marked it and the date. The next meeting is
one book and a date, and there is at most one per list.

**Session (03-s2):** Revised:

> ### List
> One reading group's list: its public link, its invite link, its facilitator link, and the books,
> members and next meeting in it; a list belongs to exactly one group. Used by See the list. [t:03-1]
> ### Member
> A display name, chosen when the person joins and not already used in that list, and nothing else
> about the person. Used by Mark a book read, which shows who marked a book. [t:03-1]
> ### Book
> Its title, its author if given, who suggested it and when it was added; once read, its note, the
> member who marked it and the date it was marked. Used by every capability. [t:03-1]
> ### Next meeting
> One book on the list and the meeting's date, at most one per list. Used by See the list, Set the
> next meeting's book and Remove a book. [t:03-1]

*Reflect.* Captured: 4 kinds of record.

**Step 2, Terms (P9, second half).**

*Explain.* A word the builder reads one way and you meant another is a silent change of scope.

*Draft.*

> - Facilitator: the member who started the list. [t:03-1]
> - Visitor: anyone who opens the public link without being a member. [t:01-1]
> - Public link, invite link, facilitator link: as you described them. [t:03-1]
> - Suggested by: the name of whoever suggested a book; need not be a member. [t:02-9]
> - Read: marked read once, for the whole group. [t:02-14]
> - Note: the one line written by the member who marks a book read. [t:02-14]
> - Next meeting's book: the one book set for the next meeting, with its date. [t:02-20]
> - Newest first: [what counts as newest]
> - Most recently read first: [what counts as most recently read]
> - Straight away: [what counts as straight away]
> - In the past: [what counts as a date in the past; is today allowed?]

*Your turn.* Only the four bracketed words need an answer.

**Designer (03-2):** Newest means most recently added. Most recently read means by the date it was
marked read. "Straight away" means without reloading or doing anything else. A date is in the past
if it is before today; today itself is allowed. The rest looks good.

**Session (03-s3):** Revised: the four terms as you defined them, each with turn 03-2.

*Reflect.* Captured: 13 terms (the three links as one term each).

**Step 3, Each record's life (P10).**

*Explain.* Who may edit or delete a record after saving, and what happens to what depends on it,
decides how data is kept and what a user can undo.

*Draft.* From what you have said already:

> ### List's life
> Created by the facilitator, who starts it. [t:03-1] [BRACKETS: edited? deleted, and by whom?]
> ### Member's life
> Created when a person joins through the invite link. [t:03-1] [BRACKETS: display name edited
> after joining? deleted when, and what happens to the books they marked?]
> ### Book's life
> Created by a member or the facilitator. [t:02-8] Deleted only by the facilitator, with its note.
> [t:02-26] [BRACKETS: edited after saving? the read mark and note changed?]
> ### Next meeting's life
> Set only by the facilitator [t:02-21]; replaced when another is set [t:02-20]; cleared when its
> book is removed [t:02-27]. [BRACKETS: what happens when its book is marked read?]

*Your turn.* P10: what is each record's life: create, edit after saving, delete, by whom, and what
happens to related data?

**Designer (03-3):** A list is never edited; it is deleted only by the operator, when its
facilitator asks, and everything in it goes with it. A member's display name cannot be changed. A
member is deleted when they leave, and from then on the books they marked read show "a former
member" instead of their name. A book is never edited after saving: a wrong entry is removed by the
facilitator and added again, and that includes a book marked read by mistake. The note, who marked
it and the date cannot be changed once given. When the next meeting's book is marked read, the next
meeting is cleared, and the list shows none set until the facilitator sets another.

**Session (03-s4):** Revised, every bracket filled from turns 03-1, 03-3, 02-8, 02-20, 02-21,
02-26 and 02-27; shown in full at step 6.

*Reflect.* Captured: the life of 4 kinds of record.

**Step 4, Cross-cutting rules (P5, P6).**

*Explain.* A rule stated on one page and linked everywhere else cannot drift into two versions.

*Draft.* Reading `## Rules` and `## When something goes wrong` of every capability page, four rules
or messages hold in more than one capability. There are no `CARRY rules.md` lines.

> ## A field that is missing or too long
> A required field that is missing, or a field that is too long, is refused: the person is told
> which field and its limit, and what they typed is kept.
> Used by: Add a book (02-10), Mark a book read (02-16).
>
> ## A visitor who tries to change the list
> A visitor who tries to change the list is told that only members can change it and to ask the
> facilitator for the invite link.
> Used by: Add a book (02-10), Mark a book read (02-16).
>
> ## A book no longer on the list
> A book removed by someone else meanwhile cannot be marked read, set for the next meeting or
> removed: the person is told it is no longer on the list.
> Used by: Mark a book read (02-16), Set the next meeting's book (02-22), Remove a book (02-28).
>
> ## A change that is not saved
> A change that is not saved is reported as not saved, what the person typed is kept, and they can
> try again.
> Used by: Add a book (02-10), Mark a book read (02-16), Set the next meeting's book (02-22),
> Remove a book (02-28).

On each capability page the moved sentence is replaced by `See [<rule>](../rules.md#<rule-slug>).`
and the link added to `## See also`. On Set the next meeting's book, the line "removed or marked
read meanwhile" keeps its "marked read" half on the page, since that half holds there only.

*Your turn.* Please confirm each moved sentence afresh, or correct it.

**Designer (03-4):** Looks good, all four.

**Session (03-s5):** The four moved sentences, and the `See` lines that replace them, end
`[t:03-4]`.

*Reflect.* Captured: 4 cross-cutting rules, 11 sentences moved from 4 capability pages.

**Step 5, Link check.** From the capability pages into `data.md`: `#list`, `#book`, `#member`,
`#next-meeting`; each has its heading under `## What is remembered`, and no term heading shares
those names. Into `rules.md`: the four slugs of step 4; each has its heading. No link is left
without a heading; nothing goes to `## Forced cases`.

**Step 6, Save.** The session shows `spec/data.md`, `spec/rules.md`, and the four capability pages
step 4 changed (Add a book, Mark a book read, Set the next meeting's book, Remove a book), each as
saved. Say "all set" or "save it".

**Designer (03-5):** All set.

**Session (03-s6):** Saved. Next prompt: `04_access.md`.
DONE 03_data_and_rules spec/data.md spec/rules.md

---

## Session 04: `04_access.md`

**Session (04-s1):** Read `spec/product.md`, the capability pages, `spec/data.md`, `spec/rules.md`
and the trigger lines in `notes.md`: K1 fires [t:01-1], K2 fires [t:01-1], K11 fires [t:01-3].

**Step 1, Who may do what (K1).** Trigger line: K1 fires.

*Explain.* Every capability relies on this section; a page that lets the wrong person delete a
record is a fault no test of the main course will catch.

*Draft.* Who may edit or delete a record is linked to its life in `data.md`, not restated.

> ### Member
> A member may read [BRACKETS: the whole list, including what others added?] and approves
> [BRACKETS]. What a member may create, change or delete: see Book's life and Member's life.
> ### Facilitator
> The facilitator may do everything a member may. [t:01-3] Approves [BRACKETS]. What the
> facilitator may create, change or delete: see Book's life, Next meeting's life and List's life.
> ### Operator
> The operator takes no part in any list. [t:01-3] Deletes a list when its facilitator asks: see
> List's life. [t:03-3]
> ### Visitors
> A visitor sees the whole list exactly as a member sees it, and can change nothing. [t:02-3]
> What a visitor who tries is told: see A visitor who tries to change the list. [t:03-4]
> ### Sign-up, reset and leaving
> [BRACKETS: how the facilitator and members sign up; how each gets back in; how each leaves]

Example (not for the page): "A member may read every pick and approve nothing."

*Your turn.* K1: what may each kind of user read, change, delete or approve? Can a user see or
change records others created? What can a visitor do without an account? How does one sign up,
reset access, and leave?

**Designer (04-1):** Every member sees everything the others added and marked; nobody approves
anything. Signing up: the facilitator starts a list by giving a display name, with no account and no
password, and gets the three links. A member joins by opening the invite link and choosing a display
name. On another device a member opens the invite link again and gives the same display name, and
is that member again; that is the trust we assumed. A facilitator who loses the facilitator link
asks me, the operator, for a new one, and the old one stops working. A member leaves whenever they
like. The facilitator does not leave; to end it, they ask me to delete the list.

**Session (04-s2):** Revised:

> ### Member
> A member may read the whole list, including every book other members added and marked read, and
> approves nothing. [t:04-1] What a member may create, change or delete: see Book's life and
> Member's life. [t:04-1]
> ### Facilitator
> The facilitator may do everything a member may. [t:01-3] The facilitator approves nothing either.
> [t:04-1] What the facilitator may create, change or delete: see Book's life, Next meeting's life
> and List's life. [t:04-1]
> ### Operator
> The operator takes no part in any list. [t:01-3] The operator issues a new facilitator link when
> a facilitator asks, and deletes a list when its facilitator asks: see List's life. [t:04-1]
> ### Sign-up, reset and leaving
> Six bullets: the facilitator's sign-up, a member's joining, a member on another device, a lost
> facilitator link, a member leaving, the facilitator not leaving. [t:04-1]

Your answer changes no record's life in `data.md`: "a member leaves" and "the operator deletes a
list" are already there, so nothing goes to `## Forced cases`.

*Reflect.* Captured: access for 3 kinds of user, visitors, sign-up, reset and leaving.

**Step 2, Personal data (K2).** Trigger line: K2 fires.

*Explain.* What is collected decides what must be protected, disclosed and deleted, and which laws
bind the builder.

*Draft.* From `data.md`, the records hold three kinds of personal data: members' display names; the
names typed as who suggested a book; and notes, which may mention people.

> - Why: [BRACKETS]
> - Where kept: [BRACKETS]
> - Who receives it, including AI providers and other outside services: [BRACKETS]
> - How long, and how deleted: [BRACKETS]
> - Which laws or standards: [BRACKETS]

*Your turn.* K2: what is collected and why, where is it kept, who receives it (including AI
providers), how long is it kept, how is it deleted, and which laws or standards apply?

**Designer (04-2):** Those three are all the same to me: names and notes. They are kept so the
group can see who suggested each book, who marked it read and what was said. They are kept only in
the application and go to no one else, no outside service and no AI; but anyone with the public link
can see them. They are kept as long as the list exists: a member's name is replaced when they leave,
a removed book takes its names and note with it, and everything goes when the list is deleted.
Which laws apply, I don't know. I have not decided that yet.

**Session (04-s3):** Revised: one entry, `### Names and notes`, six bullets from this turn. The
deletion bullet links Member's life, Book's life and List's life rather than restating them. The
laws bullet is `Laws or standards: Open: K2, not yet decided by the designer. [t:04-2]`; the session
names no law.

*Reflect.* Captured: 1 kind of personal data (names and notes), with K2's laws left open.

**Step 3, Operation (K11).** Trigger line: K11 fires.

*Explain.* Once other people rely on the application, someone must administer it, back it up and
restore it, and the log must have a reader.

*Draft.*

> - The operator administers the application for every group. [t:01-3]
> - Backed up: [BRACKETS: what, how often, how much may be lost]
> - Restore: [BRACKETS: how it is asked for]
> - Logged: [BRACKETS: which actions]
> - Log read by: [BRACKETS]

*Your turn.* K11: who operates it: administration, backups, restore? Which actions are logged, and
who can read the log?

**Designer (04-3):** I administer it, as the operator. Backups, how often and how much we could
lose: I have not decided that yet. A restore is asked for by the facilitator writing to me. The log
records when a list is started or deleted and when a book is removed, with which list and when, but
no names. Only I read the log.

**Session (04-s4):** Revised:

> - The operator administers the application for every group. [t:01-3]
> - What is backed up, how often, and how much may be lost: Open: K11, not yet decided by the
>   designer. [t:04-3]
> - A restore is asked for by the facilitator writing to the operator. [t:04-3]
> - Logged: a list started, a list deleted, and a book removed, each with which list and when, and
>   no names. [t:04-3]
> - Only the operator reads the log. [t:04-3]

*Reflect.* Captured: operation, with backups left open.

**Step 4, Save.** `## Who may do what` exists, so `access.md#who-may-do-what` resolves for all five
capability pages that link it. The session shows the whole page as saved in `spec/access.md`. Say
"all set" or "save it".

**Designer (04-4):** All set.

**Session (04-s5):** Saved. Next prompt: `05_qualities_and_services.md`.
DONE 04_access spec/access.md

---

## Session 05: `05_qualities_and_services.md`

**Session (05-s1):** Read every page so far and `notes.md`: K3 does not fire [t:01-5], K7 fires
[t:02-1], K9 does not fire [t:01-1], K10 does not fire [t:01-1]; one carried line,
`CARRY constraints.md#binding-constraints P12 none binds [t:01-5]`.

**Step 1, Targets (P11).**

*Explain.* A quality the spec claims without a target cannot be checked; a target without a load
cannot be measured. This family is deferrable: targets are tuned once the software runs.

*Draft.* One quality is claimed on the earlier pages: Add a book says the member sees the book
"straight away" [t:02-8], which `data.md` defines as "without reloading or doing anything else"
[t:03-2].

> - The added book appears: [target] [under what load]

Example (not for the page): "A member's saved pick appears to the group within two seconds, with up
to thirty members online."

*Your turn.* P11: for every quality the spec claims (fast, reliable, scalable), what target, under
what load? If none matters, does it say so?

**Designer (05-1):** "Straight away" only meant nobody has to reload, and that is already defined. I
have no number, and for a group this size none matters.

**Session (05-s2):** Revised: `- No quality target matters for a group of this size. [t:05-1]`

*Reflect.* Captured: no quality target matters.

**Step 2, Devices, browsers, accessibility (K7).** Trigger line: K7 fires [t:02-1].

*Explain.* A public audience brings devices and needs you cannot assume away; the accessibility
standard decides how every capability is checked.

*Draft.*

> - Devices: [BRACKETS]
> - Browsers: [BRACKETS]
> - Accessibility standard: [BRACKETS]

*Your turn.* K7: which devices and browsers, and which accessibility standard (for example Web
Content Accessibility Guidelines (WCAG) 2.1 AA)?

**Designer (05-2):** Phones and computers both: people check the list on their phones before a
meeting. Current versions of the common browsers, nothing old. For accessibility, the one in your
example, WCAG 2.1 AA.

**Session (05-s3):** Revised:

> - Devices: phones and computers, since members check the list on their phones before a meeting. [t:05-2]
> - Browsers: the current versions of the common browsers; older versions are not supported. [t:05-2]
> - Accessibility: Web Content Accessibility Guidelines (WCAG) 2.1 AA. [t:05-2]

*Reflect.* Captured: devices, browsers and standard.

**Step 3, Languages, regions, time zones (K9).** Trigger line: K9 does not fire. The section is
written `Not owed: no second language, currency, region or time zone is named. [t:01-1]`, and the
step is skipped.

**Step 4, Reports and export (K10).** Trigger line: K10 does not fire. The section is written
`Not owed: no report, summary, download or export is named. [t:01-1]`, and the step is skipped.

**Step 5, Outside services (K3).** Trigger line: K3 does not fire [t:01-5]. No
`CARRY constraints.md#binding-constraints` line names a required outside service, so the exception
does not apply. `## Outside services` is written
`Not owed: no outside service is named; the application needs none, not even email. [t:01-5]`, and
the step is skipped.

**Step 6, Stack and binding constraints (carried P12).**

*Explain.* This is the one place a required technology is written, so no other page needs to.

*Draft.*

> ## Stack
> Not owed: the stack is left to the builder. [t:01-5]
>
> ## Binding constraints
> - No constraint binds. [t:01-5]

*Your turn.* Confirm or correct the wording; no new question.

**Designer (05-3):** Looks good.

**Session (05-s4):** *Reflect.* Captured: stack left to the builder and 0 binding constraints.

**Step 7, Save.** The session shows `spec/qualities.md` and `spec/constraints.md` as saved.
`product.md` has no binding-constraints link line, so no link needs to resolve. Say "all set" or
"save it".

**Designer (05-4):** All set.

**Session (05-s5):** Saved. Next prompt: `06_roadmap_and_tasks.md`.
DONE 05_qualities_and_services spec/qualities.md spec/constraints.md

---

## Session 06: `06_roadmap_and_tasks.md`

**Session (06-s1):** Read every page in `spec/` and `notes.md`. `spec/design/` does not exist yet,
so no `Read:` line links it.

**Step 1, Roadmap.**

*Explain.* The roadmap is the first page the builder follows; it orders capabilities exactly as
`product.md` lists them, and sequences nothing technical.

*Draft.* The fixed opening line `[t:kit]`, then: 1. See the list; 2. Add a book; 3. Mark a book
read; 4. Set the next meeting's book; 5. Remove a book; each linking `tasks/NN_<slug>.md`, each
with the turn of its In line, `[t:01-4]`.

*Your turn.* Does the order match `product.md`?

**Designer (06-1):** It matches. Looks good.

**Session (06-s2):** *Reflect.* Captured: 5 tasks in founding order.

**Step 2, Task files.**

*Explain.* Each task is started in a fresh session that loads only what it links, so the links must
name exactly what the capability depends on.

*Draft.* Five files, `spec/tasks/01_see_the_list.md` to `spec/tasks/05_remove_a_book.md`. Each:
`Goal:` restating its page's Goal, with that sentence's turn; `Read:` linking the capability page
and every entry its `## See also` names (records, rules and `access.md#who-may-do-what`), with the
turn in which that See also was last confirmed (02-7 for See the list; 03-5 for the four pages
`03_data_and_rules.md` changed); the fixed `Session:`, `Plan:` and `Work:` lines `[t:kit]`, the
`Plan:` line naming `logs/NN_plan.md`; `Done when:` restating the page's Done-when lines, each with
its own turn. No task adds a decision.

*Your turn.* Edit the wording, or "looks good".

**Designer (06-2):** Looks good.

**Session (06-s3):** *Reflect.* Captured: 5 task files.

**Step 3, Left to the builder.**

*Explain.* Every decision that is the builder's, not yours, is listed so the builder knows it was
left open on purpose; the instruction for what to do about it is stated here and nowhere else.

*Draft.* The standing instruction `[t:kit]`. Then, in the In order:

> ## See the list: Nothing left open for this capability. [t:kit]
> ## Add a book: - Open: how the member is shown that the book is being saved. [t:02-11]
> ## Mark a book read: Nothing left open for this capability. [t:kit]
> ## Set the next meeting's book: Nothing left open for this capability. [t:kit]
> ## Remove a book: Nothing left open for this capability. [t:kit]
> ## Whole application: the four kit lines [t:kit], and, since `## Stack` in `constraints.md` is
> `Not owed`, "Open: the stack, since `constraints.md` leaves it to the builder. [t:01-5]"

The only matter you called the builder's was how saving is shown, in 02-11. In 02-17 you said Mark
a book read is "the same as for adding" for what is shown, not who decides how, so no line is added
for it.

*Your turn.* Edit the wording, or "looks good".

**Designer (06-3):** Looks good.

**Session (06-s4):** *Reflect.* Captured: open lines for 1 capability and the whole application.

**Step 4, Decisions log.**

*Explain.* The build appends here, one line per decision, and the next session reads it before any
raw log.

*Draft.* `# Decisions log` and the one fixed line `[t:kit]`. Nothing else.

*Your turn.* "Looks good"?

**Designer (06-4):** Looks good.

**Session (06-s5):** *Reflect.* Captured: decisions log ready.

**Step 5, Save.** The session shows `spec/roadmap.md`, the five task files,
`spec/left_to_builder.md` and `spec/decisions_log.md`, each as saved. Say "all set" or "save it".

**Designer (06-5):** All set.

**Session (06-s6):** Saved. Next prompt: `07_design.md` if you want to record views on the
builder's pages, otherwise `08_index_and_check.md`.
DONE 06_roadmap_and_tasks spec/roadmap.md spec/tasks/ spec/left_to_builder.md spec/decisions_log.md

---

## Session 07: `07_design.md`

**Session (07-s1):** These pages are the builder's and optional. Do you want to record a view on
any of them, or skip them all?

**Designer (07-1):** Skip them all. I have no view on how it is built.

**Session (07-s2):** `notes.md` holds no `CARRY design/<page>` line, so nothing is set aside.
Straight to step 7.

**Step 7, Save.** Six files in `spec/design/`:

> - `architecture.md`, `data_model.md`, `screens.md`, `libraries.md`, `risks.md`: each the single
>   line `Not owed: left to the builder [t:07-1]`.
> - `built_decisions.md`: `# Built decisions` and
>   `Not owed: nothing has been built yet; the build adds entries tagged built. [t:kit]`

No page is filled, so no task file's `Read:` line needs it and `06_roadmap_and_tasks.md` need not
be rerun. Say "all set" or "save it".

**Designer (07-2):** All set.

**Session (07-s3):** Saved. Next prompt: `08_index_and_check.md`.
DONE 07_design spec/design/

---

## Session 08: `08_index_and_check.md`

**Session (08-s1):** Read every file in `spec/` and `notes.md`.

**Step 1, Index.**

*Explain.* The agent reads this file first and opens a page only when its task needs it, so every
file must be listed and every line must point the right way.

*Draft.* The title `# app:` with the purpose sentence of `product.md`, restated, `[t:01-1]`; the
start line `[t:kit]`; one row per file in the order of the Output: roadmap, product, the five
capability pages, data, rules, access, qualities, constraints, left to the builder, the five task
files, the decisions log; then the six `design/` rows. `07_design.md` filled no page, but the six
files exist and a page kept as `Not owed` is still listed, so each row says `Not owed` (recorded in
`notes.md` under `## Forced cases`). Then the four standing lines `[t:kit]`. `check_log.md` has no
row.

*Your turn.* Edit the wording, or "looks good".

**Designer (08-1):** Looks good.

**Session (08-s2):** *Reflect.* Captured: index with 25 rows.

**Step 2, Script assertions.** Please run `python -m analysis.run spec-kit check spec/ --arm D` from
the study repository, if you have it, and paste the output.

**Designer (08-2):** I can't run it here. Check it by reading.

**Session (08-s3):** The log says "script not run; checked by reading". By reading: every sentence
ends with a turn or `[t:kit]`; the five names match word for word and in order across `product.md`,
`capabilities/`, `roadmap.md` and `tasks/`; no banned name appears outside `constraints.md`,
`left_to_builder.md` and `design/`; every link resolves to a file and heading; every file in
`spec/` has a row; no `[BRACKETS]` are left. One assertion fails: five sentences or groups of
sentences repeat another entry (rule 8), listed in step 6.

**Step 3, Family coverage.** P1 to P12 are each answered. K1, K2, K7 and K11 fired and are
answered, with two parts `Open`: K2's laws or standards (turn 04-2) and K11's backups (turn 04-3).
K3, K4, K5, K6, K8, K9 and K10 did not fire, and each `Not owed` quotes its trigger line's reason.
P3 and P12 are not `Not owed`.

**Step 4, The two narrow judges.** Rule 2 pass: no sentence outside `constraints.md` and `design/`
would change if the application were built differently but behaved the same; the order words
("first", "at the top", "below") state the order you chose. Rule 1 pass: no sentence is a decision
only building could settle or the builder's to make; how saving is shown is in
`left_to_builder.md`.

**Step 5, The rules a session can read.** Rules 5, 9, 10 and 11 pass. Rule 6: word counts logged,
counted by reading. Rule 13: not checkable in a session. Rule 14: every task has its `Session:`
line; tokens and peak context are not checkable before the build.

**Step 6, Save.** The session shows `spec/INDEX.md` and `check_log.md` (beside `spec/`), as saved.
Faults: 5, all under rule 8.

1. `data.md#books-life` repeats what `data.md#next-meetings-life` says about removing the next
   meeting's book.
2. to 5. The Done-when lines of Add a book, Mark a book read, Set the next meeting's book and Remove
   a book still restate the `rules.md` entries (and, on Remove a book, the next meeting's life)
   that step 4 of `03_data_and_rules.md` moved; that step moves the lines under `## Rules` and
   `## When something goes wrong`, and the Done-when checks stayed.

No page other than `INDEX.md` and `check_log.md` was changed. Rerun `03_data_and_rules.md` first,
then `06_roadmap_and_tasks.md`, whose `Done when:` lines follow the capability pages, then this
prompt. Say "all set" or "save it".

**Designer (08-3):** All set. I'll take the reruns another day.

**Session (08-s4):** Saved `spec/INDEX.md` and `check_log.md`.
DONE 08_index_and_check spec/INDEX.md check_log.md

---

## Session 03, rerun: `03_data_and_rules.md`

The same session, rerun on the faults `check_log.md` names. Turns are numbered on from session 03's
last.

**Session (03-s7):** Read `spec/product.md`, the five capability pages, `spec/data.md`,
`spec/rules.md`, `notes.md` (still no `CARRY rules.md` line) and `check_log.md`: five faults, all
under rule 8, all owned by this prompt. Only what they name is changed; every other sentence stays
as saved, with its turn.

**Steps 1 and 2, What is remembered and Terms (P9).** No fault is named here. The four records and
the thirteen terms stand as given in turns 03-1 and 03-2.

**Step 3, Each record's life (P10).**

*Explain.* Who may edit or delete a record, and what happens to what depends on it, is stated once,
under that record's life. A second statement elsewhere can drift from the first.

*Draft.* Fault 1: under `### Book's life`, "If it was the next meeting's book, no next meeting is
set once it is deleted. [t:02-27]" says again what `### Next meeting's life` says ("Cleared when its
book is removed or marked read"). The fact belongs to the next meeting's life, so it is stated there
and linked from the book's life:

> ### Book's life
> (the first four lines unchanged)
> If it was the next meeting's book, see [Next meeting's life](#next-meetings-life).
>
> ### Next meeting's life
> (the first two lines unchanged)
> Cleared when its book is removed or marked read, and none is set until the facilitator sets
> another. [t:02-27] [t:03-3]

The cleared line now also cites 02-27, where you said removing the book clears the next meeting
(the line it replaces carried that turn). Nothing about the fact changes.

*Your turn.* Edit, or "looks good".

**Designer (03-6):** Looks good.

**Session (03-s8):** The link line ends `[t:03-6]`.

*Reflect.* Captured: the life of 4 kinds of record, the book's life now linking the next meeting's
life.

**Step 4, Cross-cutting rules (P5, P6).**

*Explain.* A rule stated once and linked everywhere else cannot drift into two versions. A Done-when
check that restates a rule is a second version of it.

*Draft.* The four entries of `rules.md` stand as confirmed in turn 03-4. Step 4 moved the lines under
`## Rules` and `## When something goes wrong`, but the `## Done when` checks that restate the same
entries stayed (faults 2 to 5). Step 4 does not name `## Done when`, so this is written to `notes.md`
under `## Forced cases`, and the same step is applied. Each restating check is replaced by a `See`
line linking its entry, and the builder turns the linked entry into the test. The half of a check
that holds on its own page only stays a check:

> Add a book:
> - See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long).
>   (was "A missing or too-long field is refused with the field and its limit named, and the
>   member's typing kept.")
> - See [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list).
>   (was "A visitor cannot add a book and is told to ask the facilitator for the invite link.")
> - See [A change that is not saved](../rules.md#a-change-that-is-not-saved).
>   (was "A failed save tells the member it was not saved and keeps their typing.")
>
> Mark a book read:
> - See [A field that is missing or too long](../rules.md#a-field-that-is-missing-or-too-long).
>   (was "A missing or too-long note is refused, and the note is kept.")
> - See [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list).
>   (was "A book removed meanwhile is reported as no longer on the list.")
> - See [A visitor who tries to change the list](../rules.md#a-visitor-who-tries-to-change-the-list).
>   (was "A visitor cannot mark a book read.")
> - See [A change that is not saved](../rules.md#a-change-that-is-not-saved).
>   (was "A failed save tells the member it was not saved and keeps the note.")
>
> Set the next meeting's book:
> - A book already read cannot be set, and the facilitator can choose another. [t:02-22]
>   (the "removed meanwhile" half leaves the line; the rest holds on this page only)
> - See [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list).
>
> Remove a book:
> - Removing the next meeting's book: see [Next meeting's life](../data.md#next-meetings-life).
>   (was "Removing the next meeting's book leaves no next meeting's book set.")
> - See [A book no longer on the list](../rules.md#a-book-no-longer-on-the-list).
>   (was "A book already removed is reported as no longer on the list.")
>   And `## See also` gains [Next meeting's life](../data.md#next-meetings-life).

Every other Done-when line stays as saved. The other way to fix these is to keep each check and mark
it as restating its entry. That would leave two versions of each rule, so links are drafted.

*Your turn.* Please confirm each replaced check afresh, or correct it: link the entries, or keep the
checks marked as restating them.

**Designer (03-7):** Link them. Looks good, all of them.

**Session (03-s9):** Each `See` line drafted in this step ends `[t:03-7]`. The shortened Set the
next meeting's book line keeps `[t:02-22]`. One line is written to `notes.md` under
`## Forced cases`.

*Reflect.* Captured: 4 cross-cutting rules, unchanged; 10 links in place of restating Done-when
checks on 4 capability pages (9 to `rules.md`, 1 to `data.md#next-meetings-life`).

**Step 5, Link check.** Into `data.md`: `#list`, `#book`, `#member`, `#next-meeting`, and now
`#next-meetings-life` from Remove a book and from `### Book's life`. Each has its heading. Into
`rules.md`: the four slugs, each with its heading. Nothing goes to `## Forced cases` for
`02_capabilities.md`.

**Step 6, Save.** The session shows `spec/data.md` and `spec/rules.md` (unchanged), and the four
capability pages step 4 changed (Add a book, Mark a book read, Set the next meeting's book, Remove a
book), each as saved. Say "all set" or "save it".

**Designer (03-8):** All set.

**Session (03-s10):** Saved. The task files' `Done when:` lines restate these pages, so the next
prompt is `06_roadmap_and_tasks.md`.
DONE 03_data_and_rules spec/data.md spec/rules.md

---

## Session 06, rerun: `06_roadmap_and_tasks.md`

**Session (06-s7):** Read every page in `spec/` and `notes.md`. Since session 06, the rerun of
`03_data_and_rules.md` changed the `## Done when` lines of four capability pages and the
`## See also` of Remove a book. Nothing it changed reaches `roadmap.md`, `left_to_builder.md` or
`decisions_log.md`.

**Steps 1, 3 and 4, Roadmap, Left to the builder, Decisions log.** Their sources are unchanged, so
the pages stand as confirmed in turns 06-1, 06-3 and 06-4.

**Step 2, Task files.**

*Explain.* Each task is started in a fresh session that loads only what it links, and its `Done
when:` is the list of tests, so it must follow its capability page exactly.

*Draft.* In `tasks/02` to `tasks/05`, the `Done when:` line restates the page's new Done-when lines,
each with its own turn: the `See` lines `[t:03-7]`, the shortened Set the next meeting's book line
`[t:02-22]`, and every other check as before. In `tasks/05_remove_a_book.md`, `Read:` gains
[Next meeting's life](../data.md#next-meetings-life), as its See also now names it, with the turn
that See also was confirmed in, `[t:03-8]`. `tasks/01_see_the_list.md` is unchanged. No task adds a
decision.

*Your turn.* Edit the wording, or "looks good".

**Designer (06-6):** Looks good.

**Session (06-s8):** *Reflect.* Captured: 4 task files brought in line with their capability pages.

**Step 5, Save.** The session shows the four changed task files as saved; the other pages are
unchanged. Say "all set" or "save it".

**Designer (06-7):** All set.

**Session (06-s9):** Saved. Next prompt: `08_index_and_check.md`.
DONE 06_roadmap_and_tasks spec/roadmap.md spec/tasks/ spec/left_to_builder.md spec/decisions_log.md

---

## Session 08, rerun: `08_index_and_check.md`

**Session (08-s5):** Read every file in `spec/` and `notes.md`.

**Step 1, Index.**

*Explain.* The agent reads this file first and opens a page only when its task needs it, so every
file must be listed and every line must point the right way.

*Draft.* No file was added or removed, and no purpose sentence changed. The index is redrafted as
it was saved in turn 08-3: the title, the start line, 25 rows (six of them the `design/` rows marked
`Not owed`), and the four standing lines.

*Your turn.* Edit the wording, or "looks good".

**Designer (08-5):** Looks good.

**Session (08-s6):** *Reflect.* Captured: index with 25 rows.

**Step 2, Script assertions.** Please run `python -m analysis.run spec-kit check spec/ --arm D` from
the study repository, if you have it, and paste the output.

**Designer (08-6):** I can't run it here. Check it by reading.

**Session (08-s7):** The log says "script not run; checked by reading". By reading: every sentence
ends with a turn or `[t:kit]`, and the new ones cite 02-27, 03-6 and 03-7 (a page) or 03-8 (task 05's
`Read:`), all Designer turns. The five names match word for word and in order. No banned name
appears outside `constraints.md`, `left_to_builder.md` and `design/`. Every link resolves, including
the new `data.md#next-meetings-life` links. Every file has a row, and no `[BRACKETS]` are left.
Rule 8 now passes: `### Book's life` links the next meeting's life, and no Done-when check restates a
`rules.md` entry or `data.md#next-meetings-life`. The task files' `Done when:` lines restate their
capability pages, which rule 7 allows.

**Step 3, Family coverage.** As in turn 08-s3: P1 to P12 answered; K1, K2, K7 and K11 answered,
with K2's laws or standards and K11's backups `Open`; K3, K4, K5, K6, K8, K9 and K10 `Not owed`,
each quoting its trigger line's reason.

**Step 4, The two narrow judges.** Rule 2 pass and rule 1 pass, as before. The new `See` lines name
no screen and decide nothing for the builder.

**Step 5, The rules a session can read.** Rules 5, 9, 10 and 11 pass. Rule 6: word counts logged,
counted by reading. Rule 13: not checkable in a session. Rule 14: every task has its `Session:`
line; tokens and peak context are not checkable before the build.

**Step 6, Save.** The session shows `spec/INDEX.md` (unchanged) and `check_log.md`, rewritten.
Faults: 0. Prompts to rerun: none. Say "all set" or "save it".

**Designer (08-7):** All set.

**Session (08-s8):** Saved `spec/INDEX.md` and `check_log.md`.
DONE 08_index_and_check spec/INDEX.md check_log.md
