---
aliases: ["{handle, former name or translation}"]
author:
  - {author the live policy names, otherwise the writing agent's role name}
date_created: {original creation date, or today for a new page}
date_modified: {today, YYYY-MM-DD}
description: "{one or two English sentences saying what the publisher puts out}"
effort: {runtime-reported reasoning effort, or default}
feed_url: {plain URL of the RSS or podcast feed}
image: {plain URL of the channel avatar or show artwork}  # only on a lasting host
instagram_url: {plain URL of the publisher's own Instagram account}
model: {runtime-reported model id}
operators:
  - "[[{person or organization behind it}]]"
platform: {youtube | podcast | newsletter | blog}
related:
  - "[[{existing note this publisher connects to}]]"
source:
  - "[[{Raw or owner record the page draws on}]]"
tags:
  - {subject tag, about five}
type: {media type the live policy uses}
url: {plain URL of the channel, show or publication}
---

# {Name the publisher displays}

> [!abstract] TL;DR
> {What it publishes, for whom and how often.} **{Why the owner follows it.}**

## Origin

{Who runs it — [[{operator}]] — when it started, and the purpose they stated.}[^origin]

## Explanation

{What a typical item looks like, through one concrete example, and how the output has changed, with dates.}[^format]

## Published

- [[{YYYY-MM-DD}]] [{title of one video, episode, issue or post}]({URL}) — {one line on what it covers}
- [[{YYYY-MM-DD}]] [[{Raw the owner handed over}]] — {one line on what it covers}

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

## Personal Insights

### {Theme or judgment}

{Scene in [[Owner record]]: what happened, the owner's own words where they carry the judgment, and why it mattered.}

**Takeaway:** {Concrete next action or decision rule.}

## References

- {Author or publisher}. [{Title}]({URL}).
	- {Publication date, or that none is shown. What it establishes.}

[^origin]: {Locator, and the limit of this evidence when it changes how to read the claim.}
[^format]: {Locator, and the limit of this evidence when it changes how to read the claim.}
