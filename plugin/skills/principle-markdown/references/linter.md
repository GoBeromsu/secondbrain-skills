# Obsidian Linter Reference

What each Linter rule makes a note look like, checked by running the plugin's own rule runner (obsidian-linter 1.35.0) on sample text. In the vault's `.obsidian/plugins/obsidian-linter/data.json`, `ruleConfigs.<rule>.enabled` turns a rule on, its other keys and `commonStyles` set the details, and `foldersToIgnore` / `filesToIgnore` exempt notes. Write only for the rules that are on.

## Frontmatter

| Rule | Write |
| --- | --- |
| `yaml-key-sort` | Keys in the rule's order: any `yaml-key-priority-sort-order` keys first, then the rest in `yaml-sort-order-for-other-keys` (e.g. ascending alphabetical). A YAML comment line inside the frontmatter is dropped, so leave template comments out. |
| `insert-yaml-attributes` | Every key in `text-to-insert`; with no value, write it empty in its array style (`aliases: []`, `tags: []`). |
| `yaml-timestamp` | `date-created-key` and `date-modified-key` in `format` (e.g. `YYYY-MM-DD`), dated in the vault machine's local time zone, not UTC. Set the modified key to today on every write: a lint that changes anything resets it to the lint date. An existing created date is kept. |
| `format-tags-in-yaml` | Tags without `#`. |
| `dedupe-yaml-array-values` | No value twice in a list (aliases, tags, and other lists when `dedupe-array-keys` is on). It rewrites each block list it checks with an item quoted only where YAML needs it: `- Claude`, `- memory`, but `- "[[Note]]"`, `- "2026"`, `- "a: b"`. |
| `sort-yaml-array-values` | `aliases` and `tags` values in `sort-order`; ascending puts symbols first, then Latin letters ignoring case, then Hangul: `["@sws", "deep sleep", "Slow Wave Sleep", "SWS", "서파 수면"]`. Other lists only when `sort-array-keys` is on. |
| `commonStyles` | When a rule rewrites `aliases` or `tags`, it uses `aliasArrayStyle` / `tagArrayStyle`: single-line is `aliases: ["@probe", "Probe"]`, multi-line is a `- item` block. |
| `compact-yaml` | No blank line right after the opening or before the closing `---`. |
| `add-blank-line-after-yaml` | One blank line after the closing `---`. |

## Headings

| Rule | Write |
| --- | --- |
| `capitalize-headings` (Title Case) | English words capitalized, except `lowercase-words` after the first word and `ignore-words` kept as listed; Hangul unchanged: `## How it Works?`, `## Step 1 of 3`, `## 결론과 Next Steps`, `## API Design in TypeScript and macOS`. |
| `remove-trailing-punctuation-in-heading` | No trailing character from `punctuation-to-remove` (`## Key Insight`, not `## Key insight:`); `?` stays. |
| `headings-start-line` | `#` at the start of the line. |

## Body

| Rule | Write |
| --- | --- |
| `space-between-chinese-japanese-or-korean-and-english-or-numbers` | A space between Hangul and a Latin letter or digit, either side (`AI 가`, `2024 년 1 월`, `GPT-4 로`, `v1.2 를`), and between Hangul and a bracket, link or footnote reference on either side (`기억 공고화 (출처 1 개)`, `파형 (델타파) 이`, `[[A]] 의`, `` `npm i` 를 ``, `[출처](https://example.com) 의`, `글 [^1] 은`). Unchanged: after `**bold**`, `*italic*`, `==highlight==`, `%` and curly quotes; inside a wikilink's display text, code and math. Applies in headings, lists, tables, blockquotes and footnote definitions. In Korean prose use “ ” or ‘ ’: a straight `"따옴표"` becomes `" 따옴표 "`, and `'따옴표'` likewise. |
| `proper-ellipsis` | `…`, not `...`. |
| `auto-correct-common-misspellings` | Correct spelling. Its word list also rewrites a run-together word in a footnote label (`[^newyorker]` → `[^New Yorker]`, which no longer renders); a numbered label is safe. |
| `remove-multiple-spaces` | One space between words. |
| `trailing-spaces` | No trailing spaces or tabs; with `two-space-line-break` on, a two-space line break survives unless a custom regex strips it. |
| `customRegexes` | Text the enabled `find` patterns would not match. A pattern like `(?<=\n)[ \t]+\r?\n\|[ \t]+$` removes trailing whitespace and deletes a whitespace-only line, joining the paragraphs around it, so separate paragraphs with an empty line. |
| `unordered-list-style` (consistent) | The note's first bullet marker for every bullet; `convert-bullet-list-markers` turns `•` into it. |
| `space-after-list-markers` | One space after a list marker. |
| `remove-consecutive-list-markers`, `remove-empty-list-markers` | One marker per item, no empty items. |
| `blockquote-style` (space) | `> text`. |
| `empty-line-around-code-fences` | An empty line before and after each fence. |
| `remove-link-spacing` | `[text](url)`, no padding inside the brackets. |
| `remove-hyphenated-line-breaks` | No word split by a hyphen at a line end. |
| `*-on-paste` | Nothing to write; they act only on pasted text. |

A rule that rewrites body text (spacing, spelling, ellipsis) also rewrites quoted and captured source text. Keep the source's characters there, as `principle-archival` requires, and name the rule in the report.
