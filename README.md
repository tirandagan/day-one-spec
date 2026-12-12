# Day-one spec

A Claude Code skill that writes the specification for a new web application **before any code
exists**, as a small linked wiki of Markdown pages that a coding agent reads on demand.

Run it in an empty project and it talks you through eight prompts, one question family at a time,
and writes `spec/` from your answers only:

```text
spec/
  INDEX.md              start with the roadmap; every file in one line
  product.md            purpose, users, assumptions; what is in, out and later
  capabilities/NN.md    one page per thing a user can do: goal, main course, rules,
                        what goes wrong, empty states, an example, done when
  data.md               what is remembered, the terms, each record's life
  rules.md              rules more than one capability relies on
  access.md             who may do what; personal data; operation
  qualities.md          targets, devices, languages, reports
  constraints.md        the stack, outside services, binding constraints
  left_to_builder.md    the decisions that are the builder's, as open lines
  roadmap.md            the order of work
  tasks/NN.md           one task per capability: goal, what to read, plan, done when
  decisions_log.md      what the build decided, appended as it goes
  design/               the builder's pages, optional
```

Every question the prompts ask carries its number from a fixed list (P1 to P12 are always asked,
K1 to K11 only when the idea calls for them). The prompts never guess: a question you have not
answered is written as an open point, and every sentence carries the turn of the conversation it
came from. A script checks the result (every file indexed, every link resolves, every sentence
traced, nothing restated, no implementation names) and writes the copy the coding agent gets, with
the traces removed.

## Install

Copy or link this folder into your Claude Code skills folder:

```bash
git clone https://github.com/tirandagan/day-one-spec.git ~/.claude/skills/day-one-spec
```

Or, for one project, into `<project>/.claude/skills/day-one-spec`.

## Use

In Claude Code, inside the project folder:

```text
/day-one-spec
```

Answer the questions; say "looks good" to accept a draft, "all set" to save a page. The skill
keeps its place in `notes.md`, so a later session continues where you stopped. When the eight
prompts are done it runs the check and makes `spec_for_agent/`, the folder to hand to your coding
agent.

To check a spec by hand:

```bash
python3 -I scripts/check_spec.py check spec --arm D
python3 -I scripts/check_spec.py strip spec spec_for_agent
```

## What is in here

- `SKILL.md`: how Claude Code runs the prompts.
- `kit/instruments/spec_kit_v1/prompts/interactive/`: the eight prompts.
- `kit/instruments/spec_kit_v1/layout.md`: the pages and the rules that bind every sentence.
- `kit/instruments/`: the question list, the day-one test (who decides a thing, and when it is
  knowable) and the level-of-detail rule the prompts cite.
- `scripts/check_spec.py`: the check and the strip, standard library only.
- `examples/shelf/`: a complete spec the prompts produced for a small reading-group app, with the
  transcript that produced it and the check log.

## Where it comes from

The kit was designed for a research study of specification-driven development, where the same
layout is also written in reverse from a finished application's records to rebuild it. The rules
draw on Cockburn's *Writing Effective Use Cases*, the requirements standard ISO/IEC/IEEE 29148,
Wiegers and Beatty's *Software Requirements*, and the practice of keeping an agent's knowledge as a
linked wiki of small pages read on demand.

## Licence

MIT. See `LICENSE`.
