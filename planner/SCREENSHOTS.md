# Agile Planner docs — screenshots needed

487 screenshots. Save each one into `planner/assets/` using the
exact filename below. The docs pick them up automatically on the next build —
until then each slot renders a dashed placeholder naming the file it wants.

Guidance: capture the app at a comfortable browser width (about 1440px), use
the light theme unless the shot is specifically about dark mode, and use
realistic but fictional names and figures rather than real people's data.

## Your first sign-in

- [x] `welcome-start.png`
      The welcome, with Get started and Go straight to Planner
- [x] `welcome-picture.png`
      Choosing a picture, with Upload a photo and Use my initials under the pictures
- [x] `welcome-space.png`
      Creating a first space: its image, name, key and template
- [x] `welcome-open-space.png`
      Opening a space you can already see, with what you can do in each
- [x] `welcome-tour.png`
      The tour at Pinned, with the rest of the page in shade

## Getting around

- [x] `main-menu.png`
      The left navigation with Dashboards, My work, All work items, Teams, Pinned and Spaces, beside the list of boards
- [x] `pins-add.png`
      Pin to your menu: finding something to pin, with the ones already pinned marked
- [x] `pins-arrange.png`
      Arranging pins: handles, names to change, a group, and Done
- [x] `my-work-overview.png`
      My work: the Needs you cards, the items assigned to you grouped by status, and the side panels
- [ ] `shell-spaces-panel.png`
      The Spaces panel: Find a space, Starred and Recent with space images, and a row's menu with Create item, Unstar space and Space setup
- [x] `space-shell-kanban.png`
      A space's menu beside the main navigation, with Space setup at the bottom, and the board
- [x] `administration-planner-configuration.png`
      Administration: the Planner configuration menu with its groups, Find a page, and System and access at the bottom
- [x] `administration-system-access.png`
      System and access open beside Planner configuration, which is a strip of icons

## Spaces

- [ ] `spaces-list.png`
      All spaces with images, the Category column, the Category and Starred filters, a star per row and the Create space button
- [ ] `spaces-create-dialog.png`
      The Create a space dialog with the image and Change, name, key, description, category, template and visibility
- [ ] `create-space-templates.png`
      The Create space dialog with the template picker
- [ ] `space-setting-up.png`
      The Sprint tab while the space is set up
- [x] `space-settings-details.png`
      Space setup: its menu in groups (General, People, How work runs, Connections and import, Danger zone) beside the Details page, and the space's menu as icons
- [ ] `space-image-picker.png`
      The Space icon dialog: Gallery, Initials and Upload, with the preview
- [ ] `settings-space-categories.png`
      Planner configuration → Space categories with a count of spaces per category
- [x] `space-settings-danger.png`
      Space setup → Archive or delete
- [x] `space-settings-features.png`
      Space setup → Features in a plain space
- [x] `space-settings-schemes.png`
      Space setup → Schemes: the six schemes of a space, each with what it is for, its name and what it holds
- [x] `space-settings-schemes-workflow.png`
      The Workflows scheme opened: the map of a workflow, and its moves with who can make them
- [x] `space-settings-schemes-replace.png`
      The Replace dialog for workflows: the schemes to choose from and what changes in the space
- [x] `space-settings-schemes-edit.png`
      Edit scheme: for every space that uses it, or as a copy for this space
- [x] `spaces-add-people.png`
      Add people, opened from a space's ⋯ menu: two people and a group chosen, with the role they get
- [x] `space-members.png`
      Members and roles: adding a member, Check access and the list with everyone's role
- [x] `space-who-can.png`
      Who can, by action: the roles and members that can edit work items

## Space roles & permission schemes

- [ ] `settings-space-roles.png`
      Planner configuration → Space roles
- [x] `settings-permission-schemes.png`
      The permission schemes, with the spaces that use each and how it differs from the default
- [x] `settings-permission-scheme-role.png`
      A permission scheme with one role chosen: what it can do, area by area
- [x] `settings-permission-scheme-compare.png`
      Compare roles: every role side by side, with one change not saved yet

## Fields

- [ ] `fields-list.png`
      Planner configuration → Fields, Fields tab: built-in, locked and custom fields with their type and search option
- [ ] `fields-create.png`
      The Add a field dialog for a dropdown field
- [x] `fields-team-types.png`
      Adding a Team from a list field and choosing the teams on its list
- [x] `fields-team-item.png`
      A work item with its Team and a Teams field called Supporting teams
- [x] `fields-priority-context.png`
      Adding a context to Priority for bugs in one space, offering three of the five priorities with High as the default
- [x] `fields-option-translations.png`
      Renaming a priority, with its name in German under Translations
- [x] `fields-priority-look.png`
      Choosing a colour and an icon for a priority in Priority's default context
- [ ] `fields-contexts.png`
      The Contexts dialog of a dropdown field: the default context and a context for one space, each with its options
- [x] `fields-layout.png`
      Field layouts tab: the Default scheme, its work types, and the fields of a story with their Create, View, Edit and Required ticks
- [x] `fields-layout-save.png`
      Saving a change to a story's fields: for Story only or for all types that share them
- [x] `fields-layout-rules.png`
      A field opened on the Field layouts tab: its section, key field, public readers, and a rule that requires Root cause when Priority is Highest
- [ ] `fields-rollup-settings.png`
      The settings of a roll-up field: sum of Story points over everything below
- [ ] `fields-trash.png`
      Trash tab: a field with the days left and Restore

## Work types & hierarchy

- [x] `work-types-hierarchy.png`
      The Hierarchy tab: tasks can sit under stories and features, and the example shows both
- [x] `work-types-level.png`
      The Task level with Feature unticked: 142 items keep their parent
- [x] `work-types-new-level.png`
      Adding an Initiative level above Epic
- [x] `work-types-dialog.png`
      Adding Test case on the Story level, with the schemes that offer it
- [x] `work-types-added.png`
      Test case beside Story, with Choose its fields
- [x] `work-types-list.png`
      The Work types tab: each type with its level and Edit, and the link to Field layouts
- [ ] `work-types-schemes.png`
      The Schemes tab with the Default scheme and a copy

## Statuses

- [ ] `settings-statuses.png`
      Planner configuration → Statuses: the list with each status's category and purpose

## Workflows

- [x] `settings-workflows.png`
      Planner configuration → Workflows: each workflow's statuses, how many schemes use it, its version, and status migrations
- [x] `settings-workflow-new.png`
      The New workflow dialog: ready-made starts, each shown with its statuses
- [x] `settings-workflow-editor.png`
      The workflow map with a move selected: its name, where it starts and leads, and its rules in the panel at the side
- [x] `settings-workflow-table.png`
      The Table view: the moves from each status to each other status
- [x] `settings-workflow-asks.png`
      A move that asks for a root cause, a resolution and a comment before items go to Done
