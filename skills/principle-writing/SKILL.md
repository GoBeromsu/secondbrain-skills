---
name: "principle-writing"
description: "Apply whenever writing or revising the prose of a note someone will read later without this conversation: the body of a new note, a wiki page written from research, a page that already exists (including one found by an alias, of any kind), or prose someone else wrote, the owner's sentences above all. Use it even when the task only says to add, update or tidy a page."
disable-model-invocation: true
license: MIT
---

# Writing

A note is read later by someone who was not there when it was written, often its owner months on, and who trusts that its sentences are the evidence's and their author's.

## A note that stands alone

- Write the body as the canonical text for a reader who never saw the conversation: name the people who spoke or decided (the owner as "I", see [The author's voice](#the-authors-voice)), and leave out the exchange that produced the note.
- Put uncertainty next to the content it qualifies ("amount unconfirmed"), once.
- Let the reader tell observation, assumption and interpretation apart.
- Prefer the primary source, and mark a claim whose source could not be checked as unchecked.

## The page is not a research log

The reader came for the subject and the owner's judgment. How the page was researched is the writer's process, it goes stale at once, and it buries the content, so it belongs in the report to the owner.

- Leave out which documents were read, at which commit or branch, and what was skipped, not run or not re-verified.
- Show sources as citations: frontmatter `source`, footnote locators and References.
- State a limit of the evidence as a fact about the evidence ("the maker's retrospective, not independent research"), not as what the writer did.
- Describe what a thing does rather than naming the source file that does it; a path or command belongs on the page only when the owner would type or open it themselves.

## The author's voice

The owner trusts that a sentence under their name is still theirs; a paraphrase quietly changes what they said.

- Line-edit prose, preserving the author's voice and meaning, and only prose the task asked for.
- Keep a sentence the owner wrote word for word when you revise the page around it: move it whole or leave it.
- Write as the owner. The vault is theirs, so a note refers to them in the first person of its language (I, my; 나, 내), never by their name, as "the owner" or as "the user": a page that calls its own author by name reads like someone else's file on them. Their name stays only in a wikilink to their own page, a verbatim quote, and words someone else said about them.

## Personal Insights

Help the owner recognize their own experience and decide what to do next. A clip can explain the subject; it cannot establish what happened to the owner.

- Search vault records by name, aliases and related situations. Read hits in context for a scene where the owner encountered, tried, was asked about, or missed the subject. A bare mention or a copied example establishes no scene; an owner observation in a clip counts only when clearly theirs.
- Group scenes under `###` headings named for the theme or judgment, not the date. Say, in the first person, what happened and why it mattered. Link the record in the paragraph and quote the owner's words verbatim when they carry the judgment. Keep changes of mind together and label any inference as interpretation, not an owner statement.
- End with one **Takeaway:** a concrete next action or decision rule tied to the scenes. When none is documented, write only “No scene of mine is documented in the vault.” in the note's language One real scene is enough; don't pad it.
- Keep useful outside perspectives attributed under `### External Views` in the relevant evidence section, outside Personal Insights. On revision, move useful existing material there instead of treating it as the owner's view.

<examples>
<example>[[Pilot Debrief]] records stopping the trial after the second timeout: “We couldn't tell retries from duplicates.” I needed a reliable count before judging stability. **Takeaway:** Add request IDs before the next trial.</example>
<example>A teammate asked me to estimate staffing in [[Scheduling Call]]. I had the average but not the busiest-hour count. **Takeaway:** Bring the peak-hour count to the next staffing review.</example>
<example>A reading list merely names the tool and a reviewer describes using it. Personal Insights: “No scene of mine is documented in the vault.” Put the attributed review in External Views if useful.</example>
</examples>

## Revise and consolidate

An existing page is the owner's accumulated record. An update makes it better without losing anything valid on it.

- Add only what is new: claims, sources and links the page does not already carry.
- Draft from the inspected evidence, not from the page's own prose, which would only echo what is already there.
- Change an existing statement only on verified evidence; when a source conflicts with it, keep both, attributed.

The step-by-step procedure (before-image, separate reviewer, template migration) is in [updating](../ingest/references/updating.md). The vault's live policy overrides any line here. This principle shapes a write the task already asked for; it is not a reason to make one, and not a reason to withhold one.
