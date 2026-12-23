"""Agile Planner doc pages, gathered from the content_*.py modules.

Each feature page is kept in step with the code in the depotex repo
(apps/planner and the platform it builds on). When a feature is added or
changed there, update its page and add a line at the top of CHANGELOG, then
run `python3 planner/_build/build.py`.
"""
from engine import H, P, UL, TABLE, NOTE, STEPS
from content_spaces import SPACES
from content_config import CONFIG
from content_workflows import WORKFLOWS
from content_items import ITEMS
from content_reference import REFERENCE
from content_boards import BOARDS
from content_newboards import NEW_BOARDS
from content_collab import COLLAB
from content_time import TIME
from content_shell import SHELL
from content_planning import PLANNING
from content_dashboards import DASHBOARDS
from content_search import SEARCH_TAB, CLEANUP
from content_productivity import PRODUCTIVITY
from content_ai import AI
from content_studio import STUDIO
from content_wiki import WIKI
from content_timeline import TIMELINE
from content_dependencies import DEPENDENCIES
from content_automation import AUTOMATION
from content_ceremonies import CEREMONIES
from content_imports import IMPORTS
from content_slas import SLAS
from content_intake import INTAKE
from content_goals import GOALS
from content_devtools import DEVTOOLS
from content_agents import AGENTS
from content_plugins import PLUGINS
from content_safe import SAFE
from content_flow import FLOW
from content_chat import CHAT
from content_twostep import TWO_STEP

