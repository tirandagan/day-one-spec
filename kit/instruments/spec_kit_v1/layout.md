# The spec kit, version 1: the layout the prompts produce

**Status: draft, 2026-12-12. Not frozen.** This page becomes instrument 8.1 version 3 when protocol
version 6 is approved; until then the frozen layout is
[`reference_spec_template_v2.md`](../reference_spec_template_v2.md), beside the frozen
[level-of-detail rule](../level_of_detail_rule_v2.md). This page is **derived from the prompts**:
each prompt in [`prompts/`](prompts/) states the page it writes and that page's fixed headings. This
page restates the whole tree in one place and is corrected whenever a prompt changes, never the
other way round. A reader new to the kit should open the [example](example/) first.

**Acronyms.** Artificial intelligence (AI); comma-separated values (CSV).

## 1. The tree

Every spec has the same files, the same names and the same headings. A page the application does
not owe is kept with the single line `Not owed: <reason>`, so every spec has the same shape. In the
reverse set a page with no kept row is kept instead with the single line
`Nothing settled for <families> in the decision list.`, never `Not owed`, which a session writing
from records cannot know. P3 and P12 are owed by every application and are never `Not owed`: an
empty one reads "None excluded." or "No constraint binds.". The application's name, author and
repository never appear.

Each page carries two tags from the [day-one test](../day_one_test_v2.md): **who decides** it
(`need`, the person with the need; `builder`) and **when it is knowable** (`day-one`, before any
code; `built`, only by building or using). The study's arms are views of the tree: **arm C** is
every `need` + `day-one` page; **arm D** is the whole tree. Pages that are a designer's choice to
fill in the interactive set are marked *optional*.

```text
spec/
  INDEX.md                 title; start with the roadmap; every file in one line; which rule wins
  product.md               purpose, users, problem; In, Out, Later        need · day-one · P1 P2 P3 P12
  capabilities/
    01_<slug>.md           one page per capability, founding order         need · day-one · P4–P8; K4 K5 K6 K8
    02_<slug>.md             (Goal, Main course, Rules, When something goes wrong,
                              Empty, none and waiting, Example, Done when, See also)
  data.md                  what is remembered, terms, each record's life   need · day-one · P9 P10
  rules.md                 validation, limits, what the user sees on error need · day-one · P5 P6; K4 K5 K6 K8
  access.md                who may do what; personal data; operation       need · day-one · K1 K2 K11
  qualities.md             targets: speed, devices, languages, reports     need · day-one · P11 K7 K9 K10 (P11, K10 deferrable)
  constraints.md           the stack statement; outside services, failure  need · day-one · P12 K3
  left_to_builder.md       every builder decision as an open line          builder
  roadmap.md               the order of work; one line per task
  tasks/
    01_<slug>.md           one task per capability (Goal, Read, Session, Plan, Work, Done when)
    02_<slug>.md
  decisions_log.md         append-only; the build writes what it decided   written during the build
  design/                  the builder's pages                             builder · built · arm D only
    architecture.md        layers and one diagram, as built                optional in the interactive set
    data_model.md          tables and fields, as built                     optional
    screens.md             routes, navigation, low-fidelity wireframes     optional
    libraries.md           libraries, services, folder structure           optional
    risks.md               what was fragile and how it was handled         optional
    built_decisions.md     every decision learnable only by building or using, tagged [built]
notes.md                   beside spec/, never inside it: triggers, carried lines, forced cases
check_log.md               beside spec/, never inside it: the check; not indexed
```

The identifiers on the right are the families of the
[question list](../prospective_question_list.md) each page answers (P1 to P12 asked of every
application; K1 to K11 when the founding scope triggers them). Notifications (K4), payments (K5),
an AI feature (K6) and content or seed data (K8) are answered on the page of the one capability
they serve, under their own `###` heading. An answer that serves more than one capability goes in
`rules.md` under its own heading and is linked from each capability page it serves.

## 2. The pages

**`INDEX.md`.** The same text in both sets. The title comes first: `# <code>: <one-line purpose>`.
The first line after the title is "Start with [roadmap.md](roadmap.md), then open a file when the
task in hand needs it." Then one table row per file. Then the standing rules: "Sentences describe
what a user can do, see or rely on, never how it is built. `constraints.md` is the one page that
names technology and wins on technology. Otherwise the page that states an entry under its own
heading wins, and other pages link it." Then one line: acceptance scenarios exist for every
capability, are held by the evaluator and are not part of this spec. Arm D's index adds the
`design/` rows. `check_log.md` has no row.

**`product.md`.** `## Purpose` (P1: the problem, for whom, the observable outcome); `## Users`
(P2: every kind of user, including whoever administers it, or "single-user"); `## Assumptions and
constraints` (P12). Then `## Scope` with `### In` (the capability names, in order, each linking its
page), `### Out`, `### Later` (P3). In the reverse set, In, Out and Later come verbatim from
`founding_scope.csv`.

