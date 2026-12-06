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
from content_collab import COLLAB
from content_time import TIME

# Changes, newest first: (date, feature, one-sentence change). Only changes
# people using or running Agile Planner notice; nothing internal.
CHANGELOG = [
    ("2026-12-06", "Fields", "New installations start plain: the Default field layout has no AI token fields, and Security level is not on the create form (nor shown at all while a space's security scheme has no levels). An edited Default layout is kept. See [Fields](fields.html#the-default-layout)."),
    ("2026-12-06", "Time tracking", "A **Track AI agent tokens** switch in **Settings → Planner → Time tracking**, off by default: the token scale, AI prices, token fields and permissions, AI spend and token estimation on boards show only while it is on. See [Time tracking](time-tracking.html#track-ai-agent-tokens)."),
    ("2026-12-06", "Work items", "Each work item has its own page at `/items/{KEY}`, which alerts and emails link to. See [Work items](work-items.html#the-item-page)."),
    ("2026-12-06", "Navigation", "Agile Planner opens on **Spaces**; the server status page moved to **Settings → System status**."),
    ("2026-12-06", "Notifications", "The Default notification scheme tells only watchers about plain field changes (an edited Default scheme is kept), and the Chat column shows only once a chat app is set up. See [Notification schemes](notification-schemes.html)."),
    ("2026-12-06", "Configuration", "Create space, Add field and the permission grid leave out templates, field types and permissions your licence or installation doesn't offer, instead of showing them locked."),
    ("2026-12-06", "Boards", "Flow settings (column policies and checklists, split columns, the limit per person, classes of service) are on Kanban boards only. See [Boards and backlog](boards.html#column-policies-and-checklists)."),
    ("2026-12-06", "Collaboration", "Internal notes offer the roles and groups you belong to in a **Who can see it** picker, shown only to people who may add internal notes. See [Comments, files and watching](collaboration.html#internal-notes)."),
    ("2026-12-05", "Boards", "Scrum and Kanban boards with WIP limits that warn or stop moves, swimlanes, quick filters, column policies and checklists, classes of service, live updates and a keyboard path for every drag and drop; boards over several spaces need Pro. See [Boards and backlog](boards.html)."),
    ("2026-12-05", "Boards", "Backlogs with ranking, and planning poker in story points or in tokens for AI agents' work. See [Boards and backlog](boards.html#planning-poker)."),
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
    P("Agile Planner is self-hosted planning for engineering teams. Teams plan work items in spaces, run them through workflows, and, as it grows, deliver them on Scrum and Kanban boards, up to the Scaled Agile Framework. It runs on a single server or as a cluster, on the same platform as [Depotex](../depotex/) and the [Wiki](../wiki/): the same sign-in, users and groups, settings, licences, policies, automation, plugins and audit log."),
    H("What it does today"),
    TABLE(["Capability", "What Agile Planner does"], [
        ["**Spaces**", "[Spaces](docs/spaces.html) with a key, members in space roles, private, internal or public visibility, and [permission schemes](docs/permission-schemes.html) you edit as a grid."],
        ["**Work items**", "[Work items](docs/work-items.html) with keys such as PAY-42: simultaneous edits merged field by field, transitions, links, one rank order, roll-ups on parents, moves between spaces, a 30-day trash and a full history."],
        ["**Everything is configuration**", "[Custom fields](docs/fields.html) with contexts and layouts, [work types and the hierarchy](docs/work-types.html), [statuses](docs/statuses.html), [workflows](docs/workflows.html) with rules and versions, and [workflow schemes](docs/workflow-schemes.html), all with names in several languages."],
        ["**Boards**", "[Scrum and Kanban boards](docs/boards.html) with WIP limits, swimlanes, live updates and a keyboard path for every move; backlogs and planning poker."],
        ["**Working together**", "[Comments, files and watching](docs/collaboration.html), [notifications](docs/notifications.html) by scheme, [teams](docs/teams.html), and [time and AI token tracking](docs/time-tracking.html) with timesheets."],
        ["**Sensitive work stays private**", "[Security levels](docs/security-levels.html) hide items from everyone outside the level, in lists, search, reports and links."],
        ["**Kept healthy**", "[Configuration health](docs/configuration-health.html) against Agile Planner's limits, and weekly integrity checks with a repair button."],
        ["**Open to your tools**", "Every change raises an [event](docs/events.html) for policies, automation and plugins, and everything works through the [REST API](docs/rest-api.html)."],
    ]),
    H("Where to start"),
    UL([
        "[Getting started](docs/getting-started.html): set up permissions, create your first space and configure it.",
        "[Licence tiers](docs/licence-tiers.html): what needs Pro or Enterprise.",
        "[Changelog](docs/changelog.html): what's new.",
    ]),
]