# Changes, newest first: (date, feature, one-sentence change). Only changes
# people using or running Agile Planner notice; nothing internal.
CHANGELOG = [
    ("2026-12-23", "Wiki integration", "**Dashboards** can be shown on the pages of a linked Wiki, all of one or chosen gadgets. See [Dashboards on Wiki pages](wiki-integration.html#dashboards-on-wiki-pages)."),
    ("2026-12-23", "Wiki integration", "**Dependencies** can be shown on the pages of a linked Wiki as a grid, a list or a matrix. See [Dependencies on Wiki pages](wiki-integration.html#dependencies-on-wiki-pages)."),
    ("2026-12-23", "Wiki integration", "**Goals** can be shown on the pages of a linked Wiki, with their health, progress and key results. See [Goals on Wiki pages](wiki-integration.html#goals-on-wiki-pages)."),
    ("2026-12-23", "Wiki integration", "**Forms** can be placed on the pages of a linked Wiki and sent from there. See [Forms on Wiki pages](wiki-integration.html#forms-on-wiki-pages)."),
    ("2026-12-23", "Wiki integration", "**Teams** can be mentioned and shown on the pages of a linked Wiki. A link made before needs **Update access**, and people connect their account once more. See [Teams on Wiki pages](wiki-integration.html#teams-on-wiki-pages)."),
    ("2026-12-23", "Wiki integration", "Lists on pages of a linked Wiki can follow your **saved filters** and show your own fields as columns, and a query written there can be saved as a filter here. See [Documents in the Wiki](wiki-integration.html)."),
    ("2026-12-23", "Search", "Fixed: a text search without an order could fail while a new item was still being indexed."),
    ("2026-12-23", "Wiki integration", "**Update access** gives a linked Wiki the permissions a newer version offers, without linking again, and features an update of the Wiki adds are picked up within a day or with **Test**. See [Documents in the Wiki](wiki-integration.html)."),
    ("2026-12-23", "Boards", "New look for the Plan tab and every board: names beside initials, readable counts, icons and tags in light and dark, and rows that line up. See [Sprint board](sprint-board.html) and [Sprints](sprints.html#the-plan-tab)."),
    ("2026-12-23", "Boards", "Changed: the classic boards are gone. Every board opens on the Sprint, Kanban or Program board, with its settings and cards as they were. See [What changed on boards](boards-whats-new.html)."),
    ("2026-12-23", "Boards", "New: right-click a card or a row on the Plan tab, the backlog and every board to move it to the top or bottom, to a column, a sprint or the backlog, and to set its release, person or priority, with **Undo**. See [A card's menu](sprint-board.html#a-card-s-menu)."),
    ("2026-12-23", "Releases", "New: **Releases** has its own page in the space's menu, with dates, progress, ordering, merging and **Add items**. See [Releases](releases.html)."),
    ("2026-12-23", "Work items", "New: **Fix versions** and **Affected versions** can be picked in the item's panel. See [Putting work in a release](releases.html#putting-work-in-a-release)."),
    ("2026-12-23", "Boards", "Fixed: other people's moves and edits show on an open board at once again; on installed servers they appeared only after a reload."),
    ("2026-12-23", "Teams", "New: teams have an **icon**, picked when you create the team and changed with **Edit team**. It shows wherever the team does, work items, backlogs and boards included. See [Team icons](teams.html#team-icons)."),
    ("2026-12-23", "Teams", "New: **official teams** show a check mark when they meet the conditions your administrators choose, and **goals** can be attached to a team. See [Official teams](teams.html#official-teams)."),
    ("2026-12-23", "Fields", "New field types: **Team from a list** and **Teams, searchable**. The built-in Team field can now be filled in on work items too. See [Team fields](fields.html#team-fields)."),
    ("2026-12-23", "Work types", "New: **Edit** on a work type opens its page, where you add, order and remove its fields. See [Edit a work type and its fields](work-types.html#edit-a-work-type-and-its-fields)."),
    ("2026-12-23", "Sign-in", "**Two-step verification**: sign in with your password and a 6-digit code from an authenticator app, with ten recovery codes. Turn it on under your profile's **Security**; administrators can require it for administrators or everyone, with a grace period, under **Settings → Security → Two-step verification**, and remove it for someone who lost their phone (new permission `users:reset_mfa`, or `--reset-mfa` on the server). On every license tier. See [Two-step verification](two-step-verification.html)."),
    ("2026-12-23", "Wiki integration", "**Test** on a linked installation now notices when the other side no longer accepts the credentials, also on links that act only as each person, and **Change credentials** replaces them without removing the link. See [Documents in the Wiki](wiki-integration.html#link-with-the-wiki)."),
    ("2026-12-23", "Wiki integration", "The linked Wiki's icon also shows in **Profile → Connected apps**."),
    ("2026-12-22", "Dashboards", "New look and a new way of working: dashboards have a filter bar, quick filters, views and named sections, and a click on a chart filters the whole page. Edit in one panel, with a live preview of every change and gadgets you drag in. See [Dashboards](dashboards.html)."),
    ("2026-12-22", "Dashboards", "New: the **Chart** and **Pivot table** gadgets show items by one, two or (Pro) three fields in nine shapes, with colour groups and measures of your own. See [Charts and filters](dashboard-filters.html)."),
    ("2026-12-22", "Dashboards", "New gadgets: Gauge, Trend, Timeline, Sprint capacity, Pull requests and deployments, Approvals waiting, Requests, Retrospective actions, Time logged, Automation runs, Cycle objectives and Portfolio budgets. See [Gadgets](dashboards.html#gadgets)."),
    ("2026-12-22", "Dashboards", "New: **My overview** is a full dashboard of your work and your spaces, ready on first sign-in, and new dashboards can start from five templates."),
    ("2026-12-22", "Dashboards", "New: send a dashboard to yourself by email on a schedule (Pro), download a gadget as CSV or an image, save a dashboard as a PDF, share by name instead of by number, and a dark, larger look for wallboards."),
    ("2026-12-22", "Dashboards", "Fixed: the Velocity gadget and the sprint picker of report gadgets include finished sprints; they only saw open ones."),
    ("2026-12-22", "Navigation", "New: **Pinned** in the left navigation, where each person keeps what they use: boards, dashboards, saved searches, teams, work items, pages of the linked Wiki, agents and any web address, in the order and groups they like. Goals, Dependencies and Kee studio (Enterprise) are pinned to start with. See [Pins](getting-around.html#pins)."),
    ("2026-12-22", "Navigation", "Changed: **Home** is gone. Agile Planner opens on **Dashboards**, first in the left navigation: your home dashboard, or **My overview** while you have none. **All work items** (it was the Search tab of My work) and **Teams** have entries of their own, and **Dependencies** (it was All dependencies) and **Goals** are pins. See [Getting around](getting-around.html)."),
    ("2026-12-22", "Wiki integration", "Added: while a Wiki is linked, the left navigation has a **Wiki** entry that opens it in a new tab, with the Wiki's own icon."),
    ("2026-12-22", "Branding", "Added: Agile Planner has its own icon, a mountain with a path up to a flag, on browser tabs, on a phone's home screen, and beside its name in the menu and on the sign-in page. A logo or favicon your organization sets still replaces it."),
    ("2026-12-22", "Work items", "Dates written as text, such as `2026-12-15` or `15 Dec 2026`, now open a calendar on a click in descriptions, long text fields and comments. See [Links and dates in text](collaboration.html#links-and-dates-in-text)."),
    ("2026-12-22", "Wiki integration", "Added: a linked Wiki shows its favicon under **System and access → Applications**, also while you make the link, and a favicon or name changed in the Wiki reaches Agile Planner within a day. See [Documents in the Wiki](wiki-integration.html)."),
    ("2026-12-22", "Work items", "Links to work items and Wiki pages in descriptions, long text fields and comments show the current title and open their details on a click; type **[[** to find one, and **//** to add a date or time. See [Links and dates in text](collaboration.html#links-and-dates-in-text)."),
    ("2026-12-22", "Boards", "Fixed: **Try the new board** now opens the new board in a space's Sprint and Flow pages too; it was saved, but the space kept showing the classic board. Boards already set to the new board open on it there. See [What changed on boards](boards-whats-new.html)."),
    ("2026-12-22", "Navigation", "Fixed: a board's own page, its backlog and its settings keep the menu of the board's space at the side. A board over several spaces has no space menu."),
    ("2026-12-22", "Navigation", "Changed: a space's tabs are now a menu at the side of the page, beside the main navigation, which folds to its icons. The space's settings are **Space setup**, opened from the bottom of that menu. **Settings** is now **Administration**, in two menus: **Planner configuration** (work types, fields, workflows and the rest of Agile Planner) and **System and access** (users, security, storage and the servers). Every page kept its address. See [Getting around](getting-around.html#inside-a-space)."),
    ("2026-12-22", "Navigation", "Changed: pages in the menus have clearer names, and no icon stands for two things: **Request portal** (was Forms and portal), **Import a file**, **Repositories** (was Development) and **Space plugins** in Space setup; **Git providers** (was Development), **CSV and Jira import**, **Dashboard limits**, **Agent policies** and **Global automations** in Planner configuration. See [Administration](getting-around.html#administration)."),
    ("2026-12-22", "Multi-team planning", "Changed: Agile Planner uses its own words for planning across teams. Teams work in a **program** with **planning cycles** and a **buffer sprint**, programs form a **program group**, and epics carry a **priority score**, an **expected outcome** and **limits** on budgets. API addresses, events, permissions, AI tools and saved settings have new names too; the old ones stop working. See [Multi-team planning](multi-team-planning.html)."),
    ("2026-12-22", "Multi-team planning", "Changed: programs and program groups work through six stages (**Ideas**, **Exploring**, **Ready**, **Building**, **Checking**, **Done**), and the portfolio's self-assessments are replaced by a **team health check** of six areas in plain statements; scores given before are removed. See [Portfolios](portfolios.html#team-health-checks)."),
    ("2026-12-22", "Boards", "Changed: estimating together in the backlog is called **Team estimation**, with the cards 0, 1, 2, 3, 5, 8, 13, 21, ? and a coffee break. See [Boards and backlog](boards.html#team-estimation)."),
    ("2026-12-22", "Flow metrics", "Changed: **Active time**, **Work mix** and **Delivered vs planned** are the new names of three flow metrics, on reports, gadgets and the flow strip. See [Flow metrics and forecasts](flow-metrics.html)."),
    ("2026-12-22", "Import", "Import work items from a CSV file from a space's own **Settings → Import**, with the new **Import work items** permission (the Admin role by default), into that space only. Every CSV import now opens a review table first: match columns to fields or add a field, see each row's errors and warnings, fix a row in its preview, change values in many rows, **Revalidate**, then create; rows that fail can be downloaded with the reason or fixed and tried again for 7 days. See [Import from a CSV file](csv-import.html)."),
    ("2026-12-22", "Import", "Changed: a CSV import takes at most 10,000 rows (it was 50,000); Jira imports are unchanged. A CSV import from **Settings → Planner → Import** goes through the review table instead of the dry run report. See [Import work](import.html)."),
    ("2026-12-22", "Kee", "Ask Kee how to import a CSV and it answers with the steps that fit what you may do, and **Show me** points at each control on the screen; Kee never runs an import. See [How-tos and Show me](kee.html#how-tos-and-show-me)."),
    ("2026-12-22", "Dates", "Every date opens the same calendar: type a date (`22 Dec`, `+3d`, `fri`), use Today, Tomorrow, End of sprint or Next Monday, or pick a day, with the sprint shaded. In the item panel, choose the date itself to change it; the day you pick is saved at once. See [Picking a date](work-items.html#picking-a-date)."),
    ("2026-12-22", "Work items", "The item panel and **New work item** arrange fields by the layout: up to 8 **key fields** first, then the layout's sections with counts (open or closed as you left them), long text, tables and checklists at full width and folded, a **With values / All / Empty** switch, and **Find a field** past 12 fields. Field layouts gain a **Key field** tick. See [Work items](work-items.html#opening-a-work-item)."),
    ("2026-12-22", "Kee", "Kee knows a space's automations: ask what they do, why one failed or didn't run, or how to build one (with **Show me**), and start one that is run by hand. Ask for something to happen by itself and Kee drafts the automation: **Apply** saves it switched off, and only you switch it on. AI apps get the reading tools as the new **Automations** toolset. See [Let Kee draft an automation](automation.html#let-kee-draft-an-automation)."),
    ("2026-12-21", "Spaces", "The 24 gallery images for spaces are redrawn as simple flat shapes in one colour each, so they stay sharp at small sizes such as the left nav. Spaces keep the image they had; only its drawing changed. See [Space image](spaces.html#space-image)."),
    ("2026-12-21", "Sign-in", "Fixed: password boxes in Microsoft Edge showed two eye buttons, ours and Edge's own; only ours is shown now."),
    ("2026-12-21", "Kee", "On a phone, **Ask Kee** is a round button floating over the page instead of a button in the crowded top bar; press and hold it, then drag, to move it, and it stays where you leave it. See [Kee in Agile Planner](kee.html)."),
    ("2026-12-21", "Phones", "Fixed on phones: **Create** and the help menu no longer run off the left of the screen, and **API tokens** in the menu opens your tokens instead of showing as coming soon."),
    ("2026-12-21", "Dependencies", "Dependencies have a timing (start after finish, start after start, finish after finish, finish after start), a lead or lag in working or calendar days, a note, and soft or hard; each link type has a **Default timing**. Every screen reads how a dependency stands by one rule: healthy, at risk, in conflict, not scheduled or done, never by colour alone. See [Dependencies](dependencies.html)."),
    ("2026-12-21", "Work items", "A **Links** tab on each work item lists what it waits for and what waits for it, with how each stands, and adds, edits, asks for, confirms and declines dependencies; New work item has a **Waits for** row. See [The Links tab](item-links.html)."),
    ("2026-12-21", "Planning boards", "Dependency lines on the timeline: a **Lines** control, chains that light up on hover, stubs for ends off screen, drag from either end of a bar to link with the timing chosen by where you drop, hard dependencies that offer to push dates with Undo, focus mode, a minimap, line settings per board and dependency columns in the CSV export. See [Dependency lines on the timeline](timeline-lines.html)."),
    ("2026-12-21", "Planning boards", "Changed: a row's dependency warning on the timeline now clears once the item it waits on is done, and two bars that take their days only from the same sprint are shown at risk instead of with a warning. The CSV export's `warnings` column keeps the earlier rule; three new columns give the dependencies, their worst health and the room left. See [Row warnings](timeline-lines.html#row-warnings)."),
    ("2026-12-21", "Planning boards", "Changed: a dependency line on the timeline opens a small panel on click, Enter or Space: the dependency in words, go to either item, the waiting item's other dependencies, Edit, and Remove (still behind its confirmation). Delete still goes straight to the confirmation. See [The line popover](timeline-lines.html#the-line-popover)."),
    ("2026-12-21", "Planning boards", "Changed: a dependency on an item you can't see is no longer left out silently: the timeline shows a lock with a count on the bar, and nothing else about the hidden item. See [Stubs](timeline-lines.html#stubs)."),
    ("2026-12-21", "Dependencies", "A **Dependencies** tab in each space, and a **Dependencies** page across spaces (Pro): a summary line, the **List** with filters and CSV export, the **Matrix** of teams or spaces, the **Grid** of teams by sprint or week with strings, the **Graph** with the longest chain and loops, and **Analytics** with a trend, a heatmap and two dashboard gadgets; Grid and Graph save as SVG. See [Dependency board](dependency-board.html)."),
    ("2026-12-21", "Program board", "Strings between dependent cards on the new program board, with a program setting for the strings the board opens with, and **Decline** beside **Confirm**. See [Strings on the program board](program-board-strings.html)."),
    ("2026-12-21", "Dependencies", "Agreement between teams: the side that waits asks, the side that gives confirms with a promised day or declines with a reason, **Needs your answer** on the dependency board, notifications to both sides, and a setting in **Settings → Link types**. See [Agreement between teams](dependency-agreement.html)."),
    ("2026-12-21", "Dependencies", "Record what an item waits for from a vendor or another company, with the day needed, the promise and its state, and a reminder three days before. See [Outside parties](outside-dependencies.html)."),
    ("2026-12-21", "Dependencies", "**Sync mode** for delivery syncs, product syncs and dailies (what broke, slipped, is new or not agreed since a point, with snapshots, notes, Present and a shareable link), **Impediments** with escalation and a CSV for the management review, risks tied to dependencies with risk response, and a warning in Start sprint. See [Sync mode and impediments](dependency-sync.html)."),
    ("2026-12-21", "Search", "Query functions for dependencies: `blockedBy`, `blocking`, `hasDependency`, `hasConflict`, `hasAtRisk`, `crossSpaceDependency`, `crossTeamDependency`, `externalDependency`, `unconfirmedDependency` and `dependencyHealth`; `linkedTo` and `childrenOf` answer in every search. See [Find dependencies in search](dependency-search.html)."),
    ("2026-12-21", "Automation", "Dependency triggers (health changed, asked for, confirmed, declined, promised date changed), steps that tell a dependency's owners or raise a risk, a condition, and two workflow rules: **Dependencies are confirmed** and **No dependency in conflict**. See [Dependencies in automation and workflows](dependency-automation.html)."),
    ("2026-12-21", "Kee", "Kee reads dependencies, explains why one is in conflict with the smallest fix, finds risky chains, proposes date moves that clear conflicts, turns meeting notes into dependencies and raises risks; boards can suggest moving a card whose dependency arrives too late. See [Kee and dependencies](dependency-kee.html)."),
    ("2026-12-20", "Kee", "Ask Kee writes its answers as it goes and shows each step, your question moves into the chat at once, answers are formatted with links to the items they name, and a stop button ends an answer. Kee also knows today's date in your time zone. See [Kee in Agile Planner](kee.html)."),
    ("2026-12-20", "Kee", "Fixed: a new item Kee proposed could fail on **Apply** when it named a work type the space doesn't have; an applied proposal could show **Apply** again after the panel was reopened on a phone; and the card to connect the linked Wiki could come back by itself."),
    ("2026-12-20", "Search", "**My work** lists your open items again: its search no longer fails with \"The query is not valid\". Work-type filters made with a board's filter builder or the search pickers now write `work_type = …`, which the query language accepts."),
    ("2026-12-20", "Kee", "Kee and connected AI apps can read a work type's fields with their options, cascading levels and table columns, so they can name and set the new field types, and Kee writes queries with the new search functions (children of, linked to, counts, who commented, sprint scope, saved filters)."),
    ("2026-12-20", "Fields", "More field types under **More types**: Yes / no, Rating, Progress, Email address, Phone number, Links, Work items, and Cascading select (several). Cascading selects go up to 5 levels deep, and tables gain money, link, work item, multi-select and formula columns, required columns and a totals row. See [Fields](fields.html#built-in-and-custom-fields)."),
    ("2026-12-20", "Fields", "Field layouts have **Rules** that show, hide or require a field depending on other fields of the work item; the server checks them too. See [Rules that show, hide or require a field](fields.html#rules-that-show-hide-or-require-a-field)."),
    ("2026-12-20", "Fields", "**Formula** fields can give a date, a duration or a text and read dates, text, options and yes/no fields, and **Roll-up** fields total a number over children, everything below or linked items (both Pro), each with a display format such as percent, money or a progress bar. See [Formulas and roll-ups](fields.html#formulas-and-roll-ups)."),
    ("2026-12-20", "Search", "Queries can compare two fields, follow the hierarchy and links from a query (`childrenOf`, `linkedTo`…), count comments, links, children and attachments, find by who commented or changed a field, use patterns and regular expressions, ask about sprint scope, and reuse a saved filter with `filter = \"name\"`. See [More you can ask in a query](search-and-filters.html#more-you-can-ask-in-a-query)."),
    ("2026-12-20", "Boards", "New screens for boards, switched on per board with **Try the new board**; every board stays on the classic board until then, and each person can go back: the [Sprint board](sprint-board.html) shows one sprint at a time with a summary line, lanes by feature or person and Undo on moves; the [Kanban board](kanban-board.html) shows each card's age against its service target and classes of service as lanes; the [Program board](program-board.html) writes dependencies in words with **Confirm** and has a baseline. See [What changed on boards](boards-whats-new.html)."),
    ("2026-12-20", "Boards", "Behaviour on the new boards: a Scrum board shows the running sprint (**All work on this board** shows everything); a Kanban card's age counts from when it was committed, not created; a program board dependency reads **Not confirmed.** until the giving team confirms it; on the board of a new Kanban space, Expedite may break column limits. See [What behaves differently](boards-whats-new.html#what-behaves-differently)."),
    ("2026-12-20", "Boards", "A new [board settings](board-settings.html) page in eight sections with a count of unsaved changes: card fields in your order, ready-made quick filters and a filter builder, the lanes and filters a board opens with, **Remember each person's filters**, a service target, and clearing Done every Monday."),
    ("2026-12-20", "Boards", "Block a card from a board with a reason, who it waits on and a promised date, kept in four new fields beside Flagged; a board can ask for a reason. See [Blocking work](blocking-work.html)."),
    ("2026-12-20", "Boards", "[Planner suggestions](planner-suggestions.html): a board can suggest one move when a column is over its limit, a person is over capacity or a dependency lands too late; nothing changes until someone accepts. Off until a board admin switches them on."),
    ("2026-12-20", "Ceremonies", "The [standup](standup.html) shows each person's work as the board's cards, problems first, marks what moved since the last working day, and ends on the sprint goal and the pace."),
    ("2026-12-20", "Boards", "Backlog and Plan tab rows show the same facts as the card on the board: owner, blocked with its reason, the dependency, added after the start and carried over."),
    ("2026-12-20", "Kee", "Ask Kee keeps your chats: **Earlier chats** in the panel lists them to continue or delete (kept 30 days after you last use one, visible only to you), and **New chat** starts over. See [Earlier chats and new chats](kee.html#earlier-chats-and-new-chats)."),
    ("2026-12-20", "Planning boards", "A parent's summary bar and date fallback on a planning board now cover every item below it (grandchildren and deeper), not only its children, on the screen and in the CSV export. See [Planning and dependency board](planning-board.html#bars-and-dates)."),
    ("2026-12-19", "Kee studio", "**Kee studio** (Pro): build Kee agents (Kee with instructions, the spaces, work items, saved filters and boards it starts from, and the actions it may take), try them, publish them with a version history, share them with people, groups, teams, a space or everyone, and pick one in Ask Kee. See [Kee studio](kee-studio.html)."),
    ("2026-12-19", "Calendar", "The calendar page is laid out like the Wiki's: the layer list on the left with **Find a layer or calendar**, layers grouped under Plan, Team and Dates, Wiki calendars by Wiki space, **Use in another calendar app**, and the grid in a framed panel with space around it. See [Calendars](calendar.html#views-and-layers)."),
    ("2026-12-19", "Planning", "The Plan tab, the work item panel, New work item and My work were redesigned: sprint cards with a load bar per person, View options with swimlanes, a person filter from the space header, folded empty fields and Find a field in the panel, a Fields menu and Ctrl+Enter in New work item, an overview with Needs you and your assigned items on My work, and a Total row in tables. See [The Plan tab](sprints.html#the-plan-tab) and [My work](getting-around.html#my-work)."),
    ("2026-12-18", "Automation", "Space automations moved into the space's settings (**Automation → Automations** and **Automation runs**) and got a canvas builder with conditions, branches and loops, a template gallery that outlines what to fill in, a run log with filters and CSV download, history with restore, and import and export; global automations use the same screens. See [Automation](automation.html)."),
    ("2026-12-18", "Calendar", "Calendars look and work like the Wiki's: a list of layers beside the grid, a glyph for each layer and event kind, a kind picker, and Month, Week with hours and Agenda. With the Wiki linked, My calendar and space calendars also show Wiki events, read only and marked as the Wiki's. See [Wiki events on your calendar](calendar.html#wiki-events-on-your-calendar)."),
    ("2026-12-18", "Wiki", "**Settings → Applications → Add application** offers **Wiki** (on Standard, **Link an instance** opens it directly), starting the link both ways and as each person; it no longer offers another Agile Planner. See [Link with the Wiki](wiki-integration.html#link-with-the-wiki)."),
    ("2026-12-15", "Spaces", "Each space has an image (one of 24 gallery images, initials in a colour, or an uploaded PNG, JPEG or WebP up to 2 MB), shown in the spaces list, the left navigation, the space's header and the browser tab; new spaces get a random gallery image. See [Space image](spaces.html#space-image)."),
    ("2026-12-15", "Spaces", "Space settings are grouped pages (General, People, Work setup, Intake, Connections, Kee, Danger zone), and **Details** holds the image, name, key, description, category, lead, visibility, time zone and language, with an **Unsaved changes** bar. On a phone, settings open on the list of pages. See [Space settings](spaces.html#space-setup)."),
    ("2026-12-15", "Spaces", "Space categories: one list for the installation in **Settings → Planner → Space categories**; each space is in one or none, and **All spaces** filters by category. See [Space categories](spaces.html#space-categories)."),
    ("2026-12-15", "Navigation", "The Spaces panel in the left navigation finds a space, lists your **Starred** spaces (up to 10) and your **Recent** ones, and has a menu per space with **Create item**, **Star space** and **Space settings**; **All spaces** has a Starred filter and a star per row. See [Getting around](getting-around.html#spaces-in-the-navigation)."),
    ("2026-12-15", "Spaces", "**Create space** also asks for a description and a category, and shows the space's image. See [Create a space](spaces.html#create-a-space)."),
    ("2026-12-15", "Spaces", "An archived space's details can no longer be changed until it is restored."),
    ("2026-12-14", "Development tools", "**Create branch** and **Create pull request** need your own provider account, matched on the connection, with push access to the repository; otherwise the dialog offers the git command."),
    ("2026-12-14", "Development tools", "Creating branches and pull requests from an item is no longer part of the Contributor role by default; Managers and Admins keep it."),
    ("2026-12-14", "Development tools", "Branches and pull requests created from Agile Planner start from the default branch or one of the space's **Other base branches**; any other base is refused."),
    ("2026-12-14", "Development tools", "Branch name templates refuse shell characters, and the git command quotes the branch name."),
    ("2026-12-14", "Development tools", "Status checks on public repositories show only the linked item keys."),
    ("2026-12-14", "Development tools", "Smart commits run only for commits the pusher wrote, and once per commit even when it reaches another branch."),
    ("2026-12-14", "Development tools", "A generic webhook's actor is never matched to a person: its rules run as the development account and its smart commits don't run."),
    ("2026-12-14", "Flow metrics", "Flow metrics are off in every space until a space admin turns them on under **Settings → Features**."),
    ("2026-12-14", "Flow metrics", "DORA metrics count deployments from a private repository only for people who can read it."),
    ("2026-12-14", "Chat apps", "The Teams app accepts messages only from Microsoft Teams."),
    ("2026-12-14", "Chat apps", "The link page shows the chat account's member ID and workspace, so you can check the account is yours."),
    ("2026-12-14", "Multi-team planning", "Aligning a cycle's sprints again after an interruption never creates a duplicate sprint."),
    ("2026-12-14", "Multi-team planning", "The Program tab (Enterprise): a setting per space, off unless the space was made from a multi-team template, and a **Program** tab with the program, planning cycles with aligned sprints, cycle objectives with business value and delivered vs planned, a confidence vote, the program board, risks and responses, program sync, the program demo and cycle review. See [multi-team planning and the Program tab](multi-team-planning.html)."),
    ("2026-12-14", "Multi-team planning", "Program groups (Enterprise): large features, the program group board, requirements with compliance evidence that an item needs before it can be done, traceability, and before and after cycle planning with the program group demo. See [program groups](program-groups.html)."),
    ("2026-12-14", "Multi-team planning", "Portfolios (Enterprise): a **Portfolio** tab with the portfolio Kanban of epics (go / no-go and cost approval), value stream budgets and limits, priorities and OKRs, the roadmap, portfolio sync, participatory budgeting, health checks (All levels) and the enterprise view. See [Portfolios](portfolios.html)."),
    ("2026-12-14", "Flow metrics", "For spaces that turn them on: throughput, cycle time scatter, aging work in progress and sprint health on the Insights tab, a flow strip on Kanban boards and flow gadgets; with Pro, Monte Carlo forecasts, active time and DORA metrics; with Enterprise, multi-team flow metrics. See [Flow metrics and forecasts](flow-metrics.html)."),
    ("2026-12-14", "Development tools", "Workflow rules that move items when branches, pull requests, builds and deployments happen, smart commits, status checks on pull requests and a development account, all off until a space turns them on; **Create branch** and **Create pull request** on an item's Development tab; and a Development group in automation (Pro). See [Development tools](development.html#development-workflow)."),
    ("2026-12-14", "Chat apps", "Slack and Microsoft Teams apps (Pro): people link their chat account, get notifications with actions, use `/planner` commands, preview item links, create items from messages and subscribe channels to changes. The link page names the chat account before you confirm. See [Chat apps](chat-apps.html)."),
    ("2026-12-13", "SLAs and approvals", "Agile Planner tracks how long items spend in each status; SLAs with working hours and breach alerts (Pro); and approval rules that make a transition wait for approvers, with requests listed on My work. See [SLAs and approvals](service-levels.html)."),
    ("2026-12-13", "Forms", "Spaces take requests through forms, listed on a Forms tab, with **My requests** for senders; with Pro also through public forms with a CAPTCHA, a request portal and email to a space, with replies to the sender by email. See [Forms and requests](forms.html)."),
    ("2026-12-13", "Goals", "Goals with key results and contributing work, and status updates with health for goals, Epics, plans, releases and teams, with stale warnings, two dashboard gadgets and, on Pro, scheduled requests for updates. See [Goals and status updates](goals.html)."),
    ("2026-12-13", "Development tools", "Connect GitHub, GitLab, Bitbucket, Azure DevOps, Gitea, Forgejo or any CI tool, and work items show their branches, commits, pull requests, builds and deployments on a Development tab. See [Development tools](development.html)."),
    ("2026-12-13", "AI agents", "AI agents can work in spaces (Pro): an agent queue with leases, policies with budgets that warn, signed wake requests, a space's Agents tab, agent reports on Insights and ten agent gadgets. See [AI agents](agents.html)."),
    ("2026-12-13", "Plugins", "Plugins can extend Agile Planner (Pro): tabs and settings pages in spaces, panels and tabs on items, board toolbar buttons, card badges, release panels, reports, field types, workflow rules, PQL functions and configuration packs, turned on per space under **Settings → Plugins**. See [Plugins in a space](plugins.html)."),
    ("2026-12-13", "Work items", "Opening an item in the side panel no longer makes the board ask the server for the card over and over."),
    ("2026-12-12", "Planning board", "A planning and dependency board on the space's **Timeline** tab: the hierarchy as a tree with bars on a time axis, date fallbacks, dependency arrows you draw by dragging, warnings, grouping, and CSV and PNG export. See [Planning board](planning-board.html)."),
    ("2026-12-12", "Ceremonies", "Scrum boards get a ceremonies bar: standup mode, sprint review with feedback, refinement with a Definition of Ready and story splitting, a user story map, and retrospectives with anonymous cards and votes. See [Ceremonies](ceremonies.html)."),
    ("2026-12-12", "Calendar", "Calendars for you (**My work → Calendar**), each space and each team, with layers, events, time off, reminders and feed addresses for other calendar apps, and a Calendar gadget. See [Calendars](calendar.html)."),
    ("2026-12-12", "Automation", "Automations (Pro): when something happens in a space, check conditions and act, with templates, a run log, automations run by hand, and global automations and Kee steps (50 a day per space) with Enterprise. See [Automation](automation.html)."),
    ("2026-12-12", "Kee", "Ask Kee (Pro): answers about your work with the items and Wiki pages it used, changes as proposals you apply, words to queries on the Search tab, and a Kee switch per space. See [Kee in Planner](kee.html)."),
    ("2026-12-12", "AI apps", "People can connect their own AI apps to Agile Planner (Pro, **Settings → Planner → AI apps**), reading and, where an administrator allows, changing work items as themselves. See [AI apps](ai-apps.html)."),
    ("2026-12-12", "Wiki", "Connect Wiki pages to work items, keep a space's documents in its **Docs** tab, make items from a page's tasks and publish reports to the Wiki, once Agile Planner is linked with the Wiki. See [Wiki integration](wiki-integration.html)."),
    ("2026-12-12", "Applications", "Links with Wiki and other Agile Planner installations work on Standard, so the Wiki integration needs no Pro on either side: the two installations prove to each other with their licences that they are ours, and again every night. Links with anything else, Depotex included, still need Pro. See [Wiki integration](wiki-integration.html#link-with-the-wiki)."),
    ("2026-12-12", "Import", "Import work into a space from a CSV file, Jira Cloud or Jira Data Center, with a dry run first. See [Import work](import.html)."),
    ("2026-12-06", "Navigation", "A new navigation: Agile Planner opens on **Home**, with **My work**, **Dashboards** and a **Spaces** list in the left navigation, Agile Planner's administration grouped under **Settings → Planner**, and a command palette (Ctrl K) on every page. See [Getting around](getting-around.html)."),
    ("2026-12-06", "Spaces", "Spaces open with tabs for the way they work (Plan, Sprint, Flow, Insights, Dashboards, Settings); tabs a space doesn't use are left out. See [Getting around](getting-around.html#inside-a-space)."),
    ("2026-12-06", "Spaces", "Each space chooses its features under **Settings → Features**: time tracking and security levels are on, AI token tracking, voting and internal notes are off until a space turns them on; a feature that is off is left out of the space's screens, search, export and queries, and its values are kept. See [Spaces](spaces.html#features)."),
    ("2026-12-06", "Spaces", "New spaces start from their template with a default board and its sprint settings, and the tab that shows it; space admins pick another default board in the space's settings. See [Spaces](spaces.html#choosing-a-template)."),
    ("2026-12-06", "Work items", "Work items open in a panel over the board or list you are on, at their own address, with fields changed in place, workflow steps, comments, history and time; **New item** creates one from a space, from a template if you like. See [Work items](work-items.html#opening-a-work-item)."),
    ("2026-12-06", "Sprints", "Plan sprints on the Plan tab with capacity and load per person, move items by drag and drop or keyboard, start and complete sprints, and follow the running one in the sprint strip. See [Sprints](sprints.html)."),
    ("2026-12-06", "Releases", "Releases with fix and affected versions, a release page with progress and known issues, and components with default assignees. See [Releases and components](releases.html)."),
    ("2026-12-06", "Insights", "A space's **Insights** tab: burndown, burnup, sprint report, velocity, cumulative flow and created vs resolved; Pro adds the control chart and workload. Burndown, burnup, velocity, cumulative flow and the control chart can be added to a dashboard. See [Insights and reports](insights.html)."),
    ("2026-12-06", "Dashboards", "Dashboards of 19 kinds of gadgets on a grid you arrange by dragging or with the keyboard, shared with spaces, groups, people, everyone or a public link, and wallboards that rotate dashboards on a screen. See [Dashboards and wallboards](dashboards.html)."),
    ("2026-12-06", "Dashboards", "Administrators set the gadget limits, refresh floors and data requests per person in **Settings → Planner → Dashboards**. See [Dashboard limits](dashboard-limits.html)."),
    ("2026-12-06", "Search", "A **Search** tab with pickers and PQL, saved filters shared with a space's members, versions, favourites and CSV export; Pro adds email subscriptions and bulk changes with Undo. See [Search and saved filters](search-and-filters.html)."),
    ("2026-12-06", "Administration", "**Settings → Planner → Orphaned content** decides what happens to saved filters, dashboards and boards whose owner left, after a dry run. See [Orphaned content](orphaned-content.html)."),
    ("2026-12-06", "Work items", "The Plan, Sprint and Flow tabs show their items as a table too, with editing in place and Undo, grouping, saved views and CSV export. See [Table view](table-view.html)."),
    ("2026-12-06", "Work items", "Item templates create an item with its children, and recurring series make items on a schedule (set up through the REST API for now). See [Item templates and recurring items](item-templates.html)."),
    ("2026-12-06", "Workflows", "Statuses show as a coloured dot and their name, and work types as outline icons; a work type's colour is no longer drawn."),
    ("2026-12-06", "Fields", "New installations start plain: the Default field layout has no AI token fields, and Security level is not on the create form (nor shown at all while a space's security scheme has no levels). An edited Default layout is kept. See [Fields](fields.html#the-default-layout)."),
    ("2026-12-06", "Time tracking", "A **Track AI agent tokens** switch in **Settings → Planner → Time tracking**, off by default: the token scale, AI prices, token fields and permissions, AI spend and token estimation on boards show only while it is on. See [Time tracking](time-tracking.html#track-ai-agent-tokens)."),
    ("2026-12-06", "Work items", "Each work item has its own page at `/items/{KEY}`, which alerts and emails link to. See [Work items](work-items.html#the-item-page)."),
    ("2026-12-06", "Navigation", "The server status page moved to **Settings → System status**."),
    ("2026-12-06", "Notifications", "The Default notification scheme tells only watchers about plain field changes (an edited Default scheme is kept), and the Chat column shows only once a chat app is set up. See [Notification schemes](notification-schemes.html)."),
    ("2026-12-06", "Configuration", "Create space, Add field, the permission grid and Add a gadget leave out templates, field types, permissions and gadgets your licence or installation doesn't offer, instead of showing them locked."),
    ("2026-12-06", "Boards", "Flow settings (column policies and checklists, split columns, the limit per person, classes of service) are on Kanban boards only. See [Boards and backlog](boards.html#column-policies-and-checklists)."),
    ("2026-12-06", "Collaboration", "Internal notes offer the roles and groups you belong to in a **Who can see it** picker, shown only to people who may add internal notes. See [Comments, files and watching](collaboration.html#internal-notes)."),
    ("2026-12-05", "Boards", "Scrum and Kanban boards with WIP limits that warn or stop moves, swimlanes, quick filters, column policies and checklists, classes of service, live updates and a keyboard path for every drag and drop; boards over several spaces need Pro. See [Boards and backlog](boards.html)."),
    ("2026-12-05", "Boards", "Backlogs with ranking, and team estimation in story points or in tokens for AI agents' work. See [Boards and backlog](boards.html#team-estimation)."),
    ("2026-12-05", "Collaboration", "Work items get comments with replies, reactions, mentions and internal notes, attachments with versions (photo location data removed on upload), watchers and votes. See [Comments, files and watching](collaboration.html)."),
    ("2026-12-05", "Notifications", "Notification schemes decide which changes tell whom per space; each person picks in-app or email per kind of change, with a daily digest option, and hears about work logged and items over their token budget. Nobody is told about an item they can't see. See [Notifications](notifications.html)."),
    ("2026-12-05", "Time tracking", "Log time and AI tokens on work items, with estimates that adjust as you log, sums over parent items, AI cost from a price table, over-budget warnings and a weekly timesheet (Pro). See [Time tracking](time-tracking.html)."),
    ("2026-12-05", "Teams", "Teams of people, groups, service accounts and AI agents, with leads, open or by-request joining and members-only visibility; search by team with `myTeams()` and `membersOfTeam()`. See [Teams](teams.html)."),
    ("2026-12-05", "Search", "Agile Planner searches with OpenSearch when a search engine is set up, falls back to Postgres while it is unreachable, re-indexes spaces on its own when the index drifts, and lets space administrators rebuild a space's index once a minute. Public readers search only the fields shown to them. See [Search engine](search.html)."),
    ("2026-12-04", "Spaces", "A **Schemes** section in space settings: each space picks its work type, workflow, field layout, security and permission scheme, with checks that its items still fit. See [Spaces](spaces.html#schemes)."),
    ("2026-12-04", "Fields", "Field layouts warn from 250 fields, the size Configuration health now uses too. See [Fields](fields.html#field-layouts-and-layout-schemes)."),
    ("2026-12-04", "Administration", "**Settings → Configuration health** shows the largest field layouts, spaces and families against Agile Planner's limits, recomputed hourly, and runs weekly integrity checks with a **Repair** button. See [Configuration health](configuration-health.html)."),
    ("2026-12-04", "Work items", "Links between work items, to Wiki pages and to web addresses, with link types you manage in **Settings → Link types**; deleting a type with links finishes in the background, and Wiki links need a linked Wiki. See [Link types](link-types.html)."),
    ("2026-12-04", "Work items", "One rank order across every space, and roll-ups of children's progress and story points on parent items. See [Work items](work-items.html#ranking)."),
    ("2026-12-04", "Work items", "Work items: create, edit with field-level merging of simultaneous edits, transition, move between spaces with their sub-tasks, trash with 30-day restore (refused when items below are in spaces where you can't delete), full change history, and a REST API for all of it. See [Work items](work-items.html)."),
    ("2026-12-04", "Security levels", "Work items can carry a security level that hides them from everyone outside the level; schemes, levels and members are managed in **Settings → Security levels**. See [Security levels](security-levels.html)."),
    ("2026-12-04", "Workflows", "Statuses with categories and purposes, workflows edited as a draft and published as versions, transitions with conditions, validators (type-checked CEL expressions among them) and post functions, status field rules, and workflow schemes that give each work type its workflow. Removing a status items are in asks where they go and moves them in the background. See [Workflows](workflows.html)."),
    ("2026-12-04", "Work types", "**Settings → Work types**: work types with icons and colours, five hierarchy levels with parent rules, work type schemes, and levels of your own on Pro. See [Work types and hierarchy](work-types.html)."),
    ("2026-12-04", "Fields", "Custom fields (text, numbers, dates, options, people, tables, checklists and more), with contexts per space and work type, field layouts and layout schemes, and a 30-day trash; formula fields with a Pro licence. See [Fields](fields.html)."),
    ("2026-12-04", "Spaces", "Spaces: create from templates, members with space roles, private, internal and public visibility, permission schemes with a grid editor, and **Who can do this?**. See [Spaces](spaces.html)."),
    ("2026-12-04", "Events", "Events for spaces, permission schemes, fields, work types, statuses, workflows, security levels, work items and link types, for policies, automation and plugins. See [Events](events.html)."),
]

