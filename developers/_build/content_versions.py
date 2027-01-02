"""Plugin API changelog and compatibility."""
from engine import H, NOTE, P, TABLE, UL
from content_reference import PLUGIN_API, SDK_VERSION

# Newest first: (date, plugin API, change). Add a line for every change to
# the plugin contract; raise pkgfile.PluginAPI (depotex repo) when something
# is added, never for a fix.
API_CHANGELOG = [
    ("2027-01-02", 12, "Plugin API 12 (SDK 1.12.0), in the Agile Planner: a work type of your pack can have [a main section and its own list of fields](planner.html#a-work-type-with-its-own-page) (`section`, `shows`). The first read of a screen is asked again while your plugin is being updated. No change for plugins of Depotex and the Wiki."),
    ("2026-12-30", 11, "Plugin API 11 (SDK 1.11.0), in the Agile Planner: read a work item's [description](planner.html#read-and-change-work-items) (`items.text`), and copy the address of one of your screens for the person to send ([`planner.link.copy`](planner.html#screens-that-read-and-save)). An item opened from your screen has a button back to it, with nothing to do for you. No change for plugins of Depotex and the Wiki."),
    ("2026-12-27", 10, "Plugin API 10 (SDK 1.10.0), in the Agile Planner: a screen for administrators can list the spaces and [choose the ones that may use the plugin](planner.html#choose-the-spaces-that-may-use-your-plugin) (`spaces.list`, `spaces.allow`), its answers may name people, and `files.put` refuses the kinds of file administrators block as attachments. In every product, `guest.DBUsage` tells the size of your plugin's database and its quota."),
    ("2026-12-27", 9, "Plugin API 9 (SDK 1.9.0), in every product: [guides that point at your controls](screens.html#guides-that-point-at-your-controls). Mark a control with `data-guide` and the product's **Show me** can point at it; the SDK does the rest. Products use it when they are ready to (the Agile Planner first)."),
    ("2026-12-27", 8, "Plugin API 8 (SDK 1.8.0): the Agile Planner lets a screen [have Kee draft](planner.html#drafts-written-by-kee) the input of one of your own tools (`planner.kee.available`, `planner.kee.draft`), and save a `.zip` or `.feature` file. No change for plugins of Depotex and the Wiki."),
    ("2026-12-24", 7, "Plugin API 7 (SDK 1.7.0): the Agile Planner hands a screen [profile pictures](planner.html#screens-that-read-and-save) of the people its answers name (`planner.people.pictures`). No change for plugins of Depotex and the Wiki."),
    ("2026-12-24", 6, "Plugin API 6 (SDK 1.6.0), in every product: [the outline of a screen while it loads](screens.html#while-a-screen-loads) (`loading` on a slot), and `connect({ hold: true })` with `drawn()` to keep it until your page has its data. Without one, a full page's loading state now fills the page."),
    ("2026-12-24", 5, "Plugin API 5 (SDK 1.5.0), in products that offer it (the Agile Planner first): [operations in the product's REST API](planner.html#operations-in-the-rest-api) (`planner.api.operation`); your tools [under their own names](planner.html#tools-for-ai-apps-and-agents) for AI apps and AI agents, `outside: true` for tools meant only for them, and `via` and `app` in the call; [permissions of your own](screens.html#permissions-of-your-own) on API tokens and connections, and `agents: true` to offer one to AI agents; [one-time upload addresses](files-on-items.html#large-files-from-outside) (`guest.LinkUpload`, host call `files.uploadLink`)."),
    ("2026-12-24", 4, "Plugin API 4 (SDK 1.4.0): [a licence tier for a plugin](manifest.html#licence-tier) (`requires.license`, `requires.licenseEnded`, `ExtensionCall.ReadOnly`), in every product; [tasks started on demand](scheduled-tasks.html#start-a-task-yourself) (`onDemand`, `guest.StartTask`), where a product runs tasks. The Agile Planner adds pages in a browser tab of their own (`planner.space.window`), columns in search results (`planner.search.columns`), draws `planner.dashboard.gadget`, lets screens open each other and handle files (`planner.screen.open`, `planner.window.open`, `planner.files.*`), adds calls for comments, links, transitions, a type's fields, releases and sprints, alerts about several items, and workflows and `offPlanning` in configuration packs. PQL functions may answer 10,000 values (1,000 before) and say `more: true` when there are more. See [Extending Agile Planner](planner.html)."),
    ("2026-12-23", 3, "Plugin API 3 (SDK 1.3.0), in products that offer it (the Agile Planner first): [calls into the product](planner.html#read-and-change-work-items) with `guest.CallProduct` and the permissions `items:read` and `items:write`; [personal data requests](planner.html#personal-data) (`personalData: true`, `guest.OnPersonalData`); `ExtensionCall.Write` says whether a call may change something. The Agile Planner adds screens under an item's fields and in My work, draws `planner.admin.settings`, answers `planner.screen.action` for a plugin's own screens, and offers plugins' tools to Kee (`planner.kee.tools`), with changes proposed first."),
    ("2026-12-13", 2, "The Agile Planner's extension points (not released yet): screens in spaces, on items, on the board toolbar, releases and report pages; card badges, reports, field types, workflow conditions, validators and post functions, PQL functions and configuration packs; files on work items (`planner_item`) and inbound tokens for a space (`planner_space`). See [Extending Agile Planner](planner.html). No change to plugin API 2."),
    ("2026-12-03", 2, "Plugin API 2 (SDK 1.2.0), in products that offer each part (the Agile Planner first; Depotex and the Wiki don't): [extension points](extend-a-product.html) (the `extends` block, permission `extends:points`, `guest.Extend`) and data the product draws for you (badges, values, charts, settings forms); [inbound endpoints](inbound-endpoints.html) for outside systems (`inbound` block with an optional `headers` list, `inbound:receive`, `guest.Inbound`, host call `inbound.read`); [scheduled tasks](scheduled-tasks.html) (`tasks` block, `tasks:schedule`, `guest.RunTask` with `TaskContinue`, `TaskAgain`, `TaskDone` and `TaskError`); [files on items](files-on-items.html) (`files:items`, `storage.files`, `guest.PutFile` and the other file calls); [permissions of your own](screens.html#permissions-of-your-own) (`rbac.permissions`, needs `id`, and `viewer.can` as a host method and host call). The UI kit adds `input`, `select`, `table`, `empty`, `progress` and every badge tone, in every product."),
    ("2026-12-02", 1, "First published plugin API: the manifest (`requires.pluginApi`), events, host calls, services, automation steps, MCP tools and UI slots as described in these docs, including the Wiki's block settings, edit dialogs and blocks with data. Plugin SDK 1.2.0 (Go module and UI package) is the first public SDK."),
]

