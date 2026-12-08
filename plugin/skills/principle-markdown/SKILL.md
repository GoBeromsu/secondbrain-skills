---
name: "principle-markdown"
description: "Apply whenever writing or restyling Markdown in a note: frontmatter, wikilinks, external links and embeds, lists, code fences, callouts, footnotes, tags, math or Mermaid; a note's headings, tables, bold and terms; a TL;DR or Key Insight callout; quoting, translating or interpreting a source; and deciding whether a structure prose would make the reader rebuild should be drawn as a diagram."
disable-model-invocation: true
license: MIT
---

# Markdown

Obsidian, Bases, linters and later agents read a note from its raw characters, so frontmatter, links and blocks mean the same thing everywhere only when their form is exact. Standard Markdown is assumed knowledge; the syntax Obsidian adds is in the references.

## Shape and terms

A reader scans before reading, so the shape of a note tells them where an answer is and the terms tell them it is the same thing each time.

- Write a heading that predicts its content, and keep under it only what answers the same question.
- Use a list for steps and options, prose for an argument, and a table when several things are compared on several criteria.
- Bold only what a reader scans for, such as a key term, a decision or a warning.
- Use one term for one concept throughout, following the existing page's title, so the reader never wonders whether two words mean two things.
- Write a TL;DR or Key Insight callout as plain sentences with at most one bold phrase, naming a note or product in plain words; it is read first and often alone, so the sections below carry the links and footnotes for the same claims.
- A document type's required headings and templates stay as they are.

## Quotation and attribution

A reader must be able to tell whose words they are reading: the source's, a translator's, or the writer's.

- Put quoted source text, its translation, its interpretation and the writer's own words in separate paragraphs or under short labels (`Translation`, `Interpretation`, `My words`).
- Keep a translation out of the blockquote that holds the original, and mark it as a translation.
- Present a sentence as a quotation only when its source is named and contains it word for word.
- When prose names a scholarly author to develop an argument, cite in APA 7 in text, without a link (`Author (Year, p. 12)`), and give the full APA 7 entry with one link in `## References`. The author and year orient the reader to the argument.
- For web pages, GitHub commits and pull requests, specs, tools and datasets, use a numbered footnote (`[^1]` with `[^1]: [label](URL)`), not APA in-text or a References entry. Put the clickable link there so readers can jump to the source without interrupting the prose.
- Keep footnote labels free of spaces, numbered by preference: Obsidian breaks both ends of `[^New Yorker]`.

## Diagrams

Draw a structure the reader would otherwise rebuild in their head: stages, a change of state, containment, which part calls which, a branch between paths.

- Use `obsidian-visualize` to put an inline Pele diagram beside the paragraph it illustrates, with each box and arrow grounded in the sources read.
- Nest regions for containment, show transitions for changing state, branch where paths diverge. When a source defines the subject with a diagram, draw that diagram's own structure (four overlapping circles as a Venn), not a flow of boxes.
- This is a judgment per page, not a quota: a subject one sentence or a table already carries gets no diagram, and a calculation stays in prose or a table.

## Frontmatter

