# Reference: commands, files, troubleshooting

The front page says what the skill does and how to start. This page has the rest.

## The command line

The checker is one file, standard library only (Python 3.11 or later):

```bash
# from your project folder, with the skill installed for every project:
# the script assertions on a written spec/ folder (exit 1 if anything is found)
python3 -I ~/.claude/skills/day-one-spec/scripts/check_spec.py check spec

# the agent's copy: every [t:…] trace removed, nothing else changed
python3 -I ~/.claude/skills/day-one-spec/scripts/check_spec.py strip spec spec_for_agent

# --arm D (the default) checks the whole tree, design pages included; --arm C refuses a design/
# folder (the study's day-one view). The other options serve the study's reverse-written specs:
python3 -I ~/.claude/skills/day-one-spec/scripts/check_spec.py check spec --arm C \
    --scope founding_scope.csv --banned names.txt --decisions decisions.csv
```

`--arm D` checks the whole tree, `design/` included; `--arm C` refuses a `design/` folder. The
check prints one line per finding, `file:line: what`, and `0 finding(s)` when clean.

What the check asserts:

| Assertion | What it means |
|---|---|
| every file indexed | every Markdown file under `spec/` has a row in `INDEX.md` |
| every link resolves | every relative link points at a file that exists |
| every sentence traced | in the capability, data, rules, access, qualities and constraints pages, every sentence ends with `[t:<turn>]` (or `[kit]` for a fixed line the prompts wrote) |
| no placeholder left | no `[BRACKET]` the session forgot to fill |
| nothing restated | a sentence of a traced page does not appear word for word on another page: state once, link elsewhere |
| no banned name | with `--banned`, none of the listed names appears |
| the right files per arm | `design/` absent in arm C, its six pages present in arm D |

## The pages

| Page | What it holds | Written by |
|---|---|---|
| `INDEX.md` | start with the roadmap; every file in one line; which page wins when two seem to collide | prompt 08 |
| `product.md` | purpose, users, assumptions; In, Out, Later | prompt 01 |
| `capabilities/NN_<slug>.md` | one per thing a user can do: goal, main course (the normal sequence of steps, in use-case terms), rules, what goes wrong, empty and waiting states, an example, done when, see also | prompt 02 |
| `data.md` | the terms; what is remembered; each record's life | prompt 03 |
| `rules.md` | rules more than one capability relies on, each under its own heading | prompt 03 |
| `access.md` | who may do what; personal data; operation | prompt 04 |
| `qualities.md` | targets; devices, browsers, accessibility; languages; reports and export | prompt 05 |
| `constraints.md` | the stack; outside services and what happens when they fail; binding constraints | prompt 05 |
| `left_to_builder.md` | the one standing instruction (decide, log, continue) and every decision that is the builder's, as an open line | prompt 06 |
| `roadmap.md`, `tasks/NN_<slug>.md` | the order of work; one task per capability with what to read, the plan step, the work rule, done when | prompt 06 |
| `decisions_log.md` | empty at the start; the build appends one line per decision | prompt 06 |
| `design/*.md` | the builder's pages (architecture, data model, screens, libraries, risks, built decisions); optional | prompt 07 |

The full contract, with the rules that bind every sentence, is
[`kit/instruments/spec_kit_v1/layout.md`](../kit/instruments/spec_kit_v1/layout.md).

## The questions

Every question a prompt asks is one of 23 families from
[the question list](../kit/instruments/prospective_question_list.md): P1 to P12 are asked of every
application (the problem and outcome, the kinds of user, what is out of scope, what each
capability lets the user do, its inputs and limits, what goes wrong, empty screens, an example,
what is stored, each record's life, quality targets, assumptions); K1 to K11 only when the idea
calls for them (access and sign-in, personal data, outside services, notifications, payments, an
AI feature, devices and accessibility, seed content, languages, reports, operation).

## Troubleshooting

**The skill does not appear in Claude Code.** It must sit at `~/.claude/skills/day-one-spec/`
(or `<project>/.claude/skills/day-one-spec/`) with `SKILL.md` directly inside. Start a new Claude
Code session after installing; skills are read at start.

**It starts over instead of continuing.** The place is kept in `notes.md` beside `spec/`, as lines
`done: NN` under `## Progress`. If `notes.md` was deleted or moved, add the lines for the prompts
already finished, or let it start over (pages already saved are kept and re-read).

**A page was saved without my word.** The prompts save only on "all set" or "save it". If a
session saved early, say so; it will reopen the page and continue from the last confirmed step.

**The check reports "sentence has no trace".** A line on a traced page lacks `[t:<turn>]`. Rerun
the prompt that owns the page (the table above); do not edit the page by hand, or the transcript
no longer explains it.

**The check reports "restates …; link instead".** The same sentence is on two pages. Keep it on
the page that owns it (a cross-cutting rule in `rules.md`, a term in `data.md`) and link it from
the other, which prompt 03 does when rerun.

**`python3` is not found.** The check and the strip are optional: the skill still writes `spec/`.
Install Python 3.11 or later, or run the check later from another machine.

**I want to change a question.** The questions are quoted from the list, not invented by the
prompts, so a changed question means a changed list: edit
`kit/instruments/prospective_question_list.md` and the prompt that asks it, and say so in your
spec's `notes.md`.

## What is in the repository

- [`SKILL.md`](../SKILL.md): how Claude Code runs the stages.
- [the eight prompts](../kit/instruments/spec_kit_v1/prompts/interactive/): one per stage.
- [`layout.md`](../kit/instruments/spec_kit_v1/layout.md): the pages and the rules that bind
  every sentence; [`prompt_structure.md`](../kit/instruments/spec_kit_v1/prompt_structure.md): how
  every prompt is built.
- [the question list](../kit/instruments/prospective_question_list.md),
  [the day-one test](../kit/instruments/day_one_test_v2.md) (who decides a thing, and when it is
  knowable) and [the level-of-detail rule](../kit/instruments/level_of_detail_rule_v2.md).
- [`scripts/check_spec.py`](../scripts/check_spec.py): the check and the strip.
- [`examples/shelf/`](../examples/shelf/): a complete spec the prompts produced, with the
  transcript and the check log.

## Install, update and remove

The one-line installer clones the repository into `~/.claude/skills/day-one-spec`, or pulls the
latest version if it is already there. Set `DAY_ONE_SPEC_HOME` to install somewhere else.

```bash
sh -c "$(curl -fsSL https://raw.githubusercontent.com/tirandagan/day-one-spec/main/scripts/install.sh)"
```

### Install for one project only

```bash
# from your project's root folder
git clone https://github.com/tirandagan/day-one-spec.git .claude/skills/day-one-spec
```

Then use `.claude/skills/day-one-spec/scripts/check_spec.py` in the commands above.

### Remove

Delete `~/.claude/skills/day-one-spec` (or the project's `.claude/skills/day-one-spec`). In a
project, `notes.md` beside `spec/` only tracks progress: delete it to start over from stage 1;
pages already saved are kept and re-read.

## What the check prints

A clean run ends with `0 finding(s)`. The example's own log says: "Sentences checked: 260. Faults:
0." A finding looks like `capabilities/03_mark_a_book_read.md:18: restates
capabilities/02_add_a_book.md:19; link instead`: the file and line, then what to do.
