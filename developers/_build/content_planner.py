"""Agile Planner: the extension points it opens to plugins."""
from engine import CODE, FILE, H, NOTE, P, SHOT, TABLE, UL

PLANNER = [
    ("planner", {
        "label": "Extending Agile Planner", "title": "Extending Agile Planner", "icon": "grid",
        "desc": "The extension points the Agile Planner opens to plugins: screens in spaces and on items, card badges, reports, field types, workflow rules, PQL functions and configuration packs.",
        "keywords": ["planner", "agile planner", "extension points", "planner.space.tab", "planner.board.badge", "planner.field.type",
                     "planner.workflow.condition", "planner.pql.function", "planner.config.pack", "planner_item", "planner_space"],
        "blocks": [
            NOTE("This page is for the Agile Planner, which isn't released yet. Its points need plugin API 2 and a Pro licence in the installation."),
            P("A Planner plugin declares what it adds in `plugin.yaml`: `ui.slots` for its own screens (frame points), and `extends` for data the Planner draws or calls (see [Extend a product](extend-a-product.html)). It needs `requires: {pluginApi: 2}` and the `extends:points` permission. Points marked *in a space* are turned on per space by its admins (**Space setup → Space plugins**); the others work installation-wide while the plugin is active."),
            FILE("plugin.yaml", "id: com.example.risk\nrequires: {pluginApi: 2}\npermissions: [extends:points]\nextends:\n  - point: planner.board.badge\n    key: risk\n    label: {en: Risk, de: Risiko}\n"),
            H("Points the Planner draws or calls today"),
            TABLE(["Point", "Kind", "In a space", "What the plugin gives"], [
                ["`planner.space.tab`, `planner.space.settings`, `planner.item.panel`, `planner.item.tab`, `planner.board.toolbar`, `planner.release.panel`, `planner.report.page`", "Frame (`ui.slots`)", "Yes", "A page in a sandboxed frame; context: the `space` or `item` key and the `point`"],
                ["`planner.board.badge`", "Backend", "Yes", "`{\"KEY-1\": badge}` for the keys it is sent (at most 200 at once); drawn on cards and backlog rows of boards over one space"],
                ["`planner.report`", "Backend", "Yes", "`{chart: {kind, labels, series}, note?}` from the declared `settings` form; listed under the space's Insights"],
                ["`planner.field.type`", "Backend", "No", "`{ok, message?}` for a new value, within 200 ms (a late or failed answer refuses the value); declares `schema` (`text`, `keyword`, `number`, `date`, `people`, `option`) and `format`"],
                ["`planner.workflow.condition` / `.validator` / `.postfunction`", "Backend", "No", "`{allow}` / `{ok, message?}` / anything. Conditions and validators answer within 200 ms; otherwise the transition is held back unless an administrator lets it through. Post functions run after the transition, as the person who made it"],
                ["`planner.pql.function`", "Backend", "No", "`{values: [...]}` (at most 1,000) for a declared `name`, `minArgs`, `maxArgs`. A name a built-in or another active plugin holds is refused at activation. Not run in public spaces"],
                ["`planner.config.pack`", "Data only", "Yes", "Work types, fields (built-in types) and link types. A field named like a built-in field, or like an existing field of another type, makes the pack refused"],
            ]),
            H("Points accepted but not drawn yet"),
            P("A manifest may declare these already, and activation checks the declarations, but the Planner doesn't draw or call them yet: `planner.item.action`, `planner.items.bulk`, `planner.admin.settings` (frames), `planner.calendar.layer` (`{entries: [{title, start, end?, color?, href?}]}`, at most 92 days), `planner.dashboard.gadget`, `planner.link.resolver` (`{title, status?, tone?, icon?}` for a URL on one of the declared `hosts`; answer only what that viewer may see), `planner.dev.provider`, `planner.importer`, `planner.kee.tools` and `planner.template`. They are listed in the [Plugin API changelog](plugin-api-changelog.html) when they start working."),
            H("What every call carries"),
            UL([
                "`Viewer` is the person the call runs for, and `AccessGeneration` changes whenever their access does. Key your own caches by both.",
                "The Planner has already dropped items the viewer can't see. Never answer with data about other keys: the Planner leaves it out.",
                "Answer within the point's budget. A late or failing answer is left out, except where the table above says otherwise.",
            ]),
            CODE("guest.Extend(\"planner.board.badge\", \"risk\", func(c guest.ExtensionCall) guest.ExtensionResult {\n\tvar in struct{ Items []string `json:\"items\"` }\n\t_ = json.Unmarshal(c.Input, &in)\n\tout := map[string]any{}\n\tfor _, k := range in.Items {\n\t\tout[k] = map[string]any{\"text\": \"R1\", \"tone\": \"warning\"}\n\t}\n\treturn guest.Extended(out)\n})"),
            H("Files on work items"),
            P("With `files:items`, `guest.PutFile(guest.Item{Kind: \"planner_item\", ID: \"WEB-12\"}, name, data)` stores a file on a work item (see [Files on items](files-on-items.html)). When a person is using the plugin, the person must be able to change the item. A task, which runs with no person, may store files only on items without a security level, and only in spaces where the plugin is turned on. Files count against the plugin's storage quota and raise `planner.plugin_file.put` and `.delete`."),
            H("Inbound calls"),
            P("With `inbound:receive` and `scope: planner_space` (see [Inbound endpoints](inbound-endpoints.html)), a space admin creates the token and may bind it to a service account whose only role is in that space. Receive the calls with `guest.Inbound(endpoint, fn)`. While handling one, work items of other spaces are out of reach."),
            H("Test your plugin"),
            P("Test that the manifest parses, that each declaration fits its point, that each answer fits the point's output, and that the plugin builds for `wasip1` (see [Test and debug](test-and-debug.html))."),
            SHOT("developers-planner-sample.png", "A sample plugin's tab in a space and its badges on a board"),
        ],
    }),
]