- [x] `settings-workflow-status.png`
      A status selected on the map: the moves out and in, and the fields required while an item is there
- [x] `settings-workflow-lock.png`
      The Done status selected: its lock is on, and what can be left open
- [x] `settings-workflow-try.png`
      Try it: a pretend item in To do, the moves a member is offered, and what happened so far
- [x] `settings-workflow-mapping.png`
      Publishing a version without a status: what changes, and where its items go

## Workflow schemes

- [ ] `settings-workflow-schemes.png`
      Planner configuration → Workflow schemes: each scheme's default workflow and its work types

## Security levels

- [ ] `security-levels-scheme.png`
      Planner configuration → Security levels with a scheme, its default level and two levels with their members

## Work items

- [x] `item-sheet.png`
      A work item open in a panel over a Kanban board
- [x] `item-field-line.png`
      Story points typed in their own row, with a tick to save and a cross to cancel
- [x] `item-field-labels.png`
      The labels of an item open on top of the page: the chosen labels, labels in use in the space to tick, and Done
- [x] `item-field-checklist.png`
      A Definition of Done checklist open for editing: lines with a box to tick, and a line to add another
- [x] `item-field-phone.png`
      Labels open from the bottom of the screen on a phone
- [x] `work-items-date-picker.png`
      The calendar open on an item's due date: a box to type a date, quick picks, the month with the sprint's days shaded, and Clear
- [x] `item-page.png`
      A work item on its own page: the work type, parent and first fields above the description, child items below it, the other fields and time at the side
- [x] `item-page-tree.png`
      The tree on a work item's page: two parents, the items beside this one and its child items, each with its icon, summary and status, and a box to find one
- [x] `item-page-status.png`
      The status menu on a work item's page: each move with the status it leads to, and a box to find one
- [x] `item-page-workflow.png`
      The workflow of a story over its page: where the item is, the moves its reader can make now in blue, and what the selected move asks for
- [x] `item-page-children.png`
      Child items on a work item's page: each with its key as a link, its work type, summary, status and assignee
- [x] `item-page-changes.png`
      Activity on a work item's page: a comment as a card, status moves in their colours, a new assignee, a changed priority and a description compared word by word
- [x] `item-page-phone.png`
      A work item's page on a phone: the status, the work type, parent and first fields, then the description, in one column
- [x] `item-create.png`
      New work item: the summary, the description with its editor, and the fields in two columns, with the people to choose as Assignee open
- [x] `item-create-more.png`
      Every field of the work type in the form after Show more fields, grouped in the layout's sections
- [x] `item-create-required.png`
      Two required fields marked in red after Create, and how many there are to fill in beside the button
- [x] `item-create-phone.png`
      New work item on a phone: components open from the bottom of the screen
- [x] `item-move-asks.png`
      Moving an item to Done: a required root cause and resolution, and an optional comment
- [x] `item-locked.png`
      A finished item: Locked beside its status, and Reopen to edit it again

## Link types

- [x] `settings-link-types.png`
      The Link types page: dependencies, other links and the Wiki address
- [x] `deps-link-type-default-timing.png`
      The edit dialog of a dependency, with which item waits and the default timing

## Configuration health

- [ ] `settings-configuration-health.png`
      Integrity checks with recent runs, and the largest spaces and layouts against their limits

## Boards & backlog

- [x] `boards-list.png`
      The boards list with a Scrum and a Kanban board
- [ ] `space-default-board.png`
      A Scrum space's Sprint tab showing its default board
- [x] `boards-menu.png`
      The board menu, with a search across spaces, Create board and All boards
- [ ] `boards-board.png`
      A Kanban board with WIP limits, a quick filter and swimlanes
- [ ] `boards-move-dialog.png`
      The Move dialog
- [ ] `boards-backlog.png`
      A Scrum backlog with a team estimation round

## Sprint board

- [x] `sprint-board.png`
      The Sprint board: the header with the sprint picker, the summary line, the filter bar and cards in lanes by feature
- [ ] `sprint-board-picker.png`
      The Sprint picker open, with the running sprint, a sprint not started and All work on this board
- [x] `sprint-board-details.png`
      Board details: load per person, scope changes since the start, and limits, idle work and burndown
- [ ] `sprint-board-lanes.png`
      The Lanes switch open, and lanes by feature with the No feature lane at the bottom
- [x] `sprint-board-move-undo.png`
      A card just moved, with the message that says where it went and Undo
- [x] `board-card-menu.png`
      A card's menu on the Sprint board, open on Move to sprint

## Kanban board

- [x] `kanban-board.png`
      The Kanban board in lanes by class of service, with the Expedite lane and its policy on top
- [ ] `kanban-board-details.png`
      Board details of a Kanban board: cycle time by class of service, oldest work in progress, and limits and flow
- [ ] `kanban-board-card-age.png`
      Three cards: one within its target, one near it in amber and one past it in red
- [ ] `kanban-board-split-column.png`
      A split column with its Doing and Finished, ready to pull halves, its limit and its policies

## Program board

- [x] `program-board.png`
      The program board: iterations as columns, a row per team with planned points, and cards with their dependencies
- [ ] `program-board-objectives.png`
      The program board with rows by objective
- [ ] `program-board-confirm-dependency.png`
      The Confirm the dependency dialog, with Promised for (optional)
- [ ] `program-board-plan-dialog.png`
      The Plan dialog with the iteration picker and Where its stories put it
- [ ] `program-board-settings.png`
      Board settings of a program board: Rows and iterations, Dependencies, Cards and Suggestions

## Board settings

- [x] `board-settings-general.png`
      Board settings, General
- [ ] `board-settings-columns.png`
      Board settings, Columns and limits: a row per column with its statuses and limit, and one column's More settings open
- [ ] `board-settings-swimlanes.png`
      Board settings, Swimlanes: Group rows by, query lanes and classes of service
- [ ] `board-settings-cards.png`
      Board settings, Cards: always on cards, the optional fields with Show and Label, shown only when true, density and done work
- [ ] `board-settings-filters.png`
      Board settings, Filters: the preset quick filters as switches, your own filters and Build a filter
- [ ] `board-settings-ageing.png`
      Board settings, Ageing, scope and suggestions
- [ ] `board-settings-estimation.png`
      Board settings, Estimation
- [ ] `board-settings-permissions.png`
      Board settings, Permissions: the owner, Private or Shared, the share list and what each permission allows

## Blocking work

- [ ] `board-card-blocked.png`
      A blocked card on a board with its reason, who it waits on, the promised date and the days it has been blocked
- [ ] `board-block-dialog.png`
      The Block dialog with Reason, Waiting on and Promised by

## Planner suggestions

