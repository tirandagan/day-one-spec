---
name: day-one-spec
description: Write the specification for a new web application before any code exists, as a small linked wiki of Markdown pages a coding agent reads on demand. Runs eight interactive prompts in order in the current project (product, capabilities, data and rules, access, qualities and services, roadmap and tasks, design, index and check), asking the user the questions a founding spec owes and writing spec/ from their answers only. Use when the user says /day-one-spec, "write a spec", "start a spec", "spec this idea", or describes a new app they want to build.
---

# Day-one spec

Write a specification for a coding agent **before any code exists**, as a small linked wiki under
`spec/`: an index, one page per capability, pages for data, rules, access, qualities and
constraints, the decisions left to the builder, a roadmap with one task per capability, and a
decisions log the build appends to. The agent reads the index and opens a page when the task in
hand needs it.

Everything the pages say comes from the user's answers. The prompts never guess: a question the
user has not answered is written as an open point, and every sentence carries the turn it came
from, so the user can see where each line came from.

## How to run it

Work in the user's project folder. Keep the user's words; use plain words yourself; expand every
acronym at first use; never praise.

1. **Start.** If `spec/` does not exist, this is a first run: before saying anything else, print
   `assets/banner.txt` from this skill's folder exactly as it is, in one fenced code block. Then
   create `spec/`, and create `notes.md` beside it with the line `## Progress` and nothing else.
   If `notes.md` already has a `## Progress` section with a line `done: NN`, continue from the
   next prompt instead of starting over, and do not print the banner.
2. **Run the prompts in order**, one per step, from this skill's folder:
   `kit/instruments/spec_kit_v1/prompts/interactive/01_product.md` to `08_index_and_check.md`.
   For each prompt:
   - read the prompt file in full, then follow it **exactly as written**: it tells you what to
     read, the questions to ask (each with its identifier from the question list), the rhythm of
     every step (explain, draft, the user's turn, reflect), the page to write and its headings, the
     self-check, and the one line to reply with when the page is saved;
   - the rule files the prompts cite by relative path sit in this skill's folder under
     `kit/instruments/` (the question list, the day-one test, the level-of-detail rule,
     `spec_kit_v1/layout.md`); read them from there;
   - never save a page until the user has said "all set" or "save it";
   - when the prompt's done line is reached, append `done: NN` under `## Progress` in `notes.md`
     and go to the next prompt. Prompt 07 (the builder's design pages) is optional: offer it in one
     sentence and skip it if the user has no view.
3. **Check.** After prompt 08, if `python3` is available, run
   `python3 -I <this skill's folder>/scripts/check_spec.py check spec` and give the user
   its findings; fix a finding by re-running the prompt that owns the page, never by hand-editing
   a page. Then make the agent's copy:
   `python3 -I <this skill's folder>/scripts/check_spec.py strip spec spec_for_agent`.
4. **Hand over.** Tell the user: the spec is in `spec/`, the copy for the coding agent (every
   trace removed) in `spec_for_agent/`; give the agent that folder and the one standing
   instruction in its `left_to_builder.md`.

## What to read first

- `kit/instruments/spec_kit_v1/layout.md`: the tree of pages, what each holds, and the rules that
  bind every sentence. Read it once before prompt 01.
- `examples/shelf/`: a complete spec these prompts produced for a small reading-group app, with
  the transcript that produced it. Show the user a page from it if they ask what the result looks like.

## What never happens here

No code is written. No name, brand, colour, logo, price or business model is asked. No
implementation name (a screen, route, component, library or framework) enters a page except
`constraints.md` and the optional `design/` pages. Nothing is written that the user did not say.
