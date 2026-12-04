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

# Changes, newest first: (date, feature, one-sentence change). Only changes
# people using or running Agile Planner notice; nothing internal.
CHANGELOG = [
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
            NOTE("This is an early release: the administration screens and spaces are here, and work items are used through the [REST API](rest-api.html#work-items) until the item view and boards arrive."),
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
                ["**Spaces**", "Every space you can see; create spaces and open their settings"],
                ["**Settings → Space roles**, **Permission schemes**", "Who may do what in spaces"],
                ["**Settings → Work types**", "Work types, the hierarchy and work type schemes"],
                ["**Settings → Fields**", "Fields, contexts, field layouts, layout schemes and the field trash"],
                ["**Settings → Security levels**", "Security schemes, levels and their members"],
                ["**Settings → Statuses**, **Workflows**, **Workflow schemes**", "How work items move"],
                ["**Settings → Link types**", "Kinds of links between items, and the linked Wiki"],
                ["**Settings → Configuration health**", "Limits and integrity checks"],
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

PAGES = GETTING_STARTED + SPACES + CONFIG + WORKFLOWS + ITEMS + REFERENCE + CHANGELOG_PAGE