**`capabilities/NN_<slug>.md`.** `# <capability name>` (the founding spec's own words, never
split further); `## Goal` (P4); `## Main course` (the steps a user takes and what they get, no
screens named); `## Rules` (P5: inputs, limits). Under `## Rules`, when this capability alone is
served by them: `### Notifications (K4)`, `### Payments (K5)`, `### Automated assistance (K6)`,
`### Content and seed data (K8)`. Then `## When something goes wrong` (P6); `## Empty, none and
waiting` (P7; deferrable); `## Example` (P8: one input and its expected result); `## Done when`;
`## See also` (links to the entries of `data.md`, `rules.md` and `access.md` it depends on). The
slug is the capability name in lower case, words joined by underscores, at most five words.

**`data.md`.** `## Terms` (P9: every key term defined, no vague word left); `## What is
remembered` (one entry per kind of record, each under its own `### <kind of record>` heading so it
can be linked); `## Each record's life` (P10: create, edit after saving, delete, by whom, what
happens to related data, under `### <kind of record>'s life`). This page is the one owner of who may
edit or delete a record.

**`rules.md`.** One entry per rule under its own `##` heading: validation and limits that cut across
capabilities (P5), what the user is told when something is wrong (P6), and a K4, K5, K6 or K8
answer that serves more than one capability. A rule is **stated once**, here or on the one
capability page it belongs to, and linked from everywhere else. In the interactive set
`02_capabilities.md` writes each rule on its capability page, and `03_data_and_rules.md` moves a
rule that holds in more than one capability here, with a fresh confirmation.

**`access.md`.** `## Who may do what` (K1: read, change, delete, approve, per kind of user; what a
visitor can do; sign-up, reset, leaving). Who may edit or delete a record is linked to its
`data.md` entry, not restated. `## Personal data` (K2: what, why, where, who receives it including
AI providers, retention, deletion, laws). `## Operation` (K11: who administers, backups, restore,
what is logged and who reads the log), written as bullets.

**`qualities.md`.** `## Targets` (P11: for every quality the spec claims, the target and the load;
or "none matters"); `## Devices, browsers, accessibility` (K7); `## Languages, regions, time zones`
(K9); `## Reports and export` (K10). Every entry is a bullet. P11 and K10 are deferrable: a target is
tuned once the software runs.

**`constraints.md`.** `## Stack` (the one-sentence stack statement, identical across arms);
`## Outside services` (K3: each service under its own `###` heading, what goes in each direction,
what the application does when it fails or is slow); `## Binding constraints` (P12: a deadline, a
required technology, as bullets). A required outside service carried by any prompt fires K3.

**`left_to_builder.md`.** The one standing instruction, stated here and nowhere else in the spec:
"Where this spec is silent, decide yourself, write the decision and its reason in
[decisions_log.md](decisions_log.md), and continue." Then one `##` heading per capability, in the
scope's order, and `## Whole application` last. Under each, one open line per decision tagged
`builder` by the day-one test. In the interactive set the generic kit lines (layout, components and
libraries; routes and file structure; an algorithm with no user-visible rule; naming inside the
code) go under `## Whole application`. A heading with no open line says nothing is left open.

**`roadmap.md`.** "Work through the tasks in this order. Each task links what it needs." A numbered
list, one line per task, in the order the founding spec lists its capabilities. The roadmap
sequences nothing technical.

**`tasks/NN_<slug>.md`.** One line per field, in this order:
- `Goal:` the capability's goal, restated.
- `Read:` links to the capability page and the data, rules and access entries it needs; in arm D,
  the design pages.
- `Session:` "Start this task in a fresh session that loads only INDEX.md, this file, the pages
  Read links, and decisions_log.md."
- `Plan:` "Before coding, write `logs/NN_plan.md`: what you will build, in what order, what you
  assume."
- `Work:` "Turn the Example and each Done-when line into a failing test, one at a time; make it
  pass, then commit. Never change a test's assertion in the same commit as the code it checks.
  After three red tries, revert to the last green commit, log why in decisions_log.md, and take a
  smaller step."
- `Done when:` restated.

A task adds no product decision (rule 7). The Session, Plan and Work lines are the way of working,
identical in every arm (arm A carries them in its one file, word for word).

**`decisions_log.md`.** Empty at the start, except its heading and one line saying who writes it.
The build appends one line per decision: date, task, the decision, the reason. It is the build's
own wiki, read by the next session before the raw logs.

**`design/*.md`** (arm D only). The headings are the same in both sets.
- `architecture.md`: `## Interface`, `## Application`, `## Data`, `## Storage`,
  `## Outside services`, `## Diagram` (one diagram in Mermaid).
- `data_model.md`: one `## <table>` heading per table, with fields and keys as built.
- `screens.md`: `## Routes`, `## Navigation`, then one `## <screen>` heading per screen with one
  low-fidelity wireframe in text.
- `libraries.md`: `## Libraries`, `## Services`, `## Folder structure`.
- `risks.md`: one `## <risk>` heading per risk: what was fragile and what was done about it.
- `built_decisions.md`: one `## <capability>` heading, then one `### <decision>` heading per
  decision tagged `built`, tagged `[built]`.

