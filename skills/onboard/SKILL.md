---
name: "onboard"
description: "Sets up a fresh vault through an owner interview that fills template placeholders and writes the owner's Me note (name, online links, reuse axes) plus the wiki index and log, or gives an existing vault a read-only diagnosis and proposal. Creates Me.md from its template when a vault has none, and revisits it when the owner's name, links, role or reuse axes change. Also records, after asking once, which folders play the wiki, source and work roles when the vault guideline is silent. Use for first-time setup, resuming an interrupted setup, a zero-diff rerun, setting up or updating Me.md, or when another skill finds the vault roles missing. Not for moving notes or Sync pairing."
---

# Onboard

Turn a starting vault into the owner's vault in about ten minutes by interviewing them and filling everything in, without requiring or creating a counterpart vault.

## Philosophy

1. **Context-first** — fill *who you are* ([Me](#me)) before ingesting; without it every `ingest` purpose question and every `query` answer is generic.
2. **Answer-1-of-many** — ask a handful per turn; the owner answers only what is relevant. Context accumulates across turns.
3. **Agent-does-the-typing** — the owner speaks in plain words; you write frontmatter, placeholders and Me.
4. **Resume-safe** — rerunning detects what is done and continues from the first unfinished step; a finished vault changes nothing.

## Pre-flight

```bash
pwd
rg -l '\{(your-name|Your Name|PATH_TO_YOUR_LLM_WIKI|YYYY-MM-DD)\}' -g '*.{md,json,yml,yaml,sh}' . | wc -l
rg -n '\{[^}]+\}' Me.md   # template placeholders left in Me
```

Completion means none of the mandatory tokens is left (`{your-name}`, `{Your Name}`, `{PATH_TO_YOUR_LLM_WIKI}`, `{YYYY-MM-DD}`) and [Me](#me) is complete.

- 0 files with mandatory tokens and Me complete, but a vault-role or record-path mapping is missing → [Vault roles](#vault-roles) only.
- 0 files with mandatory tokens, Me complete and all role and record-path mappings valid → already onboarded. Say so and ask whether to revisit any Me section ([Revisit](#revisit-me)).
- Target missing or empty → scaffold only with the owner's explicit authorization: ask the role (`personal` or `knowledge`) and the template folder and confirm the owner may use its files and plugins. Create the root and copy the template's policy files first without overwriting existing files. Run [Vault roles](#vault-roles) before copying or bootstrapping either record. Copy the remaining non-record scaffold files only where absent; do not bulk-copy template record files. Then bootstrap the records below and continue to Interview.
- Interrupted authorized scaffold with no owner notes → finish the same scaffold from its first incomplete step. Do not assume an unfamiliar nonempty folder is a scaffold.
- Freshly laid-down or cloned starting vault (placeholders present, no owner notes) → [Vault roles](#vault-roles), then bootstrap the records below and continue to Interview.
- Existing vault with owner notes → read-only diagnosis and proposal, apart from the one guideline entry [Vault roles](#vault-roles) records: report placeholders left, whether Me exists and which required sections it lacks, whether the resolved wiki index and wiki log exist, whether the vault guideline names the vault roles, and the settings changes you would suggest. A root `index.md` is a legacy file in that report, not the wiki index. When Me is missing or incomplete, offer the [Interview](#interview) and, after the owner approves the draft, write only Me (created from the template, or the missing sections added). Otherwise write nothing: no other note, JSON, config or settings change, and no placeholder replacement in existing files. A missing wiki index or wiki log is proposed, not created; `ingest` creates the wiki index on its first run, only at the resolved path.

## Vault roles

Skills never hard-code a vault path; they read from the vault guideline (its AGENTS file or the policy note it names, the live policy) which folders play each role:

- **wiki**: compiled pages (Terms, Concepts, Entities, Guides, Maps, Queries), freely written by skills;
- **source**: Raw captures, written only when the owner hands material over to ingest or save;
- **work**: the owner's own notes, including the permanent-notes folder where a person's impressions are kept.

Inside the wiki the guideline also names a folder per page kind: Terms, Concepts, Guides, Queries and each Entity type in use.

Read the live guideline for the role mappings and the vault-root `AGENTS.md` for `wiki-index` and `wiki-log`. Ask the owner once, in one batch, for missing or invalid mappings needed by onboarding or the calling skill, naming the folders that exist. Ask for record paths relative to the vault root and strictly beneath the declared wiki role. Keep valid mappings and never choose a default. Validate proposed record paths with the resolver, passing the proposed wiki folder for `--wiki` and the owner-supplied paths as `--index` and/or `--log`; do not persist invalid paths. Open [principle-editing](../principle-editing/SKILL.md). Write approved role answers into the guideline's one `Vault roles` section (append it the first time, extend it later; never a second copy) and approved record paths into the `wiki-index` and `wiki-log` lines in vault-root `AGENTS.md`. Change nothing else and read the mappings back. These configuration entries and an approved Me are the only writes onboard makes in an existing vault with owner notes.

**Bootstrap records (fresh targets only).** With the live vault-relative wiki folder, run `python3 "<ingest-scripts>/records.py" --vault "<vault>" --wiki "<wiki-folder>"` as described in [records](../ingest/references/records.md). For each `path` row, keep an existing destination untouched; otherwise create its parent and move the corresponding legacy root record already in this fresh scaffold, copy the corresponding template record directly to the resolved destination, or create the missing record there. If both a legacy root file and its resolved destination exist, leave the root file and report it. Report and skip each `unavailable` row; without a valid wiki role bootstrap neither record. Never create a new root `index.md` or `log.md`.

## Me

`Me.md` at the vault root is the owner's own note about themselves and the one place every skill learns who the owner is: their name, where they are online, and the reuse axes a source can serve. The vault's AGENTS file may name a different path; use that one. There is no separate Core Context or snapshot; never create one. Me is complete when its required sections, `## Name`, `## Links` and `## Reuse Axes`, hold real entries and no template placeholder.

Me is written in the first person, in the owner's language, from [the template](assets/me.md). Other skills read it once per session and pick reuse axes only from its `## Reuse Axes` list.

## Interview — 3 required + optional (answer-1-of-many)

In voice mode one question at a time, in text a batch. After each answer, confirm it back in one or two sentences.

**Q1 — Name.** The vault's absolute path comes from `pwd`. Ask the name to use inside the vault (real name, handle, any script — it goes into wikilinks) → `## Name`, `{your-name}` / `{Your Name}`.

**Q2 — Online presence.** Where the owner can be found online: website, blog, GitHub, LinkedIn, X, YouTube and the like, one URL each → `## Links`. Their public work is the fastest honest picture of who they are.

**Q3 — Reuse axes, 5–9.** Where a source might end up, in the owner's own words; offer examples only as prompts, never a fixed list. Too few and everything piles on one, too many and they stop discriminating. These are what the owner answers, or `ingest` infers from, when a source's purpose is asked → `## Reuse Axes`.

**Optional — who I am.** What they do and care about, which earlier question today's work grew out of, how they think, how they want agents to work with them → `## Summary`, `## How I Think`, `## Working Preferences`. Fill when given; otherwise delete the section.

**When stuck (failure mode): passive mode.** If answers do not come, read the pages behind the Q2 links and any writing the owner points to, and propose the sections for the owner to correct. Nothing in Me is invented.

## Fill

**F1 — Placeholder replacement.** Fresh targets only; the wiki index and wiki log carry `{your-name}` and `{YYYY-MM-DD}` too. Show the values (name, vault path, today's date in the owner's timezone). After OK, in the freshly scaffolded or starting-vault files only, replace only the literal tokens across `.md`, `.json`, `.yml`/`.yaml` and `.sh` files, `.git` excluded (`sed -i ''` on macOS): `{your-name}`, `{Your Name}`, `{PATH_TO_YOUR_LLM_WIKI}`, `{YYYY-MM-DD}`.

**F2 — Write Me.md.** Draft Me from [the template](assets/me.md) and the interview, in the first person and the owner's language, and delete the template's comments and empty optional sections. Show the draft and confirm. Write it only after OK; an existing Me keeps every section the owner wrote and gains only the approved ones.

**F3 — Verify replacement.** No replaced token is left in the approved files and nothing else in them changed; the pre-flight `rg -l` without `| wc -l` lists any file still holding one, and `rg -n '\{[^}]+\}' Me.md` finds no placeholder.

## Revisit Me

When the owner's name, links, role or reuse axes change, or they ask to update Me, interview only the sections in question. Show each change as old → new, keep the owner's own wording where it still holds, and write only the approved lines; set `date_modified` to today and read Me back. A reuse-axis change shifts later `ingest` purposes and `query` answers; say so before applying it.

**Settings for an existing vault.** Proposal only: for `.obsidian/app.json`, `.obsidian/daily-notes.json`, and the `data.json` of the `homepage`, `templater-obsidian` and `obsidian-excalidraw-plugin` plugins, list the exact top-level keys you would change with old and new values. Never write them; the owner applies changes, or authorizes them as a separate task.

## Resume logic

Every run starts at the pre-flight. For a fresh scaffold, resolve the roles and record paths and finish authorized bootstrap writes before filling placeholders (F1) or writing Me (F2). An existing vault with owner notes always stays in read-only diagnosis, apart from the approved Vault roles entries and an approved Me.

## Wrap-up

Read back the files written and list them, with each principle that changed a decision and what it changed. Then suggest:

1. `status` — the vault at a glance.
2. A first `ingest <URL>` — when the purpose question comes, answer with one of the reuse axes in Me (a letter to your future self).
3. A first `query <question>`.
4. As it grows: recurring open questions become Research Question cards in the Questions folder the guideline names; a defended claim becomes a Synthesis card.
5. Later: `capture` for collecting before ingesting (`ingest` processes the Inbox), `qmd` for search (`ingest` refreshes it).

Do not install skills, sync, migrate notes, ingest, delete files, or commit as a side effect; the wiki index and wiki log are the vault's records and Git never replaces them. A commit happens only when the owner separately asks.

Tools: `rg`, `sed`, `cp`, `obsidian-cli`.