INTRO = [
    NOTE("Agile Planner isn't released yet. Early adopters: [contact us for access](../support.html?tool=planner&type=access) to get the server and a licence."),
    P("Agile Planner is self-hosted planning for engineering teams. Teams plan work items in spaces, run them through workflows, and, as it grows, deliver them on Scrum and Kanban boards, up to plans that span several teams, programs and portfolios. It runs on a single server or as a cluster, on the same platform as [Depotex](../depotex/) and the [Wiki](../wiki/): the same sign-in, users and groups, settings, licences, policies, automation, plugins and audit log."),
    H("What it does today"),
    TABLE(["Capability", "What Agile Planner does"], [
        ["**Spaces**", "[Spaces](docs/spaces.html) with a key, members in space roles, private, internal or public visibility, and [permission schemes](docs/permission-schemes.html) you edit as a grid."],
        ["**Work items**", "[Work items](docs/work-items.html) with keys such as PAY-42: simultaneous edits merged field by field, transitions, links, one rank order, roll-ups on parents, moves between spaces, a 30-day trash and a full history."],
        ["**Everything is configuration**", "[Custom fields](docs/fields.html) with contexts and layouts, [work types and the hierarchy](docs/work-types.html), [statuses](docs/statuses.html), [workflows](docs/workflows.html) with rules and versions, and [workflow schemes](docs/workflow-schemes.html), all with names in several languages."],
        ["**Boards and sprints**", "[Scrum and Kanban boards](docs/boards.html) with WIP limits, swimlanes, live updates and a keyboard path for every move, on the [Sprint](docs/sprint-board.html), [Kanban](docs/kanban-board.html) and [Program](docs/program-board.html) boards, with a menu on every card; backlogs, team estimation, [sprints](docs/sprints.html) with capacity per person, and [releases and components](docs/releases.html)."],
        ["**Insights and dashboards**", "[Reports](docs/insights.html) from burndown to cumulative flow, exact after the fact, and [dashboards](docs/dashboards.html) of gadgets, shared or on a wallboard."],
        ["**Find and change work**", "[All work items](docs/search-and-filters.html) with saved, shared filters and bulk changes, a [table view](docs/table-view.html) with editing in place and Undo, and [item templates](docs/item-templates.html)."],
        ["**Working together**", "[Comments, files and watching](docs/collaboration.html), [notifications](docs/notifications.html) by scheme, [teams](docs/teams.html), and [time and AI token tracking](docs/time-tracking.html) with timesheets."],
        ["**Sensitive work stays private**", "[Security levels](docs/security-levels.html) hide items from everyone outside the level, in lists, search, reports and links."],
        ["**Dependencies**", "[Dependencies](docs/dependencies.html) with a timing, lag and agreement between teams, read the same way everywhere: lines on the [timeline](docs/timeline-lines.html), a [dependency board](docs/dependency-board.html) with a list, matrix, grid, graph and analytics, and [Sync mode](docs/dependency-sync.html) for sync meetings."],
        ["**Plans and ceremonies**", "A [planning board](docs/planning-board.html) with dependencies on the Timeline tab, [ceremonies](docs/ceremonies.html) from standup to retrospectives, and [calendars](docs/calendar.html) for people, spaces and teams."],
        ["**Automation and AI**", "[Automations](docs/automation.html) that act on a space's work, [Kee](docs/kee.html) to ask about it, [Kee studio](docs/kee-studio.html) to give Kee a job, people's own [AI apps](docs/ai-apps.html), and [AI agents](docs/agents.html) that take work from a queue."],
        ["**Service and requests**", "[Time in status, SLAs and approvals](docs/service-levels.html), and [forms](docs/forms.html), a request portal and email into a space."],
        ["**Goals**", "[Goals](docs/goals.html) with key results and contributing work, and status updates with health."],
        ["**Flow and forecasts**", "[Flow metrics](docs/flow-metrics.html) from throughput to aging work, on Kanban boards and in reports, and forecasts of when work will be done, for the spaces that turn them on."],
        ["**Multi-team planning**", "[Multi-team planning](docs/multi-team-planning.html) with programs and planning cycles, [program groups](docs/program-groups.html) and [portfolios](docs/portfolios.html), each turned on per space."],
        ["**Code, chat and plugins**", "[Development tools](docs/development.html) that show branches, pull requests, builds and deployments on items and can move them, [Slack and Teams apps](docs/chat-apps.html), and [plugins](docs/plugins.html) a space turns on."],
        ["**With the Wiki**", "[Wiki pages](docs/wiki-integration.html) on work items, a space's documents in its Docs tab, and items made from a page's tasks."],
        ["**Bring your work**", "[Imports](docs/import.html) from CSV, Jira Cloud and Jira Data Center. A CSV file is reviewed row by row before anything is created, also from a space's own settings."],
        ["**Kept healthy**", "[Configuration health](docs/configuration-health.html) against Agile Planner's limits, and weekly integrity checks with a repair button."],
        ["**Open to your tools**", "Every change raises an [event](docs/events.html) for policies, automation and plugins, and everything works through the [REST API](docs/rest-api.html)."],
    ]),
    H("Where to start"),
    UL([
        "[Getting started](docs/getting-started.html): set up permissions, create your first space and configure it.",
        "[Licence tiers](docs/licence-tiers.html): what needs Pro or Enterprise.",
        "[Changelog](docs/changelog.html): what's new.",
    ]),
    H("Trademarks"),
    P("Jira, Slack, Microsoft Teams, GitHub and other product names in these pages belong to their owners. They are named only to say what Agile Planner works with; their owners don't sponsor or endorse it."),
]