- [ ] `board-suggestions.png`
      Planner suggestions in a board's Details panel, each with its reason, its proposal, Accept and Dismiss

## Stand-ups

- [ ] `standup-home.png`
      The stand-up page: start for everyone, today's written check-in and what is still open from before
- [ ] `standup-live.png`
      A live stand-up: today's order on the left, one person's cards with problems first, and the notes of this turn
- [ ] `standup-wrap-up.png`
      The wrap-up: changes to items with a switch each, follow-ups and the summary
- [ ] `standup-turn.png`
      A turn: one person's cards under Problems first and Other work, with the counts and the timer
- [ ] `standup-check-in.png`
      A written check-in: your three answers, started from your items, and who answered so far

## Sprints

- [x] `sprints-plan.png`
      The Plan tab with the running sprint, its load per person and its items, and the next sprint
- [x] `plan-row-menu.png`
      A row's menu on the Plan tab
- [x] `sprints-plan-view-options.png`
      The Plan tab's View options with swimlanes by assignee
- [x] `sprints-plan-scrumban.png`
      The Plan tab of a Scrumban space with its running planning sprint, the next one and the backlog
- [ ] `sprints-start.png`
      The Start sprint dialog
- [ ] `sprints-complete.png`
      The Complete sprint dialog

## Releases & components

- [x] `releases-list.png`
      A space's Releases page with its upcoming releases, their dates and progress
- [x] `releases-release-dialog.png`
      Releasing a version with open items
- [x] `releases-page.png`
      A release's page with its progress, its items, the components they belong to and its notes
- [x] `releases-components.png`
      The Components tab, choosing who leads a component
- [x] `releases-component-new-item.png`
      New work item with the component Search picked and its lead filled in as Assignee

## Insights & reports

- [x] `insights-tab.png`
      The Insights tab: the overview, with one answer for each question
- [x] `insights-sprint.png`
      Sprint progress: what is left against an even pace, with the figures and the open items
- [x] `insights-blocked-time.png`
      Blocked time: days lost each week, what was waited for, and the longest blocks
- [x] `insights-cumulative-flow.png`
      Cumulative flow over 3 months
- [x] `insights-cycle-time.png`
      Cycle time: each finished item as a dot, with the 50% and 85% lines
- [x] `insights-where-work-waits.png`
      Where work waits: the days in each status, waiting marked apart from work
- [x] `insights-work-mix.png`
      Work mix: finished items each week, by kind of work
- [x] `insights-will-it-ship.png`
      Will it ship on time: a release's progress, and the dates it is likely to be done by
- [x] `insights-team-load.png`
      Team load: each person's open work, with a mark at the time they have
- [x] `insights-people-agents.png`
      People and AI agents: finished items each week by who did them, with hours, tokens and cost

## Dashboards

- [x] `dashboards-view.png`
      A team dashboard: figures of the sprint, a burndown, work by status and by person, capacity, velocity and what was finished each week
- [x] `dashboards-my-overview.png`
      My overview: figures and lists of your own work, then the work in your spaces
- [x] `dashboards-new.png`
      Create dashboard, with an empty dashboard and five templates
- [x] `dashboards-edit.png`
      Editing a dashboard, with the list of gadgets to add
- [x] `dashboards-gadget-settings.png`
      A chart's settings: its shape, items, fields and measure
- [x] `dashboards-sharing.png`
      Sharing a dashboard with two spaces
- [x] `dashboards-send.png`
      Sending a dashboard by email every Monday at 8:00
- [x] `dashboards-wallboard.png`
      A wallboard showing the first of two dashboards on a large screen

## Charts and filters

- [x] `dashboards-filtered.png`
      One person picked in Work by person: the other gadgets show their items only
- [x] `dashboards-items.png`
      The items behind the part that was clicked
- [x] `dashboards-three-fields.png`
      Three fields in one chart: assignee by stage with priority in each cell, and points by component as bubbles
- [x] `dashboards-filter-setup.png`
      Setting up a dashboard's filter menus and quick filters

## Dashboard limits

- [ ] `settings-planner-dashboards.png`
      Planner configuration → Dashboard limits

## Search & saved filters

- [x] `all-work-items.png`
      All work items in Query mode: results with work type icons and two custom fields as columns, Columns, Export and Save search
- [ ] `search-query-problem.png`
      A query with an unknown field, the problem shown under the editor
- [x] `search-columns.png`
      The Columns panel with the shown columns in order, two custom fields among them, and the fields to add
- [x] `search-export.png`
      The Export dialog for more than 10,000 rows: every result or the selected rows, the columns in order, and Prepare ZIP
- [x] `search-my-exports.png`
      My exports with two ZIP files ready to download and until when
- [x] `search-save-dialog.png`
      The Save search dialog with sharing
- [x] `search-saved-filters.png`
      The Saved filters tab: filters with their star, name, owner, who can open them and when they changed
- [ ] `search-filter-details.png`
      Used by, Filter needs attention and the earlier versions
- [ ] `search-subscribe.png`
      The Subscribe dialog
- [x] `search-selection-bar.png`
      Five ticked results and the bar with Status, Assignee, Priority, Sprint, Edit fields and More
- [x] `search-bulk-status.png`
      Change status for five items: the statuses of their workflow, each with how many items can move there
- [x] `search-bulk-edit.png`
      Edit fields for five items: a severity set, an environment added and the due date moved by five days
- [x] `search-bulk-check.png`
      Check the change: how many items change, each field with its count, and what stays as it is
- [x] `search-bulk-change.png`
      The report of a finished bulk change, with Undo and until when

## Table view

- [x] `table-view-board.png`
      The Plan tab as a table: rows grouped by person, each group with its count, how much is done and its points
- [x] `table-view-load-more.png`
      The bar under a long table: Load 50 more, with 100 of 150 items loaded
- [x] `table-view-options.png`
      View options: the columns to show, the parent switch, Save as a view and Export CSV
- [x] `table-view-edit.png`
      The Status cell of an item open, with the step its workflow allows
- [x] `table-view-bulk.png`
      Three ticked rows and the bar with what can be changed for all of them

## Item templates & recurring items

- [ ] `item-templates-menu.png`
      New from template in the table view

## Timeline

- [x] `timeline-main.png`
      The Timeline tab: the timeline's name as a list of the space's timelines with the plan's health and last update and the plans beside it, Share and settings, the view line, the row list with status, assignee and end date, and bars coloured by status on the weeks axis
- [x] `timeline-status.png`
      The status updates open beside the timeline: the button with the health beside the timeline's name, Post update, and the earlier updates with their text and author
- [x] `boards-create-planning.png`
      The Create board dialog with Planning selected
- [ ] `planning-board-dates-dialog.png`
      The dates dialog of a row
- [x] `timeline-move-children.png`
      Moving an item with children: the question lists the children that would move with it, each with its dates now and after
