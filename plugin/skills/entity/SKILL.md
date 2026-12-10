---
name: "entity"
description: "Apply when the user shows interest in a specific named thing (not a kind or a method): a product, tool, library or model, a person, an organization, a place, a book, a paper, a channel, podcast or newsletter, or an event or programme such as a hackathon, conference or scholarship. Research it and write or update its Entity page in the wiki from the template for its type. Also use when the owner asks to add, record or update a note on one named person, company, product, book, paper, place, event or programme, or brings news about one; a kind or method the owner labels an Entity is handed off, not written as one. Material the owner hands over to compile, such as a paper's PDF or an article, belongs to ingest; a request to save it without compiling belongs to capture."
license: MIT
---

# Entity

Research one identifiable thing and leave the wiki with one Entity page that tells the owner what a source alone cannot: what it is, where it came from, how it really works, and what their own records show about it. Every type is one sourced synthesis, rewritten as evidence grows, with no append-only zone. Open each principle named at a step by reading `../<principle>/SKILL.md` before acting on that step; `principle-knowledge-notes`' Writing one page governs roles, lookup, title, form, entity links, the work note and the report.

## Step 1 — Resolve the type, the vault roles and the target

Open `principle-knowledge-notes` and `principle-editing`. Confirm by the principle's criteria, not the owner's label, that the thing is one named individual; when it is a kind (a Term or Concept), name that kind and why, and ask once before writing. Then pick the type and its template.

| Type | What it is | Template |
| --- | --- | --- |
| `person` | a named human | [person](assets/person.md) |
| `organization` | a company, lab, team, school, government body | [organization](assets/organization.md) |
| `place` | a named location: venue, city, landmark | [place](assets/place.md) |
| `paper` | one scholarly work, identified by DOI and citekey | [paper](assets/paper.md) |
| `book` | one book work and edition | [book](assets/book.md) |
| `media` | a publisher that keeps putting things out: a YouTube channel, podcast, newsletter, blog | [media](assets/media.md) |
| `product` | named software, a service, a library, an agent, a model or a dataset | [product](assets/product.md) |
| `event` | a named happening or programme with a time: a hackathon, conference, scholarship, cohort or award round; one-off or recurring | [event](assets/event.md) |
| optional | any other named individual: a movie, an album, a game title | [other](assets/other.md) |

A registered template never brings back an append-only zone (`## Wiki`, `## From Sources`).

Resolve the roles and the permanent-notes folder. The live policy decides each type's folder, and adding to an existing type folder needs no approval. A required type with no folder gets one without asking: the folder existing notes of that type or a synonym already use (`channel` → media, `people` → person, `program` or `programme` → event), otherwise a new one beside the existing Entity folders in their naming and numbering, named in the report for the owner to register. For an optional type with no folder, name the type, the proposed folder and its Entities and ask; without approval create nothing and list them as candidates.

## Step 2 — Look the entity up in the vault

Look it up as the principle describes, adding handles and identifiers (ISBN, DOI, citekey, repository) to the names. Updating an existing page, open `principle-writing`; when the run only brings news, add just the new claims.

## Step 3 — Gather before writing

One source rarely carries all the page needs, so collect evidence first and write second. Open `principle-archival`.

- **The maker's or subject's own account.** Beyond what triggered the page, read their own pages for origin and mechanism: an about or history page, the documentation of the feature the owner cares about, release notes for what changed; for a repository, the README and the files that carry the claim at one commit. When a page that should carry the origin could not be found, say which was sought instead of stretching one source.
- **The owner's record.** Use [Personal Insights](../principle-writing/SKILL.md#personal-insights) to look for scenes across daily, periodic, project and meeting notes, not just the notes the request names.
- **The limits.** For each claim, note what its evidence does not establish: a maker's retrospective is not independent research, a documented rule is not a measured effect.

## Step 4 — Write the page

Fill the type's template. Open `principle-writing` and `principle-markdown`.