GETTING_STARTED = [
    ("getting-started", dict(
        label="Getting started", title="Getting started", icon="rocket",
        desc="Give people the Planner permissions, create a space and configure it",
        keywords=["getting started", "first steps", "setup", "permissions", "first space"],
        blocks=[
            P("Agile Planner is installed and licensed like the other products on the platform, and shares their users, groups, single sign-on and settings. Interface text is in English and German; each person picks a language in their profile."),
            NOTE("This is an early release: spaces, work items, boards, sprints, releases, reports, dashboards, search, teams, timesheets, planning boards, ceremonies, calendars, automations, Kee, the Wiki integration, SLAs and approvals, forms, goals, development tools, AI agents, plugins, flow metrics and forecasts, multi-team planning (Program, Program group, Portfolio and All levels), and the Slack and Teams apps are here. Some settings are made through the [REST API](rest-api.html) until their screens arrive; their pages say which."),
            H("First steps"),
            STEPS([
                "Give people the Planner permissions|In **System and access → Users → Roles**, give the roles that need them **Create Planner spaces**, **Manage Planner configuration** and **Manage Planner roles**. Super admins hold all three. See [Permissions](permissions.html#global-permissions).",
                "Look at the space roles and the default permission scheme|**Planner configuration → Space roles** and **Planner configuration → Permission schemes**. See [Space roles and permission schemes](permission-schemes.html).",
                "Shape the configuration|Add the [fields](fields.html) your teams need, [work types](work-types.html), [statuses](statuses.html) and [workflows](workflows.html). The built-in ones work out of the box.",
                "Create a space|In the **Spaces** panel, choose **View all spaces**, then **Create space**, and pick a template. The space opens with its default board. See [Spaces](spaces.html#create-a-space).",
                "Add members|In **Space setup**, under **People → Members and roles**, add people, service accounts and groups with a space role.",
                "Pick its schemes|In **Space setup**, under **How work runs → Schemes**, choose the work type, workflow, field layout, security and permission schemes it uses. See [Spaces](spaces.html#schemes).",
                "Turn on what it needs|Under **Features**, turn on AI token tracking, voting or internal notes if the space uses them; they are off until you do. See [Spaces](spaces.html#features).",
                "Protect sensitive work|If some items must stay private, set up [security levels](security-levels.html).",
            ]),
            H("Where things are"),
            TABLE(["Screen", "What it is for"], [
                ["**Dashboards**", "Where Agile Planner opens: your home dashboard, or **My overview**; **All dashboards** lists your dashboards and wallboards. See [Getting around](getting-around.html)"],
                ["**My work**", "What is assigned to you, your timesheet, calendar, the boards and your favourite saved searches"],
                ["**All work items**", "Search and filter every work item you can open. See [Search and saved filters](search-and-filters.html)"],
                ["**Teams**", "Your teams, and your organization's"],
                ["**Pinned**", "Your own pins: boards, wiki pages, agents, links. See [Pins](getting-around.html#pins)"],
                ["**Wiki**", "The linked Wiki, in a new tab. See [Wiki integration](wiki-integration.html)"],
                ["**Spaces**", "The Spaces panel in the left navigation: find a space, your starred and recent spaces; **View all spaces** lists every space you can see"],
                ["**Planner configuration → Space roles**, **Permission schemes**", "Who may do what in spaces"],
                ["**Planner configuration → Work types**", "Work types, the hierarchy and work type schemes"],
                ["**Planner configuration → Fields**", "Fields, contexts, field layouts, layout schemes and the field trash"],
                ["**Planner configuration → Security levels**", "Security schemes, levels and their members"],
                ["**Planner configuration → Statuses**, **Workflows**, **Workflow schemes**", "How work items move"],
                ["**Planner configuration → Link types**", "Kinds of links between items, and the linked Wiki"],
                ["**Planner configuration → Configuration health**", "Limits and integrity checks"],
                ["**Boards**, **Timesheet** (from My work)", "Boards and backlogs, the time you logged this week"],
                ["**Planner configuration → Notification schemes**, **Attachments**, **Time tracking**, **Roles**", "Who is told about what, file limits, time and AI cost settings, team roles"],
                ["**Planner configuration → Dashboard limits**, **Orphaned content**", "Dashboard limits; what happens to content whose owner left"],
                ["**My work → Calendar**", "Your calendar. See [Calendars](calendar.html)"],
                ["**Planner configuration → Global automations**, **AI apps**, **CSV and Jira import**", "Automation settings and global automations; people's AI apps; imports from CSV and Jira"],
                ["**System and access → Applications**", "Links with the Wiki and other installations. See [Wiki integration](wiki-integration.html#link-with-the-wiki)"],
                ["**Goals** (under **Pinned**)", "Goals, key results and status updates. See [Goals and status updates](goals.html)"],
                ["**Planner configuration → Git providers**, **Email intake**, **Agent policies**", "Git and CI/CD providers; mail into spaces; AI agents, their policies and wake hosts. See [Development tools](development.html), [Forms and requests](forms.html#set-up-email-intake-administrators-pro), [AI agents](agents.html)"],
                ["**Space setup**, at the bottom of a space's menu", "The space's [details, image and category](spaces.html#details), features, members, schemes, default board, [SLAs and approvals](service-levels.html) (**Service levels**), [forms](forms.html) (**Request portal**), [repositories](development.html#a-space-s-repositories) (**Repositories**), [plugins](plugins.html) (**Space plugins**), Kee, and archiving and deleting. See [Space setup](spaces.html#space-setup)"],
                ["**Dependencies** in a space's menu; **Dependencies** under **Pinned**", "The [dependency board](dependency-board.html) of a space, and across spaces"],
                ["**Planner configuration → Space categories**", "The categories that group the spaces list. See [Space categories](spaces.html#space-categories)"],
                ["**Program** and **Portfolio** in a space's menu; **Portfolios** (`/portfolios`)", "[Multi-team planning](multi-team-planning.html), [program groups](program-groups.html), [portfolios](portfolios.html) and the enterprise view"],
                ["**Planner configuration → Chat apps**", "The [Slack and Teams apps](chat-apps.html) and channel subscriptions"],
                ["**System and access → Search engine**", "The OpenSearch cluster Agile Planner searches with"],
                ["**System and access → System status**", "The server status page (needs permission to read settings)"],
            ]),
            P("**Planner configuration** and **System and access** are the two menus of **Administration**, at the bottom of the left navigation. See [Administration](getting-around.html#administration). Each entry shows only to people who hold its permission."),
        ])),
]

CHANGELOG_PAGE = [
    ("changelog", dict(
        label="Changelog", title="Changelog", icon="history",
        desc="What each update of Agile Planner includes, newest first",
        keywords=["changelog", "release notes", "whats new"],
        blocks=[
            P("Agile Planner isn't released yet; these are the features of its early-access builds, newest first."),
            TABLE(["Date", "Feature", "Change"], [list(row) for row in CHANGELOG]),
        ])),
]

PAGES = (GETTING_STARTED + SHELL + SPACES + CONFIG + WORKFLOWS + ITEMS + BOARDS + NEW_BOARDS + PLANNING + DASHBOARDS + SEARCH_TAB
         + PRODUCTIVITY + TIMELINE + DEPENDENCIES + CEREMONIES + AUTOMATION + AI + STUDIO + WIKI + IMPORTS + SLAS + INTAKE + GOALS + DEVTOOLS
         + AGENTS + PLUGINS + FLOW + SAFE + CHAT + TWO_STEP + COLLAB + TIME + CLEANUP + REFERENCE
         + CHANGELOG_PAGE)
