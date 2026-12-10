---
aliases: ["{handle, localized name or romanization}"]
author:
  - {author the live policy names, otherwise the writing agent's role name}
blog_url: {plain URL of their blog}
channels:
  - "[[{media Entity this person runs or hosts}]]"
date_created: {original creation date, or today for a new page}
date_modified: {today, YYYY-MM-DD}
description: "{one or two English sentences saying who the person is}"
effort: {runtime-reported reasoning effort, or default}
emails:
  - {email address a source states}
github_url: {plain URL of their GitHub profile}
image: {plain URL of a profile photo a source shows}  # only on a lasting host
instagram_url: {plain URL of their Instagram profile}
last_interaction: {YYYY-MM-DD of the latest owner record showing direct contact}  # only when a record shows contact
linkedin_url: {plain URL of their LinkedIn profile}
model: {runtime-reported model id}
organization: "[[{organization they belong to}]]"
phones:
  - "{phone number a source states}"
related:
  - "[[{date_created} {Name}]]"  # only when the impressions note exists
  - "[[{existing person or note this person connects to}]]"
source:
  - "[[{Raw or owner record the page draws on}]]"
tags:
  - {subject tag, about five}
threads_url: {plain URL of their Threads profile}
type: {person type the live policy uses}
url: {plain URL of their personal homepage}
x_url: {plain URL of their X profile}
youtube_url: {plain URL of their YouTube channel}
---

# {Real name in its original language and script}

> [!abstract] TL;DR
> {Who they are and what they do now.} **{What they mean to the owner, from the owner's records.}**

## Recent

{What they focus on now, in one line.}[^focus]

- [[{YYYY-MM-DD}]] {One fact} — [{label}]({URL})
- [[{YYYY-MM-DD}]] {One fact} — [[{Raw the owner handed over}]]

## In My Network

{Only when a record shows direct contact:} **Last interaction:** [[{YYYY-MM-DD}]] {what happened}, in [[{owner record}]].

{How they show up in the owner's records — met, followed, quoted, worked with, introduced by — and what that means for the owner, each sentence citing its record.}[^network]

```mermaid
flowchart LR
  O(("{owner}")) -- "{relation from records}" --> P["{Name}"]
  P -- "runs" --> C["{Channel}"]
  P -- "{relation a source states}" --> Q["{existing person}"]
```

## Mentions

```base
filters:
  and:
    - file.hasLink(this.file)
    - file.path != this.file.path
    - file.ext == "md"
    - file.basename != "index"
    - file.basename != "log"
formulas:
  updated: 'file.mtime.format("YYYY-MM-DD")'
  cover: 'if(note.image, note.image, if(note.cover_url, note.cover_url, ""))'
properties:
  note.type:
    displayName: Kind
  note.description:
    displayName: Summary
  formula.updated:
    displayName: Updated
views:
  - type: cards
    name: Mentions
    groupBy:
      property: type
      direction: ASC
    order:
      - file.name
      - description
      - formula.updated
    sort:
      - property: file.mtime
        direction: DESC
    limit: 30
    image: formula.cover
    imageAspectRatio: 0.75
    cardSize: 110
  - type: table
    name: Timeline
    order:
      - file.name
      - type
      - formula.updated
    sort:
      - property: file.mtime
        direction: DESC
```

## Background

{Where they come from and how they came to the work they are known for, with changing roles dated.}[^origin]

## References

- {Author or publisher}. [{Title}]({URL}).
	- {Publication date, or that none is shown. What it establishes.}

[^focus]: {Locator of the source that states their current focus.}
[^network]: {Vault note and heading, and what the record alone does not confirm.}
[^origin]: {Locator, and the limit of this evidence when it changes how to read the claim.}
