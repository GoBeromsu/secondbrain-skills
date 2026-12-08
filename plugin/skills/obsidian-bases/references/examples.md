# Complete Examples

### Task Tracker Base

```yaml
filters:
  and:
    - file.hasTag("task")
    - 'file.ext == "md"'

formulas:
  days_until_due: 'if(due, (date(due) - today()).days, "")'
  is_overdue: 'if(due, date(due) < today() && status != "done", false)'
  priority_label: 'if(priority == 1, "🔴 High", if(priority == 2, "🟡 Medium", "🟢 Low"))'

properties:
  note.status:
    displayName: Status
  formula.days_until_due:
    displayName: "Days Until Due"
  formula.priority_label:
    displayName: Priority

views:
  - type: table
    name: "Active Tasks"
    filters:
      and:
        - 'status != "done"'
    order:
      - file.name
      - status
      - formula.priority_label
      - due
      - formula.days_until_due
    groupBy:
      property: status
      direction: ASC
    summaries:
      formula.days_until_due: Average

  - type: table
    name: "Completed"
    filters:
      and:
        - 'status == "done"'
    order:
      - file.name
      - completed_date
```

### Reading List Base

```yaml
filters:
  or:
    - file.hasTag("book")
    - file.hasTag("article")

formulas:
  reading_time: 'if(pages, (pages * 2).toString() + " min", "")'
  status_icon: 'if(status == "inprogress", "📖", if(status == "stop", "⏸️", if(status == "done", "✅", "📚")))'
  year_read: 'if(finished_date, date(finished_date).year, "")'

properties:
  note.author:
    displayName: Author
  formula.status_icon:
    displayName: "Status"
  formula.reading_time:
    displayName: "Est. Time"

views:
  - type: cards
    name: "Chosen"
    order:
      - cover
      - file.name
      - author
      - formula.status_icon
    filters:
      not:
        - 'status == "backlog"'

  - type: table
    name: "Reading List"
    filters:
      and:
        - 'status == "todo"'
    order:
      - file.name
      - author
      - pages
      - formula.reading_time
```

### Daily Notes Index

```yaml
filters:
  and:
    - file.inFolder("Daily Notes")
    - '/^\d{4}-\d{2}-\d{2}$/.matches(file.basename)'

formulas:
  word_estimate: '(file.size / 5).round(0)'
  day_of_week: 'date(file.basename).format("dddd")'

properties:
  formula.day_of_week:
    displayName: "Day"
  formula.word_estimate:
    displayName: "~Words"

views:
  - type: table
    name: "Recent Notes"
    limit: 30
    order:
      - file.name
      - formula.day_of_week
      - formula.word_estimate
      - file.mtime
```

### Worked Example: Expected Rows and Order

State the expected result before opening the app, so a mismatch is a finding. Three notes, all `kind: study`: `Study-A` (`status: inprogress`, `priority: 2`), `Study-B` (`inprogress`, `1`), `Study-C` (`done`, `0`).

```yaml
filters:
  and:
    - kind == "study"
    - status == "inprogress"
views:
  - type: table
    name: Active studies
    groupBy:
      property: status
      direction: ASC
    sort:
      - property: priority
        direction: ASC
    order:
      - file.name
      - priority
    limit: 2
```

Expected (observed in Obsidian 1.16.0): one group `status inprogress`, rows `Study-B` (1) then `Study-A` (2).

- `Study-C` is excluded by the filter, not by the limit.
- `Study-B` comes first because of `sort`; `order` only places the name column left of priority.
- The toolbar count is the rows in this view, not a vault-wide count.

A readback that differs from what you wrote is a wrong document; a correct document with different rows is a wrong result.