- [ ] `planning-board-dependency.png`
      Dragging a dependency from one bar to another, and the type picker
- [x] `timeline-phone.png`
      The Timeline on a phone: the work by month with small bars, a row opened to show its other fields, and a what-if plan
- [x] `timeline-layers.png`
      The view line with the Layers menu open: dependency lines, Show done, the parts of the drawing and the baseline to compare with
- [x] `timeline-columns-picker.png`
      The Columns box: on the left the built-in and custom fields to tick, each with its kind, on the right the chosen ones in order with buttons to move and remove them
- [x] `timeline-columns.png`
      Eight columns beside the drawing, scrolled sideways: the names stay in place, a button counts the column still out of view, and the row under the pointer is lit across the whole timeline
- [x] `timeline-without-dates.png`
      The Without dates panel beside the timeline, with Set dates on each item
- [x] `timeline-blank.png`
      A timeline none of whose items has dates, with the two ways on
- [x] `timeline-worked.png`
      Outlined bars for items without planned dates, drawn from their history
- [x] `timeline-baseline.png`
      A baseline shown: thin grey bars under the bars mark where each item was when the baseline was saved
- [x] `timeline-baselines.png`
      The Baselines dialog with two saved baselines
- [x] `timeline-markers.png`
      The Markers dialog with two markers
- [x] `timeline-longest-chain.png`
      The longest chain to an item, listed above the drawing with its spare days
- [x] `timeline-capacity.png`
      The capacity strip under the drawing: each sprint with what is planned of what it can hold, one of them over
- [x] `timeline-what-if.png`
      A what-if plan open: the dark line that says nothing changes yet, moved bars with a dashed edge and the days they moved, hatched bars where the live plan has them, and What changes beside the timeline
- [x] `timeline-what-if-item.png`
      The dialog of a row inside a what-if plan: dates, then Assignee, Sprint and Releases, and the note that only the plan changes
- [x] `timeline-what-if-changes.png`
      The changes of a plan: three items with their dates on the live plan and in the plan, one of them changed on the live plan meanwhile and not ticked
- [x] `timeline-what-if-compare.png`
      Compare plans: the live plan and a what-if plan side by side, each release, the work in it, sprints over capacity, people with too much and dependencies in words, and the items whose dates differ drawn below
- [x] `timeline-schedule.png`
      The Schedule for me dialog: what to place, the six things Planner works from as switches, and the first day, length and name
- [x] `timeline-ask-kee.png`
      The What if box under the plan tabs, with a question typed and the Ask Kee button
- [x] `timeline-several-rows.png`
      Two rows ticked, with the line that moves them by a number of days or sets their dates
- [x] `timeline-saved-views.png`
      The Saved views dialog: two views, one marked Shared, and the box to save the view on screen under a name
- [x] `planning-board-settings.png`
      The Timeline settings dialog: its sections, the spaces, the date fields of a bar and the three fallbacks
- [x] `timeline-space-fields.png`
      Timeline settings of a timeline over two spaces: one space draws its bars between its own two date fields

## Dependencies

- [ ] `deps-line-legend.png`
      The legend of dependency lines: each state with its colour, dash and mark

## Links on an item

- [x] `deps-links-section.png`
      The Links section: an item this one waits for that is at risk, one that needs it, a related item and a web link
- [ ] `deps-dependency-dialog.png`
      The dependency dialog: the relation, the item picker, the four timing sentences, lead or lag, Warn only or Push dates, and the note
- [x] `deps-create-waits-for.png`
      New work item with the Waits for row

## Timeline lines

- [ ] `deps-timeline-lines.png`
      A planning board with dependency lines: a red line in conflict, an amber dashed one at risk, faint healthy lines and a stub to another space
- [ ] `deps-timeline-popover.png`
      The line popover: the dependency in words, its health and reasons, Go to, Edit, Confirm and Remove
- [ ] `deps-timeline-drag-link.png`
      Dragging from a bar's end dot onto the first half of another bar, with Drop here: … under the board
- [ ] `deps-timeline-push.png`
      Move what waits for PAY-12 too?, with the items that would move and one that stays
- [ ] `deps-timeline-focus.png`
      Focus mode: only the rows of one chain, with the strip and Show all rows
- [ ] `deps-timeline-line-settings.png`
      Timeline settings: the Dependency lines section

## Dependency board

- [ ] `deps-board-list.png`
      A space's Dependencies tab: the summary line, the views and the List
- [ ] `deps-board-matrix.png`
      The Matrix by team, with a cell off track
- [ ] `deps-board-grid.png`
      The Grid: teams by sprint with strings between the cards and one chain lit
- [ ] `deps-board-graph.png`
      The Graph with the longest chain marked and a loop warning
- [ ] `deps-board-analytics.png`
      Analytics: open dependencies by health, the four figures and the team heatmap

## Program board strings

- [ ] `deps-program-strings.png`
      The new program board with strings between cards, one chain lit and the legend
- [ ] `deps-program-strings-setting.png`
      Board settings of a program board: Dependency strings the board opens with

## Agreement between teams

- [ ] `deps-needs-answer.png`
      The List filtered on Needs your answer, with Confirm and Decline in What you can do
- [x] `deps-agreement-setting.png`
      Planner configuration → Link types: Ask the other team to confirm

## Outside parties

- [ ] `deps-outside-section.png`
      Outside the planner in the Links section: a record with its health, days, contact and Mark delivered
- [ ] `deps-outside-dialog.png`
      The dialog: Who is waited on, What for, Needed by, Promised for, State, Contact there and Where it is tracked

## Sync mode and impediments

- [ ] `deps-sync-mode.png`
      Sync mode: the preset, the timer, Since, the agenda with counts and the Broken now group
- [ ] `deps-impediments.png`
      The Impediments view with the escalation filter and an escalation select on a row
- [ ] `deps-raise-risk.png`
      Raise a risk: What could go wrong, tied to the dependency

## Dependencies in automation

- [ ] `deps-automation-trigger.png`
      The automation builder with Dependency health changed and its filters

## Kee and dependencies

- [ ] `deps-kee-explain.png`
      Ask Kee explaining why a dependency is in conflict, with the smallest move that clears it

## Ceremonies

- [x] `ceremonies-menu.png`
      The Ceremonies menu in a Sprint board's header
- [ ] `ceremonies-review.png`
      The sprint review page with feedback
- [ ] `ceremonies-refinement.png`
      Refinement: backlog items with their readiness checks and the Split dialog
- [ ] `ceremonies-story-map.png`
      A story map with activities, steps and stories sliced by release
- [ ] `ceremonies-retro.png`
      A retrospective with columns, grouped cards, votes and action items

## Calendar

