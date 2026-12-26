"""Plugin basics that only some products offer: extension points, inbound
endpoints, scheduled tasks and files on items.

Depotex and the Wiki don't offer these; the Agile Planner is the first product
that does (not released yet). Each page says so at the top, and says what a
product that doesn't offer it answers when a package uses it.
"""
from engine import CODE, FILE, H, NOTE, P, TABLE, UL


def offered_only(what, refused):
    return NOTE(f"{what} only in products that offer it. The Agile Planner is the first, and it isn't released yet; Depotex and the Wiki don't offer it, and refuse a package that uses it ({refused}). Needs plugin API 2.")


OFFERED = [
    ("extend-a-product", {
        "label": "Extend a product", "title": "Extend a product: extension points", "icon": "grid",
        "desc": "Add to the places a product opens to plugins: a field type, a badge on a card, a rule in a workflow, a tab on an item.",
        "keywords": ["extension points", "extends", "extends:points", "guest.Extend", "ExtensionCall", "declarative", "badge", "chart", "value", "form", "switch", "in use", "planner"],
        "blocks": [
            offered_only("Extension points exist", "`plugin_unknown_extension_point` at install"),
            P("Some products open places of their own to plugins: a field type, a rule in a workflow, a badge on a card, a tab on an item. Each place is an **extension point** with a name such as `planner.card.badge`. The product's own plugin documentation lists its points, what each one sends and what it expects back."),
            H("Kinds of points"),
            TABLE(["Kind", "What the plugin gives", "Declared in"], [
                ["Frame", "A page of the plugin, drawn in the product's place", "`ui.slots` (the point's name as the slot)"],
                ["Declarative", "A declaration with a config; the product draws it", "`extends`"],
                ["Backend", "Answers when the product calls; checked against the point's answer schema", "`extends`, plus a handler (`guest.Extend`)"],
            ]),
            H("Declare what you add"),
            FILE("plugin.yaml", "id: com.example.risk          # required\nrequires: {pluginApi: 2}\npermissions: [extends:points]\nextends:\n  - point: planner.card.badge  # the product's point\n    key: risk                  # yours: lower_snake, unique per point\n    label: {en: Risk, de: Risiko}\n    description: {en: Shows the risk of a card}\n    permission: planner:read   # optional: who may see it, narrower than the point\n    editor: ui/risk-editor.html # optional, only where the point allows an editor\n    config: {tone: warning}    # checked against the point's declaration schema\n"),
            UL([
                "The `extends:points` permission and `requires: {pluginApi: 2}` are needed, and an administrator approves the permission with the plugin's other permissions. The approval screen lists every point you extend.",
                "Installing fails when a point doesn't exist in this installation (`plugin_unknown_extension_point`); activation also fails when the product refuses your declaration (`plugin_extension_invalid`, with the problem). An upgrade that extends a new point, or draws a screen in a new frame point, needs approval again.",
                "If the product changes a point later so that your declaration no longer fits, the product leaves that declaration out (the plugin's health lists it) until you ship a version that fits.",
                "At most 100 declarations, 16 KiB of config each; a point may allow fewer per plugin.",
            ]),
            H("Answer calls (backend points)"),
            CODE("func init() {\n\tguest.Extend(\"planner.card.badge\", \"risk\", func(c guest.ExtensionCall) guest.ExtensionResult {\n\t\t// c.Input: what the product sends; c.Config: your declaration's config\n\t\t// c.Scope: the space or board; c.Viewer: the person (0: none)\n\t\t// c.AccessGeneration: changes when that person's access changes; key any cache by it\n\t\treturn guest.Extended(map[string]any{\"text\": \"High\"})\n\t})\n}"),
            UL([
                "Each call has the point's time budget (2 seconds unless the point says otherwise, 30 at most), or your own `resources.timeoutMs` when that is shorter.",
                "Calls of each point have their own share of your plugin's calls per second, and each person a share of that: a page that asks one point very often doesn't use up your other points, tools or hooks. Over the budget counts as a failure.",
                "An answer that doesn't fit the point's answer schema counts as a failure. `guest.ExtensionError(msg)` reports one yourself.",
                "On a failure the product follows the point's failure mode: it refuses the step (closed), goes on without your part (open), or leaves your part out (hidden). The same happens while your plugin is inactive, switched off in that place, or the person may not use your declaration.",
                "Calls are made only for a signed-in person who can see the place; `c.Viewer` is always set.",
            ]),
            H("Return data the product draws"),
            P("Where a point is declarative, or a backend point whose answer is shown (a badge on a card, a value of your field type, a gadget's chart), you return data and the product draws it with its own components, in its own look, in every theme and language. You never send markup, styles or scripts: the product checks your data against the point's answer schema, and the page checks it again and leaves out anything that doesn't fit exactly."),
            TABLE(["Data", "Shape", "Limits"], [
                ["Badge", "`{text, tone?, icon?, tooltip?, href?}`", "text 40 characters, tooltip 200; tones `neutral`, `muted`, `info`, `success`, `warning`, `danger`, `primary`; icons `check`, `x`, `alert`, `info`, `clock`, `flag`, `star`, `bug`, `flask`, `link`, `lock`, `user`, `tag`, `circle`"],
                ["Value", "`{format, …}`: `text {text}`, `number {number, unit?, compact?}`, `chip {text, tone?}`, `link {text, href}`, `date {date}` or `{dateTime}`, `progress {value, max}`, `person {name}`", "text 500, name 120; units `none`, `percent` (a ratio: 0.42 is 42%), `bytes`, `duration_ms`"],
                ["Chart", "`{kind, labels, labelFormat?, unit?, series: [{name, values, color?}]}`", "kinds `bar`, `stacked`, `line`; 100 labels of 40 characters; 8 series of 60-character names, one value (or null) per label, each at most 10^15 either way; labels not empty, and days (`YYYY-MM-DD`) with `labelFormat: \"date\"`; no negative values in a stacked chart; colours `chart-1` to `chart-6`, `info`, `success`, `warning`, `danger`, `neutral`"],
                ["Settings form", "A JSON schema: an object of text, number, integer, true/false, a choice (`enum`), several choices (an array of an `enum`) and groups (nested objects, 3 levels)", "field names start with a letter, then letters, digits, `_` or `-` (64 at most); 50 fields; 1 to 100 distinct options of the field's type (text options 200 characters); labels (`x-label` or `title`, text or text by language) 80 characters, help (`x-help` or `description`) 300; `x-widget`: `textarea` or `radio`; `x-enum-labels` names the options; `x-order` lists fields in order"],
            ]),
            UL([
                "Links (`href`) are `https://` or `http://` to an ordinary host name or IP address (no user name or password, no punycode `xn--` names), or a path on the product's own site (`/…`), but never into the product's API (`/api/…`). No spaces or control characters, and `%` only as `%XX`; 2000 characters at most. Other addresses are refused. A link to another site opens in a new tab.",
                "Colours are names from the list, never colour values: the product maps each to its theme.",
                "Data that doesn't fit is a failure of your answer: the product leaves your part out (or follows the point's failure mode), as for any other failure.",
                "A form's `pattern` is checked when the person saves, not while they type.",
                "Dates without a time are `YYYY-MM-DD`; dates with a time carry their zone (`2026-12-03T10:00:00Z`). Both must be real days and times (no `2026-02-30`, no `25:00`).",
                "A value of `progress` above its `max` is drawn as full. A badge's tooltip shows on hover, keyboard focus and a tap.",
            ]),
            CODE("guest.Extend(\"planner.board.card_badge\", \"tests\", func(c guest.ExtensionCall) guest.ExtensionResult {\n\treturn guest.Extended(map[string]any{\n\t\t\"PRJ-12\": map[string]any{\"text\": \"3 failing\", \"tone\": \"danger\", \"icon\": \"flask\", \"href\": \"/plugins/tests/runs/41\"},\n\t})\n})"),
            P("Every shape with its exact schema: [Declarative data](reference-slots-services.html#declarative-data) in the reference."),
            H("Where it is switched on"),
            P("Points that belong to a place (a space, a board) are off there until someone who manages that place switches your plugin on. You never see calls from places where you are off, and the product only shows your part to people who may see the place. Screens in such a place's frame points aren't in the general list of plugin screens; the product draws them where your plugin is switched on. Uninstalling your plugin switches it off everywhere: a reinstall starts off."),
            P("Switching a plugin on or off in a place raises `plugin.extension.switch` (before, which a policy or plugin can refuse, and after), in the products that have extension points."),
            NOTE("When a product still uses your extensions (a field of your type on a board), deactivating or uninstalling the plugin asks the administrator first, listing where."),
        ],
    }),

    ("inbound-endpoints", {
        "label": "Inbound endpoints", "title": "Inbound endpoints: data from outside systems", "icon": "send",
        "desc": "Let an outside system such as a CI pipeline send data to your plugin, with tokens, limits, storage and retries handled by the host.",
        "keywords": ["inbound", "inbound:receive", "guest.Inbound", "Delivery", "webhook", "ci", "junit", "token", "idempotency", "Received", "Reject", "RetryDelivery", "inbound.read"],
        "blocks": [
            offered_only("Inbound calls exist", "`plugin_inbound_unavailable` at install"),
            P("An inbound endpoint lets an outside system (a CI pipeline, a scanner) send data to your plugin. The host handles tokens, size and rate limits, storage, retries and failures. Your plugin gets each delivery and never sees the token."),
            FILE("plugin.yaml", "id: com.example.test-results\nrequires: {pluginApi: 2}\npermissions: [inbound:receive]\ninbound:\n  - name: results            # the address: /api/inbound/<plugin>/results\n    label: {en: Test results, de: Testergebnisse}\n    description: {en: JUnit XML from your CI}\n    scope: planner_space     # optional: tokens belong to one place of this kind (the product lists its kinds)\n    maxBytes: 10485760       # default 1 MiB, at most 50 MiB\n    contentTypes: [application/xml]\n    perMinute: 60            # per token, default 60, at most 600\n    headers: [x-build-id, x-commit]  # optional: only these headers reach the plugin (lower-case X-… names, at most 20)\n"),
            UL([
                "`name` is lowercase letters, digits and `-`, 1 to 63 characters, unique in the plugin. `label.en` is required.",
                "Without `scope`, the endpoint is for the whole installation and only plugin administrators create its tokens. With one, the people who manage a place of that kind create tokens for it.",
                "A package with an `inbound` block can't be installed on a product that doesn't offer inbound calls (`plugin_inbound_unavailable`) or doesn't offer the scope kind (`plugin_unknown_inbound_scope`).",
            ]),
            H("Handle a delivery"),
            CODE("func init() {\n\tguest.Inbound(\"results\", func(d *guest.Delivery) guest.DeliveryResult {\n\t\tbody, err := d.Body()\n\t\tif err != nil {\n\t\t\treturn guest.RetryDelivery(err)\n\t\t}\n\t\tsuite, err := parseJUnit(body)\n\t\tif err != nil {\n\t\t\treturn guest.Reject(\"not JUnit XML\")\n\t\t}\n\t\tif err := saveRun(d.ID, d.Scope, suite); err != nil { // idempotent on d.ID\n\t\t\treturn guest.RetryDelivery(err)\n\t\t}\n\t\treturn guest.Received()\n\t})\n}"),
            TABLE(["Field of Delivery", "Meaning"], [
                ["`ID`", "Stable: retries carry the same ID, so make handling idempotent on it."],
                ["`Endpoint`, `Scope`", "The endpoint, and the place (type and id) the token belongs to, if any."],
                ["`Attempt`, `Step`", "The try, starting at 1, and the step within it when you work in steps."],
                ["`TokenID`, `TokenName`", "Which token sent it (never the token itself)."],
                ["`Account`", "The service account the delivery acts as; 0: none."],
                ["`ContentType`, `Size`, `SHA256`", "What was sent."],
                ["`IdempotencyKey`", "The sender's `Idempotency-Key`, if any."],
                ["`Headers`", "The endpoint's `headers`, or else any `X-…` header; never names that look like credentials (token, auth, key, secret, password, session, signature and the like)."],
                ["`ReceivedAt`, `State`, `Settings`", "When it arrived, what the last step kept, and the plugin's settings."],
            ]),
            TABLE(["Answer", "What happens"], [
                ["`Received()`", "Handled."],
                ["`Continue(state)`", "Call again with `State`, to work through a large body in steps. State at most 64 KiB, at most 1,000 steps."],
                ["`Reject(reason)`", "Can never be handled (a file that isn't test results): kept as failed, never retried."],
                ["`RetryDelivery(err)`", "Failed for now: retried after 30 seconds, doubling up to an hour, and failed for good after 8 attempts."],
            ]),
            P("Each call has the plugin's time limit (`resources.timeoutMs`, else the installation's, at most 10 minutes). Running over it counts as a failed attempt, so use `Continue` for long work."),
            H("Reading large bodies"),
            P("`d.Body()` reads it all. `d.Read(offset, n)` reads up to 1 MiB from an offset (host call `inbound.read`) and works with `Continue`, so large files fit in the plugin's time and memory limits. Bodies up to 64 KiB arrive inline."),
            H("Acting in the product"),
            P("When the token acts as a service account, the product's host calls (and `artifacts:read`/`artifacts:write`, which work with `inbound:receive`) run as that account and are checked against its permissions. Without an account they are refused (`permission_denied`). The account's own permissions decide what the plugin may do, and product host calls also see the delivery's place; administrators are warned to pick an account that reaches only that place. Without an account, store what you receive in your own database or key-value store."),
            H("What senders see"),
            P("The sender calls `POST /api/inbound/<plugin>/<endpoint>` with `Authorization: Bearer <token>`, and gets `202 Accepted` with the delivery's `id`, `status`, `size` and `sha256`. Sending the same `Idempotency-Key` again returns the first delivery (`200`, `Idempotent-Replayed: true`); the same key with a different body is refused (`409`); keys are per token. Over the size limit is `413 inbound_too_large`, a body that takes longer than 10 minutes `400 inbound_body_slow`, a token whose place was deleted `404 inbound_scope_unknown`, over the rate `429 inbound_rate_limited`, and while the plugin is deactivated `503 inbound_unavailable`; deliveries already accepted wait up to 7 days for it. A token made before a plugin update changed what the endpoint belongs to is refused (`401 inbound_token_invalid`). A plugin may have at most 1,000 deliveries waiting."),
            CODE("curl -X POST \\\n  -H \"Authorization: Bearer $INBOUND_TOKEN\" \\\n  -H \"Content-Type: application/xml\" \\\n  -H \"Idempotency-Key: build-1234\" \\\n  --data-binary @results.xml \\\n  https://planner.example.com/api/inbound/test-results/results"),
            H("Testing locally"),
            P("Create a token on the plugin's settings page in the product (**Inbound tokens**; it is shown once), then send a file with `curl` as above. The plugin's page lists recent deliveries, and **Send again** retries a failed one."),
            UL([
                "Revoking a token fails its waiting deliveries at once (\"the token was revoked\"); they can't be sent again.",
                "A delivery whose place was deleted, or whose endpoint belongs to another kind of place after a plugin update, fails for good.",
                "Backups leave out delivery content. After a restore, a delivery that was still waiting fails with \"the delivery's content is gone\": the sender sends it again.",
            ]),
            NOTE("Installations can watch the events `plugin.inbound.receive` (which a policy can refuse before anything is stored) and `plugin.inbound.dead` (a delivery failed for good), and the token events `plugin.inbound_token.create` and `plugin.inbound_token.revoke`, in the products that offer inbound calls."),
        ],
    }),

    ("scheduled-tasks", {
        "label": "Scheduled tasks", "title": "Run scheduled tasks", "icon": "activity",
        "desc": "Do work on a schedule, once across all of a product's servers: sync from another system, send a nightly report, clean up.",
        "keywords": ["tasks", "tasks:schedule", "schedule", "cron", "every", "guest.RunTask", "TaskCall", "Again", "TaskError", "plugin.task.run", "background"],
        "blocks": [
            offered_only("Plugin tasks run", "`plugin_tasks_unsupported` at install"),
            P("A plugin can do work on a schedule: sync results from another system every 15 minutes, send a nightly report, clean up old data. The product runs each task once across all its servers while the plugin is active."),
            H("Declare the tasks"),
            FILE("plugin.yaml", "requires: {pluginApi: 2}\npermissions: [tasks:schedule]\ntasks:\n  - name: sync                 # lower case, unique in the plugin\n    label: {en: Sync results}  # shown to administrators with the last run\n    every: 15m                 # an interval from 1m to 7 days...\n    maxDuration: 10m           # optional, 10s to 1h (default 5m)\n  - name: report\n    label: {en: Nightly report}\n    schedule: \"0 3 * * *\"      # ...or a five-field cron expression, in UTC\n"),
            UL([
                "Exactly one of `every` and `schedule` per task. A cron that runs more often than every minute is refused.",
                "The product sets its own limits: how many tasks a plugin may have (10 unless it says otherwise), how often a task may run (at most every 5 minutes unless it says otherwise), how long a run may take (15 minutes) and how many tasks run at once. A plugin asking for more is refused at install (`plugin_task_invalid`, naming the task).",
                "The administrator approves `tasks:schedule` with the plugin's other permissions.",
            ]),
            H("Handle a run"),
            CODE("func init() {\n\tguest.RunTask(\"sync\", func(c guest.TaskCall) guest.TaskResult {\n\t\tvar cursor struct{ Since string }\n\t\t_ = json.Unmarshal(c.State, &cursor) // what the last run kept (empty the first time)\n\t\tnext, more, err := syncBatch(cursor.Since)\n\t\tif err != nil {\n\t\t\treturn guest.TaskError(err.Error()) // recorded; the next run comes on schedule with the old state\n\t\t}\n\t\tif more {\n\t\t\treturn guest.TaskAgain(next) // more to do: run again at once (at most 20 times in a row)\n\t\t}\n\t\treturn guest.TaskContinue(next) // keep state; next run on the schedule\n\t})\n}"),
            TABLE(["Field of TaskCall", "Meaning"], [
                ["`Task`", "The task's name."],
                ["`ScheduledAt`", "When the run was due."],
                ["`LastStatus`", "The previous run: `success`, `failure`, `timeout`, `skipped`, or empty for the first run."],
                ["`State`", "What the previous run kept (JSON, at most 64 KiB)."],
                ["`Manual`", "An administrator asked for this run."],
                ["`Settings`", "The plugin's settings."],
            ]),
            P("`guest.TaskDone()` ends a run without keeping state."),
            H("Start a task yourself"),
            P("Work a person asks for can take longer than a screen may wait: an import, a large export, copying thousands of rows. Declare the task with `onDemand: true` (plugin API 4) and start it from a call made for a change:"),
            CODE("// in a screen's action declared write: true\nif err := saveRequest(c.Viewer, input); err != nil { // keep what was asked, and by whom, first\n\treturn guest.ExtensionError(err.Error())\n}\nerr := guest.StartTask(\"import\")"),
            UL([
                "It usually starts within a second, once across all servers, and still runs on its schedule too.",
                "Started twice before it runs, it runs once. Started while it runs, it runs once more after.",
                "The task has no person. Write its progress to your database, and let the screen read it from there.",
            ]),
            UL([
                "Make a run harmless to repeat. A run cut short because a server shut down, or because the plugin was deactivated or uninstalled, is recorded as `skipped`; after a shutdown the task is due again at once.",
                "A run still going at its `maxDuration` is stopped and counts as `timeout`. Keep runs short and carry a cursor in the state with `TaskAgain`, which runs the task again right away, without waiting for the minimum interval between runs, at most 20 times in a row.",
                "A plugin runs one task at a time; its long tasks don't hold up other plugins' tasks.",
                "A task has no person: host calls act as the plugin's own background work (a product may refuse some item changes without a person, and `LinkFile` is refused).",
                "A task gets 20 times the host calls of an ordinary call and its own share of the plugin's calls per second.",
                "While the plugin is paused, over its budget or inactive, the run is skipped and tried again later.",
            ]),
            H("What administrators see"),
            P("The plugin's page lists each task with its schedule, the next run, the last run's result and how many runs failed in a row, and lets an administrator run a task now (while it is running, the task runs again right after). Every run raises the `plugin.task.run` event (after only: `plugin`, `plugin_id`, `task`, `status`, `error`, `duration_ms`, `manual`), so automation can alert on failures."),
        ],
    }),

    ("files-on-items", {
        "label": "Files on items", "title": "Keep files on items", "icon": "file",
        "desc": "Attach files to a product's items, such as a test run's log on a test case, with the product's storage and access checks.",
        "keywords": ["files", "files:items", "storage.files", "PutFile", "ListFiles", "ReadFile", "LinkFile", "LinkUpload", "DeleteFile", "FilesUsage", "attachments", "quota"],
        "blocks": [
            offered_only("Files on items are kept", "`plugin_files_unsupported` at install"),
            P("A plugin can attach files to the product's items: a test run's log on a test case, an export on a board. The product keeps the files in its own storage, checks who may see and change each item, and deletes the files when the plugin's data is deleted."),
            FILE("plugin.yaml", "requires: {pluginApi: 2}\npermissions: [files:items]\nstorage:\n  files: {quotaMiB: 1024, maxFileMiB: 20}   # optional; defaults shown, at most 20480 and 200\n"),
            H("From the plugin's backend"),
            CODE("item := guest.Item{Kind: \"test_case\", ID: \"42\"}   // kinds are the product's (its docs list them)\nf, err := guest.PutFile(item, \"run-17.log\", data)   // at most 8 MiB per call\nfiles, err := guest.ListFiles(item)                 // newest first, at most 200\nchunk, eof, err := guest.ReadFile(f.ID, 0, 1<<20)   // at most 1 MiB per read\nlink, err := guest.LinkFile(f.ID)                   // for the person the call is for; valid 5 minutes\nerr = guest.DeleteFile(f.ID)\nusage, err := guest.FilesUsage()                    // bytes and count against the quota"),
            TABLE(["Error code", "Meaning"], [
                ["`not_found`", "No such item or file, or the person can't see it."],
                ["`permission_denied`", "The person can see the item but not change its files; or `LinkFile` without a person."],
                ["`too_large`", "Over `maxFileMiB` or the 8 MiB of one call."],
                ["`quota_exceeded`", "Over `quotaMiB`: delete some files first."],
                ["`invalid`", "A bad item or name, or the product refused the name or type."],
            ]),
            UL([
                "Every call acts for the person it is made for (a screen's, a tool's or an extension's call) and the product checks that person's access to the item. In a task or an after-event there is no person.",
                "`PutFile` and `DeleteFile` work from tasks and hooks, but in AI tools only from a write tool (`readOnly: false`) that an administrator has switched on, like artifact writes; from a read tool they fail with `permission_denied`.",
                "A plugin only ever reaches its own files.",
                "Files count as the plugin's data: the plugin's page lists them in its data summary, uninstalling asks whether to keep or delete them, **Restart and reset data** deletes them, and kept files are deleted with the other leftover data.",
            ]),
            H("Large files from outside"),
            P("A tool or an API operation carries little: an AI agent's screenshot or a script's log often doesn't fit in the call. With plugin API 5, in products that offer it (the Agile Planner), give the caller an address for one file instead."),
            CODE("link, err := guest.LinkUpload(item, \"checkout.png\")   // only in a call made for a change\n// give link.URL, link.Token and link.ExpiresAt to the caller, who sends:\n//   curl -X POST -H \"Authorization: Bearer $TOKEN\" --data-binary @checkout.png \"$URL\"\n// the file then has the id link.FileID"),
            UL([
                "The address takes one file, once, within 15 minutes, as the person the call is for, who must still be able to change the item then. A refused file (too large) leaves it usable.",
                "Your size cap and quota apply as for any file. `GetFile(link.FileID)` answers `not_found` until the file is there.",
                "The token is a credential: give it to the caller only, never store or log it.",
            ]),
            H("From the plugin's screens"),
            P("A screen lists, uploads and deletes as the viewer through the product's API, which takes a signed-in session only (API tokens and AI apps' tokens get 403 `plugin_files_session_only`): `GET` and `POST /api/plugin-files/{plugin}/items/{kind}/{id}` (multipart field `file`), `DELETE /api/plugin-files/{plugin}/files/{id}`. Each listed file has a `url` that opens it for that viewer for five minutes. Images (PNG, JPEG, GIF, WebP) open in place; other files download."),
        ],
    }),
]