VERSIONS = [
    ("plugin-api-changelog", {
        "label": "Plugin API changelog", "title": "Plugin API changelog", "icon": "history",
        "desc": "Every change to what plugins can use, by plugin API version.",
        "keywords": ["changelog", "plugin api", "versions", "what's new", "sdk"],
        "blocks": [
            P(f"The plugin API is the contract between plugins and the products: the manifest, host calls, host methods, slots and services. Its version goes up by one whenever something is added. This page lists every change; the current version is **{PLUGIN_API}**."),
            TABLE(["Date", "Plugin API", "Change"], [[d, str(v), c] for d, v, c in API_CHANGELOG]),
        ],
    }),
    ("compatibility", {
        "label": "Compatibility", "title": "Compatibility and versions", "icon": "check",
        "desc": "What the plugin API version promises, how SDK versions follow it, and what stays stable.",
        "keywords": ["compatibility", "versions", "pluginApi", "requires", "breaking changes", "deprecation", "semver"],
        "blocks": [
            H("Three version numbers"),
            TABLE(["Number", "Where", "Means"], [
                ["Plugin API", "`requires.pluginApi` in your manifest", f"What a server implements. It goes up by one when something is added. This is {PLUGIN_API}."],
                ["SDK version", "the downloads, `go.mod`, `package.json`", f"`1.<plugin API>.<fix>`: SDK {SDK_VERSION} implements plugin API {PLUGIN_API}."],
                ["Your plugin's version", "`version` in your manifest", "Yours: raise it with every package."],
            ]),
            H("What a server does"),
            UL([
                "A package that asks for a newer plugin API than the server has is refused at upload, with a message saying which version it needs. Nothing fails later at a call.",
                "A package that asks for an older one (or none) is accepted: everything an API version adds stays in later versions.",
                "So set `requires.pluginApi` to the version that added the newest thing you use. The [changelog](plugin-api-changelog.html) says which one that is.",
            ]),
            H("What stays stable"),
            UL([
                "Manifest keys, permissions, host calls, host methods, slots and services are only added. Removing or changing one in a way that breaks plugins needs a new major SDK version, announced here in advance, with the old one kept for at least one release.",
                "Event payloads only grow within an event's version; a field removed or renamed gives the event a new version.",
                "Error codes of host calls are stable: match on `HostError.Code`, never on the message.",
                "Messages, limits' default values and the product's own screens may change in any release.",
            ]),
            NOTE("While Depotex and the Wiki are in early access, the plugin API may still change in ways these rules wouldn't allow after launch. Any such change will be listed in the changelog with what to do."),
        ],
    }),
]