- [x] `calendar-month.png`
      My calendar in month view: the layers under Plan, Team and Dates, Wiki calendars under From the Wiki, and sprints, a planning cycle, a release, a standup and a due date on the grid
- [ ] `calendar-event.png`
      The event dialog with the kind picker open
- [ ] `calendar-wiki-events.png`
      My calendar with Wiki events under From the Wiki, each with the Wiki mark
- [ ] `calendar-feeds.png`
      Calendar settings → Subscribe: feed addresses with New address and Revoke

## Automation

- [x] `automation-space-settings.png`
      A space's Automations page, with the list of automations
- [ ] `automation-list.png`
      The Automations list: the On switch, name, last run and who each automation acts as, with New automation, Import and Export all
- [ ] `kee-automation-draft.png`
      A card in Ask Kee with a drafted automation: its trigger and steps, saved switched off, and Open the automation
- [ ] `automation-builder.png`
      The builder canvas: the trigger card, steps, a condition with two branches and a loop, with the side panel open on a step
- [ ] `automation-history.png`
      The builder's History tab: saved versions with who saved them, and Restore
- [ ] `automation-templates.png`
      The template gallery, grouped, with a description of each template
- [ ] `automation-run-log.png`
      Automation runs with the Automation, Result, Dates and Item filters and Download CSV
- [ ] `automation-run.png`
      One run on the canvas: steps marked done, failed and didn't run, with a failed step's details and Retry from the failed step
- [ ] `automation-settings.png`
      Planner configuration → Global automations
- [ ] `automation-global-list.png`
      Planner configuration → Global automations: the settings, then the Global automations list

## Kee in Planner

- [ ] `kee-panel-answer.png`
      The Ask Kee panel on an item, with an answer and its sources: two work items and a Wiki page
- [x] `kee-question-box.png`
      The Ask Kee panel on an item: three suggested questions, and the question box with the picture button, where Kee looks and the AI model
- [ ] `kee-stopped-answer.png`
      A stopped answer in Ask Kee: the question, the text Kee had written, the note Stopped and Try again
- [ ] `kee-alive-signs.png`
      The Ask Kee button and the panel's header while Kee writes an answer: Kee with the pen sign, and the steps under Kee is looking…
- [x] `kee-choose-space.png`
      The list under the question box: All spaces, the space of this page and other spaces, with a search field
- [x] `kee-add-image.png`
      Adding images: one of the item's images is chosen for the question, with the item's other image and From your device below
- [ ] `kee-earlier-chats.png`
      The Ask Kee panel showing Earlier chats: three chats with when each was last used, and the New chat button in the header
- [ ] `kee-proposal.png`
      A proposal card: a comment Kee proposes, with Apply and Discard
- [x] `item-description-kee.png`
      The editor of a description after a rewrite: Rewrite with Kee in the toolbar, and Back to my text below
- [ ] `kee-setup-card.png`
      A card for a workflow change: before and after, what it does, and Apply
- [ ] `kee-setup-settings.png`
      Planner configuration → Kee as administrator: four kinds of change with a box each, and what Kee never changes
- [ ] `settings-what-changes.png`
      What does this change? in the dialog of a status: the workflows, boards, filters and automations it reaches
- [ ] `kee-two-step-proposal.png`
      A two-step proposal: create a Wiki page, then connect it to the item; the second step stopped
- [ ] `kee-connect-card.png`
      The connect card for a linked Wiki in the Ask Kee panel
- [ ] `kee-words-to-pql.png`
      All work items with a sentence and the query Kee wrote from it
- [x] `kee-how-to-show-me.png`
      Ask Kee answering how to import a CSV: the steps, Show me, and the docs page the answer came from
- [ ] `kee-show-me-which-space.png`
      Show me started on the dashboard: the card asking Which space? with recent and starred spaces and a search
- [ ] `kee-show-me-go-to.png`
      Show me started away from the page: the card saying where the next steps lead, with the button Go to Space setup › Members, in the space PAY
- [x] `space-settings-kee.png`
      Space setup → Features: Let Kee read this space

## Choose a model for Kee

- [ ] `kee-models-add.png`
      Add a model: the context window, the maximum output tokens and the Calls tools switch

## AI apps

- [ ] `settings-planner-ai-apps.png`
      Planner configuration → AI apps: the switch, the address and what apps may do with each toolset
- [ ] `settings-planner-ai-apps-administer.png`
      The dialog that asks before AI apps may administer: how many tools, and what it means

## Kee studio

- [ ] `kee-studio-nav.png`
      The left navigation with Kee studio under Spaces, marked New
- [ ] `kee-studio-list.png`
      Kee studio: Kee agents as cards, a draft and a published one shared with a team, with New Kee agent, Import and the search box
- [ ] `kee-studio-empty.png`
      Kee studio with no Kee agents yet: the short explanation and New Kee agent
- [ ] `settings-ai-kee-studio.png`
      System and access → Kee → Features and access: the Kee studio feature switched on, and the three Kee agent permissions in the grid

## Build a Kee agent

- [ ] `kee-studio-builder.png`
      The builder: icon, name, what it is for, instructions, model, knowledge and what it may do on the left, and a test conversation under Try it on the right
- [ ] `kee-studio-knowledge.png`
      The knowledge search with one result of each kind: a space, a work item, a saved filter and a board
- [ ] `kee-studio-tools.png`
      What it may do: the Find and read actions ticked, and Propose changes with Comment on items and Move items between statuses marked Asks first
- [ ] `kee-studio-try.png`
      The Try it panel: a question, the Kee agent's answer with its sources and the steps it took, and the note Not saved, counts towards your limit
- [ ] `kee-studio-versions.png`
      Version history of a Kee agent: version 3 restored from version 1, version 2 with changed instructions and knowledge, version 1 first published, each with Restore
- [ ] `kee-studio-changed.png`
      The builder after someone else saved first: the note that your changes weren't saved, with Reload

## Share and manage Kee agents

- [ ] `kee-studio-share.png`
      Share a Kee agent: a team found by its name, the owner, a person who can edit, a space, Everyone in Agile Planner, and the note that sharing gives the agent, not your access

## Use a Kee agent

- [ ] `kee-agent-picker.png`
      The Ask Kee panel with the picker open: Kee with no Kee agent, a recently used Kee agent, and the Kee agents you can use
- [ ] `kee-agent-answer.png`
      An answer in Ask Kee marked Answered by Sprint helper, with two work items as its sources

## Wiki integration

- [ ] `settings-applications-links-standard.png`
      System and access → Applications on a Standard licence: Linked instances and Link an instance
- [ ] `settings-applications-links-not-proven.png`
      A linked instance marked Not proven, with Prove again
- [x] `settings-applications-links-credentials.png`
      New credentials for a linked installation
- [x] `settings-applications-links-access.png`
      Update access: the permissions a linked installation gets