- Indent YAML with two spaces per level; YAML rejects a tab as indentation.
- Fill every value by YAML's own rules: lists stay lists with one item per value, and a value containing `"` or `\` follows double-quoted escaping.
- Quote a wikilink in YAML (`"[[Name]]"`). Name an entity that has a page in the vault as that wikilink, not as plain text (`organization: "[[Imperial College London]]"`).
- On a wiki page, sort keys alphabetically, as the vault's linter does.
- On a wiki page, put an external URL under a key ending in `_url` (`blog_url`, `github_url`, `instagram_url`, `linkedin_url`, `website_url`, `x_url`, `youtube_url`), as a plain URL. Use `url` for a non-product Entity's canonical homepage only. For a product's repository or homepage, use `github_url` for the hosts `github.com` and `www.github.com`, regardless of path, and `website_url` for any other host, including `github.io`. A bare `url` on a product hides which host it points at, so a product does not use it; follow [`entity`'s update rules](../entity/SKILL.md) for legacy values. Put other web sources in citation footnotes. A Raw keeps the provenance keys its ingest schema defines, such as `source` and `referenced`.
- Add `status` only to a note that tracks a lifecycle; elsewhere it is noise a Base will still filter on.
- `status` takes one of six lowercase values, so one Base filter or kanban column works across every kind of note: `backlog` (collected, no commitment yet), `todo` (the owner said they will do or read it), `inprogress` (started), `stop` (started, then paused or dropped; back to `inprogress` when resumed), `review` (finished, waiting for the owner's check or write-up), `done` (finished and checked). A new note starts at `backlog` unless the owner states a later stage; only the owner's words change it, because `todo` and `stop` exist to record what the owner chose, not what an agent inferred from activity or silence. A book's reading state uses the same six. Any other value (`active`, `reading`, `in-progress`) is legacy: report it and leave the mapping to the owner rather than guessing one.
- Leave `---` out of the body; Obsidian reads it as a frontmatter delimiter, not a separator.
- Use the key the vault already uses for a meaning, and omit an optional key whose value is unknown rather than inventing one.

## Links and embeds

- Link a vault note as `[[Note]]` and an external destination as `[label](URL)` in its citation or other appropriate location, wrapping a URL that holds a space or an unmatched `(` as `<URL>` so it still renders. Do not leave raw URLs in authored prose; keep literal paths or URLs in commands, code, quotations and captured source text intact.
- Use each URL or wikilink target at most once in the note body, counting prose, footnotes and References; frontmatter properties such as `source` and `related` do not count, because readers navigate from the body. A cited work keeps its one link in its References entry or footnote definition. Reuse the same `[^1]` for repeat web citations; use plain text for later mentions of a vault note. Repeating the destination adds no navigation.
- Call a person by another name with `[[Full Name|Short Name]]` (`[[Ada Lovelace|Ada]]`).
- Link a note only after reading the target confirms it supports what the sentence says, and create no page just to have a link target.
- Embed an external image or video by its URL in image syntax (`![Diagram](https://example.com/diagram.png)`), not in an HTML tag, instead of downloading it into the vault; download only when the user asks.
- Keep the extension on every target that is not a Markdown note (`[[Team Board.canvas]]`), and add enough folder path to make a shared basename unambiguous.

## Blocks

- Indent each nested list level with the note's existing indent character, and with one tab per level where the note has none; mixed tabs and spaces make list depth ambiguous.
- Leave indentation inside code blocks and quotations as the source has it.
- Name a language on every code fence, and `text` when there is none.
- Put a space after a closing `**` that follows punctuation and is followed directly by a letter (`**traceability(audit)** suffix`), because that marker does not close the emphasis; leave `**term**suffix` as it is.

## Vault linter

The Obsidian Linter plugin can rewrite a note whenever the owner opens or saves it, which turns an agent's write into a diff and can undo an agent's edit.

- Before writing a note, read the vault's `.obsidian/plugins/obsidian-linter/data.json` when it exists, and write in the shape its enabled rules produce, so a lint changes nothing. [linter](references/linter.md) says what each rule produces. Mind the rules a writer misses most: key order, the order, style and quoting of list values, heading case, and a space wherever Hangul meets a Latin letter, a digit or a closing link or footnote (`Claude Code 의 설정 [^1] 은 2024 년 3 월에`). That spacing can look wrong in Korean, but the Linter adds it on the owner's next open anyway.
- Where an enabled rule would break a rule here or the source's own words, keep this principle and name the rule in the report.

The vault's live policy overrides any line here. This principle shapes a write the task already asked for; it is not a reason to make one, and not a reason to withhold one.

## References

Open only the one the write needs.

- [properties](references/properties.md): property types, YAML traps, links in properties, tags, editing an existing block.
- [links](references/links.md): wikilink forms, block identifiers, targets that are not Markdown notes, destination resolution.
- [embeds](references/embeds.md): embed forms, sizing, external media, search-result embeds.
- [callouts](references/callouts.md): callout form, folding, nesting, types, custom CSS.
- [syntax](references/syntax.md): tags, comments, highlights, tables, math, Mermaid fences, footnotes.
- [linter](references/linter.md): the shape each Obsidian Linter rule gives a note.
