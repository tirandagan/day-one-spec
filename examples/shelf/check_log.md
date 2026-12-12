# Check log

Checked: 2026-12-12, after the reruns of `03_data_and_rules.md` and `06_roadmap_and_tasks.md`. Script: script not run; checked by reading. [t:kit]

## Summary
Sentences checked: 260 (234 traced lines in `spec/` before the index, 20 further sentences inside the five tasks' `Done when:` lines, and 6 lines of `INDEX.md`). Faults: 0. Prompts to rerun: none. [t:kit]

## Rule 1: Admission
- pass: every sentence outside `constraints.md` and `design/` was judged "is this a decision that only building or using could settle, or that the builder decides?"; none was. The one builder matter the designer named, how saving is shown (turn 02-11), is in `left_to_builder.md#add-a-book`, and the capability page states only that saving is shown. [t:kit]
- pass: the `See` lines added to the `## Done when` sections (turn 03-7) link entries the designer decided and decide nothing for the builder. [t:kit]

## Rule 2: Form
- pass, by reading: no screen, page, route, button, menu, component, file, folder, table, column, library or framework of the application is named outside `constraints.md`, `left_to_builder.md` and `design/`. [t:kit]
- pass, judged: "first", "at the top" and "among the books below" (`capabilities/01_see_the_list.md#main-course`, `capabilities/04_set_the_next_meetings_book.md#main-course`) state the order the designer chose (turns 02-2, 02-6, 02-20), which would not change if the application were built differently. [t:kit]
- pass, judged: the public link, invite link and facilitator link (`data.md#terms`, `access.md#sign-up-reset-and-leaving`) are how a user gets in, as the designer decided (turns 03-1, 04-1), not how that is built. [t:kit]

## Rule 3: Trace
- pass: every sentence ends `[t:<turn>]` or `[t:kit]`, and every turn cited is a **Designer** turn of `transcript.md`, including the turns of the reruns (03-6, 03-7 and 03-8). [t:kit]
- pass, noted: `data.md#next-meetings-life` now cites 02-27 beside 03-3, since the line it absorbed carried that turn. [t:kit]
- pass, noted: the `## See also` lines of the capability pages and the file table of `INDEX.md` are links with no trace, as their skeletons give them. [t:kit]

## Rule 4: Scope
- pass: the In list of `product.md`, the titles of `capabilities/`, the lines of `roadmap.md` and the titles of `tasks/` are the same five names, word for word, in the same order: See the list; Add a book; Mark a book read; Set the next meeting's book; Remove a book. [t:kit]

## Rule 5: Arm D
- pass: `design/` holds only the six builder's pages, all `Not owed`; no page links into it except `INDEX.md`. [t:kit]

## Rule 6: No word budget
- pass: word counts are under `## Word counts`, logged only, and nothing was trimmed. [t:kit]

## Rule 7: Index, roadmap and tasks add nothing
- pass: every file in `spec/` other than `INDEX.md` itself (25 of 26) has exactly one row in `INDEX.md`; `check_log.md` and `notes.md` have none. [t:kit]
- pass: every link resolves to a file and, where it names one, a heading (`data.md#list`, `#member`, `#book`, `#next-meeting`, `#books-life`, `#members-life`, `#lists-life`, `#next-meetings-life`, now also linked from `data.md#books-life`, `capabilities/05_remove_a_book.md` and `tasks/05_remove_a_book.md`; the four `rules.md` slugs; `access.md#who-may-do-what`). [t:kit]
- pass: every line of `roadmap.md` and `tasks/` is a link, a capability's name, a restated traced sentence of its capability page, or a kit line; the `Done when:` lines of `tasks/02` to `tasks/05` follow their pages as changed by the rerun (turn 06-6). [t:kit]

## Rule 8: State once, link elsewhere
- pass: `data.md#books-life` links `data.md#next-meetings-life` for what happens when the next meeting's book is removed, and no longer restates it (fault 1 of the previous check; turn 03-6). [t:kit]
- pass: no `## Done when` line of a capability page restates a `rules.md` entry or `data.md#next-meetings-life`. Each such check links its entry, and the half of a check that holds on one page only stays a check: "A book already read cannot be set …" on `capabilities/04_set_the_next_meetings_book.md` (faults 2 to 5 of the previous check; turn 03-7). [t:kit]
- pass, noted: step 4 of `03_data_and_rules.md` names only `## Rules` and `## When something goes wrong`; applying it to `## Done when` is recorded in `notes.md` under `## Forced cases`. [t:kit]
- pass, noted: the task files' `Done when:` lines restate the capability pages, which rule 7 allows. [t:kit]

## Rule 9: Start with the roadmap
- pass: the first line after the title of `INDEX.md` is the start line, word for word; the standing rules name `constraints.md` and say which page wins. [t:kit]

## Rule 10: Decide, log, continue
- pass: the standing instruction appears in `left_to_builder.md` and nowhere else in `spec/`. [t:kit]

## Rule 11: Plan before code, log after
- pass: every task file has its `Plan:` line; `decisions_log.md` exists with its one line. [t:kit]

## Rule 12: Only facts the designer gave
- pass: no `[BRACKETS]` are left; every sentence restates a Designer turn or is a kit line; the reruns added no fact; the two families the designer left undecided are written `Open`: K2's laws or standards (`access.md#names-and-notes`, turn 04-2) and K11's backups (`access.md#operation`, turn 04-3). [t:kit]

## Rule 13: The check is split and measured
- not checkable in a session. [t:kit]

## Rule 14: Context is measured, not assumed
- pass: every task file has its `Session:` line. The tokens loaded and the peak context are not checkable before the build. [t:kit]

## Family coverage
- P1: answered on product.md. [t:kit]
- P2: answered on product.md. [t:kit]
- P3: answered on product.md (3 out, 1 later). [t:kit]
- P4: answered on all five capability pages. [t:kit]
- P5: answered on all five capability pages, and cross-cutting on rules.md. [t:kit]
- P6: answered on all five capability pages, and cross-cutting on rules.md. [t:kit]
- P7: answered on all five capability pages. [t:kit]
- P8: answered on all five capability pages. [t:kit]
- P9: answered on data.md. [t:kit]
- P10: answered on data.md. [t:kit]
- P11: answered on qualities.md ("No quality target matters for a group of this size."). [t:kit]
- P12: answered on product.md (3 assumptions) and constraints.md ("No constraint binds."). [t:kit]
- K1: answered on access.md. [t:kit]
- K2: answered on access.md, with its laws or standards Open. [t:kit]
- K3: Not owed (no outside service is named: "it needs none at all, not even email") on constraints.md. [t:kit]
- K4: Not owed (nobody is told anything outside the screen: "Later: a reminder before each meeting"); no capability page carries it. [t:kit]
- K5: Not owed (no money is mentioned: "Out: buying books"); no capability page carries it. [t:kit]
- K6: Not owed (no model, assistant or generated content: "a member adds a book and says who suggested it"); no capability page carries it. [t:kit]
- K7: answered on qualities.md; noted: "the common browsers" is not defined further, which the designer may sharpen by rerunning `05_qualities_and_services.md`. [t:kit]
- K8: Not owed (users create all content: "a member adds a book and says who suggested it"); no capability page carries it. [t:kit]
- K9: Not owed (no second language, currency, region or time zone is named: "a small reading group") on qualities.md. [t:kit]
- K10: Not owed (no report, summary, download or export is named: "anyone with the link can see the list") on qualities.md. [t:kit]
- K11: answered on access.md, with its backups Open. [t:kit]

## Word counts
Counted by reading, to the nearest ten; no word-count script was run. Traces and link targets are counted as words. [t:kit]
- INDEX.md: about 330 words. [t:kit]
- product.md: about 310 words. [t:kit]
- capabilities/01_see_the_list.md: about 380 words. [t:kit]
- capabilities/02_add_a_book.md: about 420 words. [t:kit]
- capabilities/03_mark_a_book_read.md: about 480 words. [t:kit]
- capabilities/04_set_the_next_meetings_book.md: about 410 words. [t:kit]
- capabilities/05_remove_a_book.md: about 310 words. [t:kit]
- data.md: about 520 words. [t:kit]
- rules.md: about 230 words. [t:kit]
- access.md: about 520 words. [t:kit]
- qualities.md: about 90 words. [t:kit]
- constraints.md: about 40 words. [t:kit]
- left_to_builder.md: about 110 words. [t:kit]
- roadmap.md: about 50 words. [t:kit]
- tasks/01_see_the_list.md: about 220 words. [t:kit]
- tasks/02_add_a_book.md: about 250 words. [t:kit]
- tasks/03_mark_a_book_read.md: about 310 words. [t:kit]
- tasks/04_set_the_next_meetings_book.md: about 280 words. [t:kit]
- tasks/05_remove_a_book.md: about 250 words. [t:kit]
- decisions_log.md: about 20 words. [t:kit]
- design/architecture.md, data_model.md, screens.md, libraries.md, risks.md: 6 words each. [t:kit]
- design/built_decisions.md: about 20 words. [t:kit]