- [ ] `planner-wiki-pages-panel.png`
      An item's Wiki pages section with a readable page, a restricted page and the address field
- [ ] `planner-wiki-create-page.png`
      The Create a Wiki page dialog
- [x] `planner-wiki-docs-empty.png`
      The Docs tab before a Wiki space is connected, with Get started
- [x] `planner-wiki-mapping.png`
      Choose Wiki spaces: the Wiki's spaces by category with their icons, the search, the Filter button and the chosen spaces below
- [x] `planner-wiki-docs-tab.png`
      The Docs tab: the list of Wiki pages and a page drawn as in the Wiki, with its outline and work items beside it
- [x] `planner-wiki-docs-changes.png`
      Show changes on a page that was changed in the Wiki: a changed table cell and an added step
- [x] `planner-wiki-items-from-page.png`
      The Create items from this page dialog
- [ ] `planner-wiki-publish.png`
      The Publish a page dialog
- [ ] `plan-sprint-whiteboard-menu.png`
      A sprint on the plan screen with its Whiteboard menu open: Open planning whiteboard and Start a retrospective whiteboard
- [ ] `planner-wiki-card-badge.png`
      A board card with its Wiki page count

## Import work

- [x] `import-new.png`
      Planner configuration → CSV and Jira import: Import from, Into space, and the file or Jira fields
- [ ] `import-report.png`
      The dry run report with mappings, people without an account and items not imported
- [ ] `import-hosts.png`
      Jira on your own network: the allowed hosts list
- [ ] `import-progress.png`
      An import running, with its progress and Cancel import
- [ ] `import-create-space.png`
      The create-space dialog with Import work into it

## Import from a CSV file

- [x] `import-choose-file.png`
      Space setup → Import a file: Into this space, the drop zone with its limits, Download a sample CSV for this space and Recent imports here
- [x] `import-review-table.png`
      The review table: the banner with Revalidate, the filters, Find in rows, Change values and Add a field, columns with their fields, and cells marked red and amber
- [x] `import-row-preview.png`
      Preview of a row in the item panel: its fields with a message on one, Not imported from this row, and Cancel and Update CSV
- [x] `import-change-values.png`
      Change values before creating: Replace values for Priority, each value in the file with its rows and what it becomes
- [x] `import-result.png`
      The result: items created, rows failed and created with a warning, and Rows that failed with Download failed rows as CSV and Fix them and try again

## SLAs and approvals

- [ ] `service-levels-time-in-status.png`
      An item's time in status, with the current status marked Now
- [ ] `service-levels-report.png`
      Service levels on the Insights tab: time in status and the SLA report
- [ ] `service-levels-sla-dialog.png`
      Adding an SLA: start, pause, stop, goal, warning and working hours
- [ ] `service-levels-item-sla.png`
      An item's SLA: breached, with the time over the goal
- [ ] `service-levels-rule-dialog.png`
      Adding an approval rule: transition, approvers, how many and what happens meanwhile
- [ ] `service-levels-approval.png`
      An approval request on an item, with the approvers' decisions and Approve and Decline

## Forms and requests

- [x] `forms-new.png`
      Choosing what a new form starts with
- [x] `forms-builder.png`
      The form editor: a question open in place, and the form's settings beside it
- [x] `forms-banner.png`
      The banner picker with the ready-made patterns
- [x] `forms-tab.png`
      A space's Forms tab: a public form, one that needs taking over and one that is off
- [x] `forms-fill-public.png`
      A public form with its banner
- [x] `my-requests.png`
      My requests: the open requests with their status and last change
- [x] `my-requests-empty.png`
      My requests before the first request
- [x] `forms-other-ways.png`
      The Forms page: the request portal and the email address
- [x] `portal.png`
      A space's request portal
- [ ] `settings-email-intake.png`
      Planner configuration → Email intake

## Goals and status updates

- [x] `goals-page.png`
      The Goals page: goals by time frame, with status, progress and the time that has passed
- [x] `goals-new.png`
      A new goal with its time frame and a key result
- [x] `goals-key-results.png`
      A goal: progress against the calendar, key results with a value being updated, updates and details
- [x] `goals-status-panel.png`
      Posting an update on a goal, with the earlier ones under it
- [x] `goals-status-settings.png`
      Status settings with the schedule (Pro)
- [ ] `dashboards-goal-gadgets.png`
      The Goal progress and Status updates gadgets

## Development tools

- [ ] `development-connections.png`
      Planner configuration → Git providers with two connections and their health
- [ ] `development-wizard.png`
      The Connect a provider dialog for GitHub
- [ ] `development-secret.png`
      The webhook address and secret, shown once
- [ ] `development-repositories.png`
      A connection's repositories, three chosen
- [x] `space-settings-repositories.png`
      Space setup → Repositories: three linked repositories, one of them not updating with the reason, above the rules that move items
- [x] `space-settings-repositories-link.png`
      The Link repositories dialog with a search field and one repository ticked
- [x] `item-development.png`
      The Development section of a work item: merged and live, with two pull requests and where each is live
- [x] `item-development-details.png`
      The Development details of a work item: a card for each pull request with its deployments, checks, review and commits
- [ ] `item-development-create-branch.png`
      The Create a branch dialog with the proposed name, the repository and the git command
- [ ] `item-development-create-pr.png`
      The Open a pull request dialog with the branch, title and description
- [x] `space-settings-development-rules.png`
      Move items as the code moves: seven rules, three of them on with the status each one moves items to
- [x] `space-settings-development-branches.png`
      Branches and commits: the name for new branches with an example, the branches work may start from, and commands in commit messages
- [x] `space-settings-development-checks.png`
      On pull requests: both checks with their switches, and how they look on GitHub
- [x] `item-development-rules-log.png`
      The Workflow rules log of an item: a rule done and one skipped with its reason
- [ ] `automation-development-group.png`
      The automation builder with the Development group's triggers open

## AI agents

- [ ] `agents-settings.png`
      Planner configuration → Agent policies: the agents, how to connect one, and the wake hosts
- [ ] `agents-space-tab.png`
      A space's Agents tab: its agents and the items they hold, with the time left on each lease
- [x] `agents-item-origin.png`
      Where it came from, on an item an agent created on its own
- [x] `agents-suggested-work.png`
      Suggested work on a space's Agents page, with Create item and Dismiss
- [x] `agents-space-setup.png`
      Space setup → AI agents: what agents may take and create in the space
- [ ] `agents-policy.png`
      An agent's policy, with the wake address below it
- [ ] `dashboards-agent-gadgets.png`
      A dashboard with the Agent spend and Review queue gadgets

## Plugins in a space

- [ ] `planner-space-plugins.png`
      Space setup → Space plugins with a plugin's points and their switches, and a configuration pack
- [ ] `planner-space-plugins-pack.png`
      The review of a configuration pack before it is applied

