# Notes

Beside `spec/`, never inside it. Trigger decisions, carried lines and forced cases, written by the
prompts as they ran. Turns point at `transcript.md`.

## Triggers

Written by `02_capabilities.md`, step 1; confirmed in turn 02-1.

- K1 fires: sharing between people and roles: "only members and the facilitator can change it" [t:01-1]
- K2 fires: names of people are kept: "says who suggested it" [t:01-1]
- K3 does not fire: no outside service is named: "it needs none at all, not even email" [t:01-5]
- K4 does not fire: nobody is told anything outside the screen; reminders are deferred: "Later: a reminder before each meeting" [t:01-4]
- K5 does not fire: no money is mentioned: "Out: buying books" [t:01-4]
- K6 does not fire: no model, assistant or generated content; users create everything: "a member adds a book and says who suggested it" [t:01-1]
- K7 fires: the link can be passed on to anyone, so the visitors are the public: "the link can be passed on to anyone, so treat the visitors as the public" [t:02-1]
- K8 does not fire: the list ships empty and users create all content: "a member adds a book and says who suggested it" [t:01-1]
- K9 does not fire: no second language, currency, region or time zone is named: "a small reading group" [t:01-1]
- K10 does not fire: no report, summary, download or export is named: "anyone with the link can see the list" [t:01-1]
- K11 fires: others use it as a hosted service: "run by me as the operator: I host it" [t:01-3]

`05_qualities_and_services.md`, step 5: no carried line names a required outside service, so the K3
line stands.

## Carried lines

- CARRY constraints.md#binding-constraints P12 none binds [t:01-5]

No `CARRY rules.md#...` line (no K4, K5, K6 or K8 fired). No `CARRY design/<page>` line (the
designer named no screen, table, library or framework).

## Forced cases

- `spec/INDEX.md`, the file table (`08_index_and_check.md`, step 1): the `design/` rows are listed
  "only if written", and `07_design.md` filled no page; but all six files exist as `Not owed` pages,
  and step 1 says a page kept as `Not owed` is still listed and rule 7 says every file is listed.
  Rule applied: rule 7; the six `design/` rows are listed, each marked `Not owed`.
- `check_log.md` (`08_index_and_check.md`, Output): the worker brief names `spec/check_log.md`, but
  the prompt and `layout.md` section 1 put it beside `spec/`, never inside it. Rule applied: the
  prompt, which the brief says to run exactly as written; the log is at `check_log.md` beside
  `spec/`, and is not counted among the pages of `spec/`.
- `spec/access.md#personal-data` (`04_access.md`, step 2): the designer named three kinds of personal
  data (members' display names, the names typed as who suggested a book, notes) and said they are
  "all the same to me". Rule applied: one entry per kind of personal data; written as one entry,
  `Names and notes`, since every answer is shared by the three, and its `What:` bullet names all
  three.
- `spec/data.md#members-life` (`03_data_and_rules.md`, step 3): the facilitator is a member who
  becomes one by starting the list, not through the invite link; the entry says only "created when a
  person joins through the invite link". Rule applied: state once; the facilitator's start is stated
  under `List's life` and `access.md#sign-up-reset-and-leaving`, and not repeated here.
- `spec/capabilities/02` to `05`, `## Done when` (`03_data_and_rules.md`, step 4, rerun): step 4
  names only `## Rules` and `## When something goes wrong`, but the Done-when checks restated the
  `rules.md` entries it moved, and on Remove a book `data.md#next-meetings-life`. Rule applied:
  step 4 and rule 8; each restating check is replaced by a `See` link to its entry, confirmed afresh
  (turn 03-7), and the half that holds on one page only stays a check.
