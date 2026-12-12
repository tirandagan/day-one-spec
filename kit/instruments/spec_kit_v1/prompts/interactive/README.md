# The interactive prompts: how to run them

These eight prompts talk you through a specification for a web application, written as a small
linked set of Markdown pages in `spec/`, before any code exists. Run them in order, one session each:

1. `01_product.md`: purpose, users, scope, assumptions (P1, P2, P3, P12).
2. `02_capabilities.md`: a page per capability (P4 to P8, and K4, K5, K6, K8); decides K triggers.
3. `03_data_and_rules.md`: what is remembered and each record's life (P9, P10); the shared rules,
   moved from the capability pages when they hold in more than one.
4. `04_access.md`: who may do what, personal data, operation (K1, K2, K11).
5. `05_qualities_and_services.md`: targets, devices, languages, reports, outside services
   (P11, K7, K9, K10, K3); writes the binding constraints carried from step 1.
6. `06_roadmap_and_tasks.md`: roadmap, task files, what is left to the builder, the decisions log.
7. `07_design.md`, optional: your view on the builder's pages, or skip (`Not owed: left to the builder`).
8. `08_index_and_check.md`: writes `INDEX.md` and checks every page into `check_log.md`, beside
   `spec/`, never inside it.

Each step drafts only from what you said, leaves `[BRACKETS]` where a fact is missing, and takes
"looks good" or your edit; nothing is saved until you say "all set" or "save it". An unanswered
question stays `Open: <identifier>`; every sentence ends with its turn (`[t:<turn>]`), and a fixed
line of the kit ends `[t:kit]`. `notes.md` and `check_log.md`, beside `spec/`, hold trigger
decisions, carried lines, forced cases and the check. Names, brands, colours,
logos, prices and business models are never asked.