## Checklists

- [x] `checklists-item.png`
      A work item with its checklist below the fields: sections, people, due dates and required lines
- [x] `checklists-line-options.png`
      The options of a line: text, details, status, priority, person and due date
- [x] `checklists-markdown.png`
      The checklist as Markdown, with its preview
- [x] `checklists-plan.png`
      Plan with the checklist's progress on each work item
- [x] `checklists-my-work.png`
      My work → Checklists with overdue, today's and later lines
- [x] `checklists-default-templates.png`
      Planner configuration → Checklists with the default templates
- [x] `checklists-template.png`
      A template with its lines, work types and when it is added
- [x] `checklists-space-templates.png`
      Space setup → Checklists with the space's own templates and the ones from administration
- [x] `checklists-statuses.png`
      Statuses with one the space added
- [x] `checklists-rules.png`
      A rule that holds work items back from Done, and the other rules of the space

## Tests

- [x] `tests-library.png`
      The Tests tab with the library: folders on the left, tests with their version and last result
- [x] `tests-own-page.png`
      The Test section on a test's own page: its precondition, its steps, what it checks and its last results
- [x] `tests-own-round.png`
      A test round's own page: how far it is, the tests that need attention and its bugs
- [x] `tests-settings.png`
      Space setup → Tests with environments, results, causes and rules

## Writing tests

- [x] `tests-steps.png`
      A test with its steps, what it checks and its versions
- [x] `tests-preconditions.png`
      A test with two reusable preconditions, one with a newer version, and one for this test only
- [x] `tests-precondition-list.png`
      The list of preconditions with one opened: its text, its version and the tests that use it
- [x] `tests-kee.png`
      Four tests Kee drafted for a story. One is close to a test that is there and isn't ticked
- [x] `tests-versions.png`
      Two versions of a test side by side with what changed
- [x] `tests-import.png`
      Importing tests: what each column of the file holds
- [x] `tests-export.png`
      Exporting the scenarios of the library as feature files, with a look at the first one

## Running tests

- [x] `tests-plan.png`
      A plan with its suites and rounds
- [x] `tests-round.png`
      A round's board: testers in rows, results in columns
- [x] `tests-copy.png`
      Copying a round with only the tests that failed or were blocked
- [x] `tests-order.png`
      The tests of a round in their order, two of them waiting for another
- [x] `tests-run.png`
      The run window: the list of tests, the steps with their marks, and what the test is about
- [x] `tests-bug.png`
      A new bug from a failed step, filled in from the test

## Risks and conditions

- [x] `tests-set-risks.png`
      The settings for risks in Space setup → Tests
- [x] `tests-risk-rate.png`
      Rating a risk: how likely it is, and how much damage it does
- [x] `tests-risks.png`
      The risks of a plan, how far they are tested and which are still open
- [x] `tests-round-risk.png`
      A round's board with its tests by risk
- [x] `tests-risk-ahead.png`
      Going ahead with a risk that isn't tested, with the reason
- [x] `tests-conditions.png`
      A story's tests grouped by its conditions, one of three fulfilled
- [x] `tests-conditions-take.png`
      Taking conditions from the description of a story
- [x] `tests-coverage-conditions.png`
      Coverage counting conditions, with the risk of each story

## Plan sections and closing report

- [x] `tests-set-plan.png`
      The settings for plan sections and the closing report
- [x] `tests-plan-sections.png`
      The sections of a plan, with who does what and when
- [x] `tests-closing.png`
      A closing report with its figures, what went differently, the risks left and who approved it

## Results from build pipelines

- [x] `tests-automated.png`
      Builds with what passed and failed, and the round their results went to
- [x] `tests-unlinked.png`
      Tests of the code that aren't linked to a test yet
- [x] `tests-build.png`
      A build with what failed, and every test in it
- [x] `tests-code.png`
      A test of the code beside its build: why it failed, its last output and its last builds
- [x] `tests-automated-test.png`
      The page of an automated test: its code, what it checks and its last results

## Rounds for your code's tests

- [x] `tests-code-round.png`
      A run of the code's tests: how many failed, backend and frontend, and what needs people
- [x] `tests-code-cause.png`
      One error with the runs it was in, the tests that fail with it and where it started
- [x] `tests-code-areas.png`
      The folders of the code with their failures, the worst opened
- [x] `tests-code-mixed.png`
      A release's round with the tests by hand, the run of the code, the checks and the bugs of both
- [x] `tests-code-over.png`
      The report with the failures of each run, where tests fail most, the slowest tests and how long failures stay open
- [x] `tests-code-settings.png`
      The settings of rounds for the code: branches, messages and what happens to old rounds

## Tests: API and AI agents

- [x] `tests-agents.png`
      A round an AI agent works on: its cards say so, and two of its results wait for a person
- [x] `tests-agents-confirm.png`
      What an AI agent found, waiting for a person to confirm it or send it back

## Coverage and test reports

- [x] `tests-coverage.png`
      Coverage of stories on each environment, with one opened to its tests, results and bugs
- [x] `tests-overview.png`
      The Reports tab with its figures, charts and the list of all reports
- [x] `tests-report.png`
      A round report with its results, failures and bugs
- [x] `tests-release.png`
      The checks of a release with what is still open
- [x] `tests-pack.png`
      Making an audit pack of a round
- [x] `tests-templates.png`
      Report templates and the list of fields

## Tests settings for every space

- [x] `tests-admin-overview.png`
      The overview: tests, rounds and evidence of every space, which spaces may use Tests, and the last changes
- [x] `tests-admin-rules.png`
      The rules with who decides, and what a new space starts with
- [x] `tests-admin-limits.png`
      Limits with the most you can set, the highest use today and the exceptions
- [x] `tests-left-out.png`
      The run window: two files were left out, each with its reason
- [x] `tests-admin-storage.png`
      Storage: passed tests' evidence is to be kept for less long, and the page says what that deletes
- [x] `tests-admin-access.png`
      What AI agents, Kee and pipelines may do, which files count as evidence and when the weekly summary goes out

## Flow metrics & forecasts

- [x] `space-settings-features-flow-metrics.png`
      Space setup → Features: the Flow metrics switch
- [x] `flow-throughput.png`
      Throughput: items finished each week, with the average
- [x] `flow-aging.png`
      Aging work: items in progress by status and age, with the line of what is usual
- [ ] `flow-forecast.png`
      A forecast of when the board's open items will be done, with 50%, 85% and 95% dates
- [ ] `portfolio-epic-forecast-off.png`
      An epic's panel whose forecast needs flow metrics turned on
- [ ] `flow-gadgets.png`
      A dashboard with the Throughput, Forecast and DORA metrics gadgets

## Multi-team planning