GETTING_STARTED = [
    ("getting-started", dict(
        label="Getting started", title="Getting started", icon="rocket",
        desc="Give people the Planner permissions, create a space and configure it",
        keywords=["getting started", "first steps", "setup", "permissions", "first space"],
        blocks=[
            P("Agile Planner is installed and licensed like the other products on the platform, and shares their users, groups, single sign-on and settings. Interface text is in English and German; each person picks a language in their profile."),
            NOTE("This is an early release: the administration screens, spaces, boards, teams and timesheets are here; a work item's own view (its fields, comments, files and time) is used through the [REST API](rest-api.html#work-items) until the item view arrives."),
            H("First steps"),
            STEPS([
                "Give people the Planner permissions|In **Settings → Users → Roles**, give the roles that need them **Create Planner spaces**, **Manage Planner configuration** and **Manage Planner roles**. Super admins hold all three. See [Permissions](permissions.html#global-permissions).",
                "Look at the space roles and the default permission scheme|**Settings → Space roles** and **Settings → Permission schemes**. See [Space roles and permission schemes](permission-schemes.html).",
                "Shape the configuration|Add the [fields](fields.html) your teams need, [work types](work-types.html), [statuses](statuses.html) and [workflows](workflows.html). The built-in ones work out of the box.",
                "Create a space|**Spaces → Create space**. See [Spaces](spaces.html#create-a-space).",
                "Add members|In the space's settings, add people, service accounts and groups with a space role.",
                "Pick its schemes|In the space's settings, under **Schemes**, choose the work type, workflow, field layout, security and permission schemes it uses. See [Spaces](spaces.html#schemes).",
                "Protect sensitive work|If some items must stay private, set up [security levels](security-levels.html).",
            ]),
            H("Where things are"),
            TABLE(["Screen", "What it is for"], [
                ["**Spaces**", "Every space you can see (where Agile Planner opens); create spaces and open their settings"],
                ["**Settings → Space roles**, **Permission schemes**", "Who may do what in spaces"],
                ["**Settings → Work types**", "Work types, the hierarchy and work type schemes"],
                ["**Settings → Fields**", "Fields, contexts, field layouts, layout schemes and the field trash"],
                ["**Settings → Security levels**", "Security schemes, levels and their members"],
                ["**Settings → Statuses**, **Workflows**, **Workflow schemes**", "How work items move"],
                ["**Settings → Link types**", "Kinds of links between items, and the linked Wiki"],
                ["**Settings → Configuration health**", "Limits and integrity checks"],
                ["**Boards**, **Teams**, **Timesheet**", "Boards and backlogs, your teams, the time you logged this week"],
                ["**Settings → Planner → Notification schemes**, **Attachments**, **Time tracking**, **Roles**", "Who is told about what, file limits, time and AI cost settings, team roles"],
                ["**Settings → Search engine**", "The OpenSearch cluster Agile Planner searches with"],
                ["**Settings → System status**", "The server status page (needs permission to read settings)"],
            ]),
            P("Each Settings entry shows only to people who hold its permission."),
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

PAGES = GETTING_STARTED + SPACES + CONFIG + WORKFLOWS + ITEMS + BOARDS + COLLAB + TIME + REFERENCE + CHANGELOG_PAGE