- Title a person with the real name a source confirms, in its original language and script; never infer one. When none is confirmed, title the page with the name they publicly go by (a pen name or on-air name such as "리히트"), set `real_name: unconfirmed`, and say so in Background: an unconfirmed real name is not a reason to skip the person page, because the owner needs the person and their channel linked. Handles and romanizations go in `aliases`.
- When the live policy names `layer: entities` for Entities or types them `wiki-page`, a new page also gets the wiki-page fields of the [frontmatter contract](../ingest/references/frontmatter.md): `layer: entities`, `explored: false`, `confidence` and `verificationStatus: unverified`. An existing page keeps its own `explored`, `confidence` and `verificationStatus`.
- External URLs follow `principle-markdown`'s `*_url` rule, with `feed_url` and `source_url` as the vault's properties define them. Omit unknown slots; never write a bare `url` on a product, even when a registered template still lists it.
- Updating an older product, move its `url` by that host rule only when the value is a plain URL and the destination key is absent; otherwise leave it and report why. Older keys (`youtube`, `x`, `linkedin`, `website`, `feedUrl`, `repository`) move only a URL with the same meaning; a bare handle or conflicting value stays and is reported.
- Channels and profiles are frontmatter keys, never a list in the body.
- TL;DR's bold phrase says why it matters to the owner's work; on a person, what they mean to the owner from the owner's records.
- Origin separates the maker's or subject's account (who, when, background, the problem they said prompted it) from what it is today; a person's goes under `## Background`, after the network sections.
- Explanation opens with one concrete worked example and follows the mechanism or work the owner depends on. Bold the one reading a newcomer usually gets wrong. Date changing features, prices, roles and versions.
- Where the type has Personal Insights, write it using `principle-writing`.
- One named footnote per source passage, reused, with its locator and, where it changes how the claim reads, the limit of that evidence.

## Type rules

- **person.** The page answers three questions for the owner: what they did recently, what they mean to the owner, and where they sit in the owner's network.
	- *Access paths.* Every public profile a source confirms goes in its `*_url` key, so the owner can reach them from frontmatter. A channel they run is a separate media Entity linked in `channels`, and that channel lists them in `operators`: a person and their channel are two pages, linked both ways, never merged.
	- *Recent.* Each run searches the web for what they did in roughly the last six months (posts, videos, talks, jobs, releases). The section opens with one footnoted line on what they focus on now, then at most five dated lines, newest first, one fact each with its caveats and side details left to Background: `- [[YYYY-MM-DD]] {fact} — [label](URL)`, or `— [[Raw]]` only for a Raw the owner handed over. Pick what matters to the owner: a change of role or title, an opening they recruit for, a turn in their work, work done with the owner. Contact with the owner (meetings, mail) belongs in In My Network, not here. Fold what no longer fits into Background, one or two sentences per theme, instead of deleting it. Say when the search found nothing new.
	- *Photo.* Set `image` to the plain URL of a profile photo a source shows, only on a host that keeps the URL alive: Wikimedia Commons, a GitHub avatar `https://github.com/<login>.png`, a YouTube channel avatar, or their own site. Instagram and Threads CDN URLs expire, so never use them. When no source shows a lasting photo, omit the key.
	- *In My Network.* Search the owner's records (daily, meeting, project notes, chats) for the person by name, aliases and handles. When a record shows direct contact (met, messaged, called), set `last_interaction` and the **Last interaction** line to the latest one; following or watching is not contact. When no record shows contact, omit both the key and the line. Then say what they mean to the owner, each sentence citing its record; a conclusion no record states is labelled interpretation. Draw one Mermaid `flowchart LR` of the owner, the person, their channels and organization, and every existing person page a source or record ties them to, each edge labelled with a relation the evidence states.
	- *Mentions.* Put the template's inline `base` code block under `## Mentions`, unchanged: it shows every note linking this page as cards grouped by `type`, with its `description`, last-modified date and its `image`, else `cover_url`, as the cover, plus a Timeline table, and updates itself. It leaves out the wiki's `index` and `log` records and non-Markdown files. Never create a separate `.base` file for it, and never hand-list mentions in the body.
	- Impressions the owner wrote do not live on the entity: move them, sentences unchanged, into a new note in the permanent-notes folder named `{date_created} {Name}`, with the person page's `date_created`, `authorship: user` and `related: "[[{Name}]]"`; the person page's `related` then links it back. This is the one permitted new note in the work area.