- [x] `space-settings-multi-team.png`
      Space setup → Features with multi-team planning on and set to Program
- [ ] `multi-team-program-setup.png`
      The Program tab's Set up the program form
- [ ] `multi-team-program-tab.png`
      The Program tab: the program, the cycle picker, the cycle banner and the views, on the Program board
- [ ] `multi-team-program-kanban.png`
      The Program Kanban with Features and Technical work items by program stage, one stage over its WIP limit
- [ ] `multi-team-settings.png`
      The program's settings: planning cycles, cadence, teams and roles
- [ ] `multi-team-cycle-banner.png`
      The cycle banner with the confidence vote open and a vote of 2 asking for a reason
- [ ] `multi-team-program-board.png`
      The program board with two teams, a milestone and a late dependency
- [ ] `multi-team-objectives.png`
      Cycle objectives with planned and actual business value and the program's delivered vs planned
- [ ] `multi-team-insights.png`
      Cycle review with the delivered vs planned history and a problem-solving workshop

## Program groups

- [ ] `program-group-setup.png`
      The program group set-up form
- [ ] `program-group-backlog.png`
      The program group backlog: large features with how many of their features are done
- [ ] `program-group-board.png`
      The program group board with two programs, a supplier and a dependency planned too late
- [ ] `program-group-requirements.png`
      Requirements: a fixed compliance requirement with two linked items and its evidence count
- [ ] `item-compliance-evidence.png`
      An item's Requirements block: one requirement with evidence given, one needing evidence
- [ ] `program-group-traceability.png`
      Traceability from a requirement to features and stories, with stories passed
- [ ] `program-group-planning.png`
      Cycle planning with the program group objectives, the programs' plans and the agenda for before cycle planning
- [ ] `program-group-settings.png`
      Program group settings: people and roles, programs and suppliers

## Portfolios

- [ ] `portfolio-kanban.png`
      The portfolio Kanban with value stream budgets above six columns, and an epic's panel open
- [ ] `portfolio-epic-panel.png`
      An epic's panel with its expected outcome, priority score, decision, cost approval and forecast
- [ ] `portfolio-budgets.png`
      Budgets and limits: two value streams with spend, hours, AI cost and investment mix
- [ ] `portfolio-themes.png`
      Priorities and OKRs: a strategic priority with its goal's key results and aligned epics
- [ ] `portfolio-participatory-budgeting.png`
      A participatory budgeting session with a participant's allocation and what is left
- [ ] `portfolio-health-check.png`
      A health check with its radar of statements and the trend
- [ ] `portfolios-enterprise.png`
      The enterprise view with two portfolios and the enterprise strategic priorities

## Chat apps

- [ ] `chat-settings.png`
      Planner configuration → Chat apps with a Slack app, its request URL and health, and the channel subscriptions
- [ ] `chat-install.png`
      The Install a chat app dialog for Slack
- [ ] `chat-link.png`
      The Link your chat account page naming the Slack account, its member ID and the workspace with its ID before Link account
- [ ] `notifications-prefs-chat.png`
      Notification preferences with the Chat column and the Chat accounts list

## Two-step verification

- [x] `two-step-setup.png`
      Setting up an authenticator app: the QR code, the key to type by hand, and the first code
- [x] `login-two-step.png`
      The second step of signing in: the 6-digit code, or a recovery code instead
- [x] `two-step-recovery-codes.png`
      The ten recovery codes, shown once, with Copy, Download and Print
- [x] `profile-two-step-card.png`
      Two-step verification in the profile settings once it is on
- [x] `settings-security-two-step.png`
      Settings → Security → Two-step verification, with the number of people the change reaches
- [x] `users-two-step.png`
      Settings → Users with the Two-step badge

## Comments, files & watching

- [ ] `items-comments.png`
      An item's comments: a thread with a reply, reactions, an internal note badge and the comment box
- [x] `items-link-search.png`
      Typing [[ in a description: matching work items and Wiki pages
- [x] `items-link-details.png`
      Clicking a Wiki page in a description: its space, title and first words, and Open in Wiki
- [ ] `items-comment-audience.png`
      The Who can see it picker on a new comment, with a role and a group of the writer
- [ ] `items-attachments.png`
      An item's attachments with size, who added them, version and actions
- [x] `item-page-watchers.png`
      The watchers panel on a work item's page: your own switch, three watchers and a box to add someone
- [ ] `items-watch-vote.png`
      The Watch and vote buttons in an item's header

## Notifications

- [x] `notifications-preferences.png`
      Planner notification preferences: when emails arrive, and the kinds of change by In the app and Email
- [x] `notifications-email.png`
      A daily digest email: six changes on two work items, with who did what and the comments
- [x] `notifications-page.png`
      Notifications: the views, what happened and Warnings only on the left, and every notification with its actions

## Notification settings

- [x] `settings-notification-schemes.png`
      Planner configuration → Notifications, the Schemes tab with the change-by-recipient grid
- [x] `settings-email-timing.png`
      Planner configuration → Notifications, the Email timing tab: the wait, the kinds that don't wait, what people start with, and the example

## Attachment settings

- [ ] `settings-attachments.png`
      Planner configuration → Attachments: largest file and blocked extensions

## Time tracking

- [ ] `time-log-work.png`
      The Log work dialog with 1h 30m typed, the start time and the remaining-estimate choice
- [ ] `time-tab.png`
      A story's Time section: time spent against the estimate, the sums below it and the worklog list
- [x] `item-ai-spend.png`
      AI spend on a work item: $4.42, 62% of the 2M estimate used, the last three sessions, and what four child items spent
- [x] `item-ai-spend-details.png`
      Details of an item's AI spend: the total, tokens and cost for each model, the sessions, and the sum with child items
- [ ] `timesheet.png`
      The Timesheet page: a week of work items and days with totals
- [ ] `settings-time-tracking.png`
      Planner configuration → Time tracking with the time settings, the token scale and the price table
- [ ] `settings-time-tracking-tokens.png`
      Time tracking settings with the Track AI agent tokens switch

## Teams

- [x] `teams-directory.png`
      Teams → My teams: each team with its icon, leads, member count and your role; Checkout is an official team
- [x] `teams-create.png`
      The Create a team dialog with the icon gallery open
- [x] `teams-team-page.png`
      A team's page: its icon with the check mark, Edit team, goals, status and the official team conditions
- [x] `teams-goals.png`
      Attaching goals on a team's page
- [x] `official-teams.png`
      Planner configuration → Official teams: the conditions, their numbers and the days a team keeps the mark

## Search engine

- [ ] `space-settings-search-index.png`
      A space's search index status with the Rebuild button

## Orphaned content

- [ ] `settings-orphaned-content.png`
      The rules per kind, the content steward, and the dry run
- [ ] `settings-orphaned-content-report.png`
      The orphaned content report