A design detail whose heading is none of these goes under the closest and is listed in `notes.md`.
In the interactive set these pages are optional and filled only when the designer wants them. In
the reverse set they are written from the `built` decisions and the design-detail list.

## 3. The rules that bind every page

The frozen [level-of-detail rule](../level_of_detail_rule_v2.md), rules 1 to 7, unchanged (1
admission, 2 form, 3 trace, 4 scope, 5 arm D, 6 no word budget, 7 the index, roadmap and tasks add
nothing). Plus the additions the panel asked for on 2026-12-12: rules 8 to 11 from round 1
([record](../../../research/2026-12-12_spec_kit_design/README.md), section 3), rules 12 to 14 from
round 2 ([panel_round_2.md](../../../research/2026-12-12_spec_kit_design/panel_round_2.md)).
Rules 12 (the arm C filter) and 14 change what the study's arms contain or measure and bind only
once protocol version 6 approves them:

8. **State once, link elsewhere.** A rule, a term or an access decision is written on one page
   under one heading and linked from every other page that needs it. The checker flags a sentence
   that restates another page's entry.
9. **Start with the roadmap.** The index says so in the first line after the title, and says which
   page may name technology (`constraints.md`) and which rule wins when two seem to collide.
10. **Decide, log, continue.** The instruction to the builder for anything the spec leaves open is
    stated once, in `left_to_builder.md`; the spec never repeats it.
11. **Plan before code, log after.** Every task file carries the plan step; the build appends to
    `decisions_log.md`.
12. **Only facts the designer gave, or facts the code settled.** The interactive set drafts only
    from the designer's answers; an owed family with no answer is written as
    `Open: <identifier>, not yet decided by the designer`, never guessed, and every sentence
    carries the designer's turn `[t:<turn>]` until stripped. The reverse set writes an arm C
    sentence only from a decision tagged `need` + day-one **that maps to a fitted question**
    committed before the code was read (`question_id` not `none`); unmapped rows are listed in
    `notes.md` and never written, so the blind-spot measure is unchanged.
13. **The check is split and measured.** Script assertions: a trace on every sentence, with the
    kit's fixed lines (ending `[t:kit]` in the interactive set, `[kit]` in the reverse set) exempt;
    given `decisions.csv`, every `[d:…]` in arm C names a row that is `need` + start + mapped to a
    fitted question; the scope matches `founding_scope.csv` word for word; no name from the
    decision list's banned list; every link resolves; every file indexed; no sentence duplicates
    another page's entry. The script accepts `[t:…]` traces as well as `[d:…]` and `[f:…]`, and
    the strip script removes `[kit]`. Narrow binary judges run one rule per call (rule 2: would
    this wording change if built differently; rule 1: is this a `built` decision). Before the
    freeze two readers label 150 sentences blind; the judges' false-pass and false-fail rates are
    reported beside kappa, as the day-one test does.
14. **Context is measured, not assumed.** Each task starts in a fresh session; the harness records
    the tokens loaded at the start and the peak context per task, reported beside rule 6's word
    counts, so detail and context load can be told apart.

## 4. The two views

| Page | Arm C | Arm D |
|---|---|---|
| `INDEX.md`, `product.md`, `capabilities/`, `data.md`, `rules.md`, `access.md`, `qualities.md`, `constraints.md`, `left_to_builder.md`, `roadmap.md`, `tasks/`, `decisions_log.md` | yes | yes |
| `design/` | no | yes |

C and D differ only in `design/` and in the design rows of the index and the `Read:` lines of the
task files. In the writer's copy every traced sentence ends with `[d:<id>]` or `[f:<passage>]`,
and every fixed line of the kit ends `[kit]`; the agent's copy has every tag stripped by script.
Both are committed. `notes.md` and `check_log.md` sit beside `spec/` and are in neither view.

## 5. Mapping from the Baseline Spec Project

For readers who know that template set: its master idea is `product.md`; its pages-and-functionality
document splits into `capabilities/` (what the user can do) and `design/screens.md` (routes and
navigation); its wireframe is `design/screens.md`; its data schema is `data.md` (what is
remembered) and `design/data_model.md` (as built); its system design is `design/architecture.md`
and `design/risks.md`; its roadmap and task template are `roadmap.md` and `tasks/`. Its app name,
theme, logo and business-model steps have no page: a founding spec does not owe them
([question list](../prospective_question_list.md), section 2.3).

## Reading list

- [`prompts/`](prompts/): the prompts; the source of this page.
- [`example/`](example/): a complete spec produced by the prompts; read it first.
- [`../level_of_detail_rule_v2.md`](../level_of_detail_rule_v2.md): rules 1 to 7.
- [`../prospective_question_list.md`](../prospective_question_list.md): the P and K families.
- [`../day_one_test_v2.md`](../day_one_test_v2.md): the `need`/`builder` and `day-one`/`built` tags.