- **organization.** The name it uses for itself. A branch with its own address is its own Entity; a product it makes, a channel it runs and a place it occupies are separate Entities, linked.
- **place.** The name in local use, qualified by area when shared. A trip or itinerary is not a place; the organization that runs it is its own Entity.
- **media.** `## Published` lists each video, episode, issue or post as `[label](URL)`, or as its Raw when the owner handed it over. The person or organization behind it is its own Entity in `operators`, named in Origin, and that person's page lists the channel in `channels`; a channel never replaces its operator's page. When a source names the operator but no page exists, list the person page as a candidate. Set `image` to the channel avatar or show artwork under the same lasting-host rule as a person's photo, and put the same inline Mentions `base` block under `## Mentions` as on a person.
- **book.** Identity is the work and edition: search by ISBN, author, translator, publisher and edition before creating; a translated or alternate title alone is not a different work, and editions are separate Entities, never merged silently. For a classic, distinguish the recognized local title, the original-language title, the translator and the edition. Set bibliographic keys (`isbn`, `publisher`, `date_published`, `total_page`, `image` for the cover) only from the publisher or bookstore page; they live in frontmatter alone, so the body neither repeats them nor labels any line `observed`, `inferred` or `owner`. Each confirmed `author` is a wikilink to their person Entity, found or written with the person template. Origin rests on one official book introduction taken from the web; References also carries what the author said about the book on their own channels (YouTube, blog) when a search finds it. TL;DR mixes what the book argues with what it means to the owner, drawn from their records (the highlights they chose, Personal Insights, daily notes) and otherwise marked as theirs to fill, never reading counts or sync data such as how many highlights there are. Keep the table of contents in original order and language; an empty one is unfinished work. Chapter Raws go under `## Chapters`, progress as appended dated lines whose latest line per chapter is its state. `## Highlights` is filled only by the owner or a highlight-sync tool. Never set or change `bookstore`, `date_started` or `date_finished`. `status` is the owner's reading state in `principle-markdown`'s six values: a new book Entity gets `backlog`, or the stage the owner states (`todo` only when they say they will read it); after that, change it only to a value the owner states, never from chapters read, progress lines or highlights. `status` stays only on a book in a registered Entity folder of the live policy's book type with a real `## Reading Progress` heading.
- **paper.** Identity is `doi` and `citekey`, resolved against the actual paper and identical to its Raw; surname plus year is a search hint, never identity. A provisional citekey carries `citekeyProvisional: true`; a later registered key is recorded and the page is never renamed for it. Link the paper's Raw only when the vault has one; a paper researched from the web is cited by `doi` and a `[label](URL)` reference, and gets no Raw.
- **event.** One page per named event or programme, not per round: `recurrence: one-off` for a single happening at a set time, `recurring` for one that runs again by cycle or cohort or keeps taking rounds. `date_start` and `date_end` hold the one-off's dates or the current or next round's; an earlier round's dates move into Schedule. The organizer is its own Entity, linked in Origin and `related`.
- **product.** Find the maker's existing person or organization page by real name, display name, aliases and handles (GitHub login, X), and add a handle a source confirms to that page's `aliases`, so the next lookup finds them. The README, documentation and release notes are evidence, not the page. A pinned repository link already carries its commit; label it plainly (`README`, `LICENSE`) and keep the sha out of prose.

## Step 5 — Link the work note

Link the entity from the work note as the principle describes. Open `principle-editing`.

## Step 6 — Read back and report

Read back and report as the principle describes. Before the footer, list source links, any impressions note moved out, type folders created, page candidates and optional-type candidates awaiting approval; the impressions note stays out of the footer.
