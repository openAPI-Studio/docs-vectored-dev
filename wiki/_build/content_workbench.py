"""Wiki doc pages (workbench*): Workbench, the built-in plugin that runs
JavaScript against the wiki: the console, the API scripts use, script steps
and templates for space automations, the admin console, settings and the
dedicated runner. See content.py. Keep in step with
apps/wiki/backend/plugins/workbench (plugin.yaml, js/prelude.js, engine/src,
ui-src) and the platform's plugin work and runner (libs/platform/plugin,
libs/platform/pluginwork, apps/core-backend/cmd/plugin-runner,
deploy/helm/depotex) in the depotex repo."""
from engine import H, P, UL, OL, TABLE, NOTE, WARN, CODE, STEPS, SHOT

# Shared pages (docs/, both sidebars): what people who write scripts need.
WORKBENCH_SHARED = [
    # ------------------------------------------------------------------ workbench
    ("workbench", dict(
        label="Workbench", title="Workbench: scripts for the wiki", icon="terminal",
        desc="Write and run JavaScript against the wiki as yourself: the console, dry runs, Allow changes, saved scripts, functions, your runs and Put back",
        keywords=["workbench", "scripts", "script", "javascript", "console", "run a script", "dry run", "allow changes", "run and change the wiki",
                  "saved scripts", "my scripts", "functions", "my runs", "put back", "undo", "bulk change", "bulk edit", "sandbox", "run scripts"],
        blocks=[
            P("**Workbench** lets you write a short JavaScript program that reads and changes the wiki for you: find every page with a label, list pages nobody has changed in a year, relabel a hundred pages, check that runbooks have an Owner section. "
              "A script runs **as you**: it sees what you can see and changes only what you could change by hand. Each run gets a fresh sandbox of its own, with time, call and change limits, and nothing but the wiki to talk to."),
            TABLE(["Part", "Who uses it", "Where"], [
                ["**Console**", "People with the **Run scripts** permission, once an administrator has switched scripts on", "Left nav → **Plugins → Workbench**"],
                ["**Admin console**", "Super admins: more calls and changes, background jobs, admin-only functions, outside services", "**Settings → Workbench** (see [Workbench admin console](workbench-admin-console.html))"],
                ["**Script steps**", "Space admins, in their space's automations", "**Space settings → Automations** (see [Script steps in automations](workbench-automations.html))"],
            ]),
            P("**Needs:** a **Pro** licence or higher, and the Workbench plugin installed and active. Scripts are **off** until an administrator switches them on; see [Set up Workbench](workbench-setup.html). The functions a script can call are in the [Workbench API reference](workbench-api.html), and ready-made scripts in the [Workbench cookbook](workbench-cookbook.html)."),

            H("When to use it"),
            UL([
                "**Questions the search can't answer at once**: pages in a space with no owner, pages with a label that haven't changed since spring, labels used on only one page.",
                "**The same change on many pages**: add or rename a label, move old meeting notes under an archive page, comment on pages that miss a section.",
                "**Reports**: a table in the output, or a CSV file to open in a spreadsheet.",
                "**Checks that run by themselves**: the same script as a step in a space automation, when a page is published or every Monday.",
            ]),
            P("For a single page, the editor is quicker. For changes no script may make (deleting pages, permissions, settings), use the wiki's own screens: Workbench offers only what the wiki's tools offer, and only what you may do."),

            H("Open the console"),
            P("The console is in the left nav under **Plugins → Workbench**. It is there only while scripts are switched on and you hold **Run scripts** (super admins and organization admins). It has four tabs: **Console**, **My scripts**, **Functions** and **My runs**."),
            P("If an administrator has stopped all scripts, the page says **An admin stopped all scripts. New runs are paused until they switch scripts back on.** and runs are refused until then."),

            H("Write and run a script"),
            SHOT("workbench-console-dry-run.png", "The Workbench console after a dry run: the script, Input, Allow changes off, the result table and the changes the script would make"),
            STEPS([
                "Write the script|Type JavaScript in **Script**. An empty console starts with a sample that lists pages labelled `draft`. End with `return` to show a result, or let the last expression be the result.",
                "Add input if the script needs it|**Input (optional)** takes JSON or text; the script reads it as `input` (parsed when it is JSON, a string otherwise).",
                "Select Dry run|Or press **Ctrl+Enter**. With **Allow changes** off, the script runs and lists what it would change, and changes nothing.",
                "Check the result and the changes|The run shows its **Result**, its **Output** (lines it logged, tables, links, files) and **Would make N changes**, one row per change.",
                "Turn on Allow changes and select Run and change the wiki|The button is red while changes are allowed. The changes it made are listed with **Put back** where they can be undone.",
            ]),
            P("Under the buttons the console shows this run's limits: *Each run: up to 30 s, 300 wiki calls and 50 changes, in a fresh sandbox.* (the numbers your administrator set). **Stop** ends your run at once. A run that finished says **Done (dry run)**, **Done**, **Failed** or **Stopped**, with its time, wiki calls and changes."),
            NOTE("A script runs top to bottom and every call returns its answer directly: no `await` is needed (top-level `await` works too). Errors are thrown; an uncaught one fails the run with its line, such as `Line 4: Error: this run may make at most 50 changes`."),
            CODE("// Pages labelled \"runbook\" in the Engineering handbook,\n// with when each last changed.\nconst pages = wiki.labels.pages('runbook', { space: 'eng' });\ntable(pages.map((p) => ({ title: p.title, updated: p.updated })));\nreturn pages.length;"),

            H("Dry run and Allow changes"),
            P("**Allow changes** is off whenever the console opens. In a dry run every reading call works normally; every call that would change the wiki is **not made**. It answers `{ done: false, dryRun: true, tool, page }` instead, and the change is listed under **Would make N changes** with what it would have been: labels added and removed, the page it would move under, a new page's title, an edit, a comment, pages archived."),
            UL([
                "A script that reads back what it just changed sees the old state in a dry run. Its counts are still right if it counts the changes it asked for.",
                "If your administrator turned off **Allow changes from user scripts**, **Allow changes** can't be turned on: the console says *Changes from user scripts are switched off; dry runs only.*",
                "A dry run still counts its wiki calls against the run's limit, and its would-be changes against the change limit.",
            ]),

            H("Output"),
            P("What a script logs and draws is shown under **Output**, in order; what it returns is shown under **Result**."),
            TABLE(["In the script", "What you see"], [
                ["`console.log(...)`, `print(...)`, `console.info`, `warn`, `error`, `debug`", "A line of output; objects are written as JSON"],
                ["`table(rows, columns)`", "A table, at most 2,000 rows shown (*N more rows not shown*). Put text, numbers or dates in cells: a page object in a cell shows as `[object Object]`, so use its `title` (and `link(page)` for a link)"],
                ["`link(page, text)`", "A link to a page"],
                ["`csv(name, rows, columns)`", "A file to download: **File: name.csv** with **Save file**, for an hour"],
                ["`progress(done, total, message)`", "A progress bar, for long runs"],
            ]),
            P("Output is held for you to read and never stored: a run's record keeps what it changed, not what it printed. The console shows up to 512 KiB of output; beyond that it is cut and says *The output was too long and was cut. Output is never stored.* A file you didn't download is gone after an hour (*No longer available*)."),

            H("My scripts"),
            P("Give a script a name in **Script name** (1 to 120 characters) and select **Save script**. **My scripts** lists your saved scripts; **Open** puts one back in the console. Saved scripts are yours alone; nobody else sees them, and a script is at most 100,000 characters. Saving again under the same name keeps the newer version."),

            H("Functions"),
            P("A function is a piece of JavaScript you write once and call from any script as `fn.name(...)`. The **Functions** tab lists yours and the ones a super admin published for everyone, and the API's built-in calls with what each does."),
            SHOT("workbench-functions.png", "The Functions tab: your functions and published ones with their state, and the built-in calls"),
            STEPS([
                "Select New function|Give it a **Name** (letters, digits and `_`, not starting with a digit; called as `fn.<name>`), a **Description** and, if you like, **Examples**.",
                "Write the function|**Function** holds one function, such as `(page) => page.title`. It can use everything a script can.",
                "Save it|It is marked **Yours only**. Use it in the console: `fn.ownerOf(page)`.",
            ]),
            UL([
                "A function runs inside the script that calls it, as the person running the script, with that run's limits. It has no access of its own.",
                "Your own function wins over a published one of the same name, in your scripts.",
                "A function is at most 50,000 characters. Each save is kept as a version.",
                "Functions that use `admin` or `http` work only in the admin console and are marked **Admin only**.",
            ]),

            H("My runs and Put back"),
            P("**My runs** lists your runs, newest first: when it started, the script's name (or *Unnamed script*), where it ran (**Console**, **Admin console**, **Automation step** or **Background job**), its status and its changes (*dry run, N would* for a dry run). **Open** shows the run's record: the script as it ran, its mode, time and calls, and the list of changes it made (a dry run's record counts the changes it would have made but doesn't list them). *A run's output isn't stored.*"),
            SHOT("workbench-console-changes.png", "A run's record in My runs: the script and the changes it made, each marked Can be put back or Can't be put back, and Put back changes"),
            P("**Put back changes** undoes what the run did, where it can:"),
            TABLE(["Change", "Put back does"], [
                ["**Labels**", "Takes off the labels it added and adds back the ones it removed"],
                ["**Move**", "Moves the page back under its old parent, at its old place. If the old parent is gone, the page stays where it is (*Its old parent page … no longer exists …, so it can't go back there. Move it by hand if you want it elsewhere.*). If the page it stood after is gone, it goes back as the first page"],
                ["**New page**", "Archives the page the run created"],
                ["**Edit**, **Comment**, **Archive**, **Outside request**", "Nothing: these are marked **Can't be put back**. Restore an edited page from its [versions](page-history-and-versions.html), delete a comment by hand, and restore archived pages from the space"],
            ]),
            P("You can put back the changes of your own runs; super admins can put back anyone's. Put back runs as you, so it needs the same access the change needed, and it is recorded in the audit log."),

            H("What a script can and can't do"),
            UL([
                "It acts **as you**, with your permissions, your spaces and your space roles. It can't reach a space you can't open, and every change is recorded as yours, marked `via: plugin:workbench` in the audit log and the page's history.",
                "It talks only to the wiki, through the [API](workbench-api.html). There is no network, file system, `fetch`, `setTimeout` or `require`. Super admins' scripts may also call outside services an administrator allowed.",
                "Each run starts in a new, empty sandbox: nothing is left over from earlier runs.",
                "The wiki's own limits still apply: a script can't publish more pages a minute than you could. See [Limits](workbench-setup.html#limits).",
            ]),
        ])),

    # ------------------------------------------------------------------ workbench-api
    ("workbench-api", dict(
        label="Workbench API", title="Workbench API reference", icon="book",
        desc="Every call a Workbench script can make: pages, labels, comments, spaces, attachments, output, utilities, functions, and the admin-only people, audit, batch and http.fetch",
        keywords=["workbench api", "workbench reference", "wiki.pages", "wiki.labels", "wiki.comments", "wiki.spaces", "wiki.attachments", "wiki.call",
                  "wiki.me", "util.dates", "util.text", "util.markdown", "util.csv", "table", "csv", "progress", "fn", "admin.people", "admin.audit",
                  "admin.batch", "admin.spaces", "http.fetch", "error codes", "page id", "script api"],
        blocks=[
            P("Everything a Workbench script can call. Every call is **synchronous** and returns plain objects; errors are thrown as `Error` objects with a `code`. Calls marked **admin only** exist only in the [admin console](workbench-admin-console.html) and in super admins' background jobs."),

            H("Pages are named by their id"),
            P("A page's id is its space key, a slash and its own id, such as `eng/7bb77a63-fb21-4492-a8b9-561468ceab87`. Every call that returns pages gives it as `id`. Wherever a call takes a page, you can pass the id or the page object itself (it uses its `id`). Anything else fails with `invalid`: *a page is named by its id, such as \"OPS/1a2b3c\" (got …)*."),
            P("A page in a list looks like this; `wiki.pages.get` adds more:"),
            CODE("{\n  id: 'eng/7bb77a63-fb21-4492-a8b9-561468ceab87',\n  title: 'Deploy the API',\n  space: 'eng',\n  space_name: 'Engineering handbook',\n  link: '/spaces/eng/pages/7bb77a63-fb21-4492-a8b9-561468ceab87',\n  updated: '2026-12-12'      // the day it was last published\n}"),

            H("Errors"),
            P("Catch an error to carry on, or let it end the run. `e.code` says what happened; `e.message` is the wiki's own sentence."),
            TABLE(["Code", "When"], [
                ["`not_found`", "The page, space, version or attachment doesn't exist, or you can't see it"],
                ["`permission_denied`", "You may see it but not do this"],
                ["`refused`", "The wiki refused the call: a missing word in a search, a write budget used up (*Too many requests …*), a page in a state that doesn't allow it"],
                ["`invalid`", "A wrong argument: not a page id, not a date"],
                ["`limit`", "The run reached one of its limits: *this run may make at most N wiki calls* or *… N changes*. Not worth catching: the next call fails the same way"],
                ["`stopped`", "The run was stopped (**Stop**, **Stop all scripts**, or scripts were switched off)"],
                ["`invalid` with *wiki_script_calls_paced*", "More than 1,200 wiki calls a minute from your scripts: *wiki_script_calls_paced: Too many wiki calls this minute; slow down*. Wait and try again"],
                ["`not_allowed`", "`http.fetch` to a host that isn't allowed"],
            ]),
            CODE("try {\n  wiki.labels.add('eng/7bb77a63-fb21-4492-a8b9-561468ceab87', 'reviewed');\n} catch (e) {\n  if (e.code === 'permission_denied') console.warn('Not mine to label');\n  else throw e;\n}"),

            H("wiki.me()"),
            P("Who the script runs as. Returns `{ id, name, role, email, orgId, superAdmin }`; `role` is `super_admin`, `org_admin` or `member`."),
            CODE("const me = wiki.me();\nreturn me.name + ' (' + me.role + ')';"),

            H("wiki.pages"),
            TABLE(["Call", "Returns"], [
                ["`get(id, { sections })`", "One page: `id`, `title`, `space`, `space_name`, `link`, `status`, `path` (the titles above it, when it has a parent), `labels` (when it has some), `updated`, `version` and `text`, its published text as Markdown. A long page comes as an `outline` (`{ number, heading, tokens }` per section) with its first section in `sections` (`{ number, text }`) and a `part` note; pass `sections: [2, 3]`, numbers from the outline, to read those. A page that was never published has no text and a `note` saying so"],
                ["`search(query, { space, spaces, label, labels, types, updatedAfter, by, limit })`", "Pages whose title or text has the words, newest matches first. `space`/`spaces` (keys), `label`/`labels`, `types` (`page`, `blogpost`), `updatedAfter` (a date), `by` (a person's id: pages they created or changed). Each has `excerpt`. 100 results by default, `limit` up to 5,000. **The query needs at least one word**: to list pages by label alone, use `wiki.labels.pages`"],
                ["`tree(root, depth)`", "The page tree under `root`: a space key for the whole space, or a page id. `depth` 1 to 10 (1 by default). Each node is `{ id, title, link, kind, status, children }`; a node at the last level with pages under it has `hasChildren: true` instead"],
                ["`versions(id)`", "The page's published versions, newest first: number, date, note and who published it (up to 1,000)"],
                ["`version(id, number)`", "One earlier version, with its text"],
                ["`links(id)`", "The links on the page, to other pages and outside; a link to a page that is gone or that you can't read has `readable: false`"],
                ["`backlinks(id, limit)`", "Pages that link to this one (500 by default)"],
                ["`create({ space, title, content, parent })`", "**Change.** Creates a page as a **draft** (not published), under `parent` if given. Returns the wiki's answer with the new `page`. Publish it with `update`"],
                ["`update(id, { content, title, section, publish, note })`", "**Change.** Replaces the page's text (Markdown) or one `section` of it, or its `title`, and publishes it (`publish: false` keeps it a draft). `note` is the version note (*Changed by a script* by default). `update(id, 'text')` replaces the whole text"],
                ["`move(id, parent, { after, last })`", "**Change.** Moves the page under `parent` (a page id; none: the space's top level), after the page `after`, or `last: true` to put it at the end"],
                ["`archive(ids)`", "**Change.** Archives one page or a list of pages of one space"],
            ]),
            CODE("// Find runbooks without an Owner heading.\nconst headingsOf = (page) => (page.outline || []).map((s) => s.heading)\n  .concat(util.markdown.headings(page.text || '').map((h) => h.text));\nconst runbooks = wiki.labels.pages('runbook', { space: 'eng' });\nconst missing = runbooks.filter((p) => !headingsOf(wiki.pages.get(p.id)).includes('Owner'));\ntable(missing, ['title', 'updated']);"),
            CODE("// Search: words are required; filters narrow it.\nconst found = wiki.pages.search('deploy', { space: 'eng', updatedAfter: '2026-06-01', limit: 20 });\nreturn found.map((p) => p.title);"),
            CODE("// The tree of a space, two levels deep.\nconst top = wiki.pages.tree('eng', 2);\nfor (const p of top) print(p.title, '→', (p.children || []).map((c) => c.title).join(', '));"),
            CODE("// Create a page and publish it.\nconst made = wiki.pages.create({ space: 'eng', title: 'Q4 review', content: '# Summary\\n\\nTo do.', parent: 'eng/a2f6d0e8-d86d-4aaf-9369-dbab17557b52' });\nif (made.dryRun) return 'Would create the page'; // a dry run creates nothing, so there is no id\nwiki.pages.update(made.page.id, { content: '# Summary\\n\\nWritten by a script.' });\nreturn made.page.id;"),
            CODE("// Change one section, move a page, archive pages.\nwiki.pages.update('eng/7bb77a63-fb21-4492-a8b9-561468ceab87', { section: 'Owner', content: 'Priya Raman' });\nwiki.pages.move('eng/64949663-542f-41f2-b88c-95880d17f808', 'eng/2ba91bd6-7380-4484-ac2a-cc7188423c42', { last: true });\nwiki.pages.archive(['eng/5ded6b13-75ea-4665-b1e2-5d41dd7960f3']);"),
            NOTE("`create` makes a **draft**. Reading it back with `get` says it has no published version yet, and it doesn't show in searches or label lists until it is published. Call `update` on it to publish."),

            H("wiki.labels"),
            TABLE(["Call", "Returns"], [
                ["`list(id)`", "The page's labels, as a list of names"],
                ["`pages(label, { space, limit })`", "Pages with the label, in one space or all you can see (500 by default, up to 5,000)"],
                ["`all({ prefix, space })`", "Labels that start with `prefix`, or the labels a space suggests. Give one of them: with neither it fails with *give label, prefix or space*"],
                ["`add(id, labels)`", "**Change.** Adds a label or a list of labels"],
                ["`remove(id, labels)`", "**Change.** Takes labels off"],
                ["`set(id, labels)`", "**Change.** Makes the page's labels exactly these, in one change. Returns `{ unchanged: true }`, and changes nothing, when they already are"],
            ]),
            CODE("// Add \"onboarding\" to every page under Onboarding.\nconst top = wiki.pages.tree('eng', 2).find((p) => p.title === 'Onboarding');\nfor (const p of top.children || []) wiki.labels.add(p.id, 'onboarding');"),

            H("wiki.comments"),
            TABLE(["Call", "Returns"], [
                ["`list(id, { state })`", "The page's comment threads; `state` is `open`, `resolved` or `all` (the default)"],
                ["`add(id, text, { thread })`", "**Change.** Adds a comment, or a reply to `thread`"],
            ]),
            CODE("wiki.comments.add('eng/7bb77a63-fb21-4492-a8b9-561468ceab87', 'This runbook needs a Rollback section.');"),

            H("wiki.spaces"),
            TABLE(["Call", "Returns"], [
                ["`list({ query, starred })`", "Spaces you can see: `key`, `name`, `description`, `visibility`, `link`"],
                ["`get(key)`", "One space, with `page_count`, `your_role`, `you_can_edit_pages` and its `recently_changed` pages"],
            ]),
            CODE("return wiki.spaces.list().map((s) => s.key + ': ' + s.name);"),

            H("wiki.attachments"),
            TABLE(["Call", "Returns"], [
                ["`list(id)`", "The page's attachments"],
                ["`get(id, attachmentId, { part })`", "One attachment and the text the wiki can read from it, in parts for long files"],
            ]),
            CODE("const files = wiki.attachments.list('eng/eacd37cc-25d8-4c7b-9b3f-da8725b80583');\ntable(files);"),

            H("wiki.call(tool, args)"),
            P("Calls any other wiki tool by its name with its arguments, the same tools [Kee](kee-tools.html) uses, as you. A tool that may change something is treated as a change (dry runs list it and don't call it). Tools for administrators answer *… works only in the admin console* in the console."),
            CODE("// Labels in one call: add one, remove another.\nwiki.call('set_page_labels', { page_id: 'eng/7bb77a63-fb21-4492-a8b9-561468ceab87', add: ['runbook'], remove: ['draft'] });"),

            H("Output"),
            TABLE(["Call", "What it does"], [
                ["`console.log(...)`, `console.info`, `console.warn`, `console.error`, `console.debug`, `print(...)`", "Writes a line of output"],
                ["`table(rows, columns)`", "Shows rows as a table; returns the number of rows. Columns are the rows' keys unless you list them. Cells show text, numbers and dates; objects in a cell don't show usefully (a page shows as `[object Object]`), so put its `title` in the cell"],
                ["`link(page, text)`", "Shows a link to a page"],
                ["`csv(name, rows, columns)`", "Offers the rows as a CSV file to download (`.csv` is added to the name). Cells that a spreadsheet would read as a formula get a leading `'`. Files work only in the console and the admin console, not in automation steps"],
                ["`progress(done, total, message)`", "Shows progress, in the console and in background jobs"],
            ]),
            CODE("const pages = wiki.labels.pages('adr');\ncsv('decisions', pages.map((p) => ({ title: p.title, updated: p.updated, link: p.link })));"),

            H("Utilities"),
            TABLE(["Call", "Returns"], [
                ["`util.dates.now()`", "Now, as an ISO date and time"],
                ["`util.dates.parse(d)`", "A date or time as ISO; fails with `invalid` for something that isn't a date"],
                ["`util.dates.day(d)`", "The day, `YYYY-MM-DD` (today without `d`)"],
                ["`util.dates.addDays(d, n)`", "`d` plus `n` days (negative to go back)"],
                ["`util.dates.daysSince(d)`", "Whole days from `d` until now"],
                ["`util.dates.before(a, b)`", "Whether `a` is before `b`"],
                ["`util.text.words(s)`", "The words, in lower case"],
                ["`util.text.slug(s)`", "A slug: `Deploy the API` → `deploy-the-api`"],
                ["`util.text.truncate(s, n)`", "At most `n` characters, with `…`"],
                ["`util.text.contains(s, part)`", "Whether `s` contains `part`, ignoring case"],
                ["`util.markdown.headings(md)`", "The headings: `{ level, text }`"],
                ["`util.markdown.links(md)`", "The links: `{ text, href }`"],
                ["`util.markdown.sections(md)`", "Each heading's text under it, by heading"],
                ["`util.markdown.table(rows, columns)`", "A Markdown table, for a page you write"],
                ["`util.markdown.escape(s)`", "Text with Markdown characters escaped"],
                ["`util.csv(rows, columns)`", "Rows as CSV text, without offering a file"],
            ]),
            CODE("const page = wiki.pages.get('eng/7bb77a63-fb21-4492-a8b9-561468ceab87');\nreturn {\n  age: util.dates.daysSince(page.updated),\n  headings: util.markdown.headings(page.text).map((h) => h.text),\n};"),

            H("fn"),
            P("`fn.<name>` is a function from the library: your own, then the published ones (your own wins when both have the name). A function is compiled when a script first uses it. See [Functions](workbench.html#functions) and [Publish functions](workbench-admin-console.html#publish-functions)."),
            CODE("// A function saved as fn.stale: (page, days) => util.dates.daysSince(page.updated) > (days || 365)\nreturn wiki.labels.pages('runbook').filter((p) => fn.stale(p, 180));"),

            H("Admin only"),
            P("These exist only in the admin console and super admins' background jobs; in the console `admin` and `http` aren't defined (*ReferenceError: admin is not defined*). They still act as the super admin running them, with the audit log recording every change."),
            TABLE(["Call", "Returns"], [
                ["`admin.people.list({ query, status, limit })`", "People: `id`, `name`, `email`, `role`, `status`, `directory`, `last_sign_in` (1,000 by default)"],
                ["`admin.people.get(id)`", "One person, with their groups"],
                ["`admin.people.groups(id)`", "One person's groups"],
                ["`admin.spaces.all({ status })`", "Every space, including ones you aren't a member of"],
                ["`admin.spaces.permissions(key)`", "Who has which role in a space: `members` and counts `by_role`"],
                ["`admin.audit.search({ action, actor, resourceType, resourceId, since, limit })`", "Audit log entries, newest first (200 by default, up to 5,000). `actor` is a person's id, `since` a date"],
                ["`admin.batch(items, f, { label })`", "Runs `f(item, i)` for each item and shows progress; an item that fails is recorded and the rest carry on. Returns `{ done, failed: [{ item, error }] }`. A limit or a stop still ends the run"],
                ["`http.fetch(url, { method, headers, body })`", "Calls an outside https service on the allowed hosts. Returns `{ status, ok, headers, truncated, text(), json() }`. See [Outside services](workbench-admin-console.html#outside-services)"],
            ]),
            CODE("// People who haven't signed in for 90 days.\nconst cutoff = util.dates.addDays(util.dates.now(), -90);\nconst idle = admin.people.list({ status: 'active' })\n  .filter((p) => !p.last_sign_in || util.dates.before(p.last_sign_in, cutoff));\ntable(idle, ['name', 'last_sign_in']);"),
            CODE("// What Workbench runs started today.\nreturn admin.audit.search({ action: 'plugin.workbench:run.started', since: util.dates.day(), limit: 50 }).length;"),
            CODE("// Relabel with a report of what failed.\nconst pages = wiki.labels.pages('wip');\nconst r = admin.batch(pages, (p) => wiki.call('set_page_labels', { page_id: p.id, add: ['draft'], remove: ['wip'] }), { label: 'Relabelling' });\nreturn r;"),
            CODE("const r = http.fetch('https://api.github.com/repos/octocat/hello-world');\nreturn r.ok ? r.json().stargazers_count : r.status;"),

            H("Limits on calls"),
            UL([
                "Every call through `wiki`, `admin` and `http` counts as one wiki call (a list that pages through results counts each page of results). Calls that change something also count as a change. The limits per run are in [Limits](workbench-setup.html#limits).",
                "Wiki calls are paced at **1,200 a minute per person**, across all of a person's runs.",
                "The wiki's own budgets for changes apply as if you made them by hand, per person: publishing (about 30 a minute, 10 at once), comments (30 a minute, 15 at once) and labels (60 a minute, 20 at once). Over a budget a call fails with `refused`: *Too many requests … Wait N seconds, then try once more; do not loop.* Dry runs don't use these budgets.",
            ]),
        ])),

    # ------------------------------------------------------------------ workbench-automations
    ("workbench-automations", dict(
        label="Script steps", title="Script steps in automations", icon="zap",
        desc="Run a script and Script check in space automations, their settings, input and outputs, background runs, and the eight Workbench templates",
        keywords=["script step", "run a script", "script check", "workbench templates", "automation script", "check required sections", "label by title",
                  "owner left", "space summary", "broken links report", "orphan pages", "archive old meeting notes", "bulk relabel", "input.page", "input.value",
                  "run in the background", "from plugins"],
        blocks=[
            P("With Workbench active, [space automations](automate-a-space.html) get two steps that run JavaScript, and eight templates built on them. A space admin builds them in **Space settings → Automations**; they're listed under **From plugins** in the **+** menu."),
            TABLE(["Step", "What it is"], [
                ["**Run a script**", "An action: runs a script that can read and change pages of the automation's space. What it returns goes to later steps"],
                ["**Script check**", "A condition: runs a read-only script; true or false decides which way the automation goes"],
            ]),
            P("**Needs:** Workbench active, with **Let people run scripts** and **Script steps in automations** both on (see [Set up Workbench](workbench-setup.html)), and an owner who holds **Run scripts**."),

            H("How a script step runs"),
            UL([
                "**As the automation's owner**, with the owner's access, like the automation's other steps. The owner must still hold **Run scripts** when it runs.",
                "**In the automation's own space only.** The script can't read or change another space: a call outside it fails with *this script works only in the space ENG*, and tools that reach across spaces aren't offered (*… isn't available to a script tied to one space*).",
                "**The script is copied into the step** when the automation is saved. What runs is what the space admin saw and saved; changing a function in the library doesn't change saved steps' scripts (functions are still called by name when they run).",
                "In a fresh sandbox, like a console run, with the step limits: 100 wiki calls and 25 changes by default (see [Limits](workbench-setup.html#limits)). There is no dry run: a step's changes are made.",
            ]),
            SHOT("workbench-automation-step.png", "A Run a script step in the automation builder: the script, Page, Space, Input, time limit and Run in the background"),

            H("Run a script"),
            TABLE(["Setting", "Default", "What it does"], [
                ["**Script**", "—", "The JavaScript. Required"],
                ["**Page**", "`{{space.key}}/{{page.id}}`", "A page id, passed as `input.page`: the page the automation started for. Empty for schedules and other triggers without a page, or pick one"],
                ["**Space**", "`{{space.key}}`", "This automation's space; the script can't reach others. Anything else fails the step: *A script step works only in its automation's own space*"],
                ["**Input**", "—", "Text or JSON passed as `input.value`, such as `{{payload.user_id}}`"],
                ["**Time limit (seconds)**", "5", "Up to 30"],
                ["**Run in the background**", "Off", "For long work, up to 30 minutes. The step ends at once and later steps get only the job's id (`job`)"],
            ]),
            P("The script reads:"),
            TABLE(["Value", "What it is"], [
                ["`input.page`", "The page id from **Page**, or `null`"],
                ["`input.space`", "The space key"],
                ["`input.value`", "**Input**: parsed when it is a JSON object or list, otherwise text"],
                ["`input.automation`, `input.run`", "The automation's and the run's ids"],
            ]),
            P("What the script returns is the step's result. Later steps read it as `{{steps.<step>.<output>}}`:"),
            TABLE(["Output", "What it holds"], [
                ["`result`", "The whole result (the outputs together fit in 16 KiB)"],
                ["`text`", "The result as text, up to 2,000 characters"],
                ["`ok`", "The result's `ok` member if it has one, otherwise whether the result is truthy"],
                ["`count`", "The result's `count`, the length of a returned list, a returned number, or the number of `items`"],
                ["`items`", "A returned list, or the result's `items`"],
                ["`missing`, `pages`, `message`", "The result's members of that name"],
                ["`job`", "The background job's id, with **Run in the background**"],
            ]),
            CODE("// A Run a script step: count the page's words and report.\nconst page = wiki.pages.get(input.page);\nconst words = util.text.words(page.text).length;\n({ ok: words >= 50, count: words, message: page.title + ' has ' + words + ' words.' })"),
            P("A step can raise the triggers its changes cause (page created, published, moved, labels changed, changed, comment added), like the wiki's own steps; a trigger a step raises never starts the automation that ran it."),

            H("Script check"),
            TABLE(["Setting", "Default", "What it does"], [
                ["**Script**", "—", "Read-only JavaScript. Its result decides: a truthy result, or an object whose `ok` is truthy, takes the **then** branch"],
                ["**Page**, **Space**, **Input**", "As for Run a script", "As for Run a script"],
                ["**Time limit (ms)**", "500", "Up to 2,000"],
            ]),
            CODE("// A Script check: is this page labelled runbook and older than 180 days?\nconst page = wiki.pages.get(input.page);\n(page.labels || []).includes('runbook') && util.dates.daysSince(page.updated) > 180"),

            H("Background runs"),
            P("With **Run in the background** the script runs as a job of up to 30 minutes, with up to 20,000 wiki calls and 1,000 changes (or the **Background jobs** settings, if lower). The step itself only starts it, and later steps get `job`. The job shows in the owner's **My runs** as a **Background job**, with its changes and **Put back**."),

            H("When a step fails"),
            TABLE(["The run log says", "Why"], [
                ["**Scripts are switched off**", "**Let people run scripts** or **Script steps in automations** is off, or the owner no longer holds **Run scripts**"],
                ["**Scripts are switched off: an admin stopped all scripts**", "A super admin used **Stop all scripts**"],
                ["**The step has no script**", "**Script** is empty"],
                ["**This step needs its automation's space ({{space.key}})**", "**Space** was emptied"],
                ["**The script failed: Line N: …**", "The script threw an error; the line says where"],
                ["**This step already made changes in an earlier try; it won't repeat them**", "A step that changed something and then failed isn't retried, so its changes aren't made twice"],
                ["**Workbench couldn't start the background run: …**", "The background job couldn't start, for example because the owner already has three jobs running"],
                ["**plugin limit reached**", "The plugin's calls a minute or a day ran out (see [Automation steps](plugins.html#automation-steps))"],
            ]),

            H("Templates"),
            P("Workbench adds eight ready-made automations to the template gallery (**Browse all templates**), among the others under their kind (**Pages**, **People**, **Schedules**); their cards say **workbench** where the others name their trigger. Each copies its script into a **Run a script** step, so you see and can change exactly what it runs. Templates that write a report need a page picked first: the builder outlines the step until you do."),
            SHOT("workbench-templates.png", "The template gallery with Workbench's eight templates, each card marked workbench"),
            TABLE(["Template", "When", "What it does", "Set before saving"], [
                ["**Check required sections**", "A page is published", "Looks for the headings *Owner* and *Summary* and, if any is missing, comments *This page needs these sections: …*", "The headings, in the script's `required` list"],
                ["**Label by title**", "A page is created", "Adds labels from words in its title: *RFC* → `rfc`, *Runbook* → `runbook`, *Postmortem* or *Post-mortem* → `postmortem`, *ADR* → `adr`", "The words and labels, in the script's `rules`"],
                ["**Owner left**", "Someone leaves the space", "Finds pages they created or changed (searching the words of the space's page titles) and notifies the space admins: *Pages of someone who left {space}*. Runs for up to 30 seconds", "Nothing"],
                ["**Space summary**", "Fridays at 16:00", "Counts all pages, new and changed this week, and not changed for a year, and writes the table on a dashboard page. In the background", "The dashboard page (**Page**)"],
                ["**Broken links report**", "Mondays at 6:00", "Writes a report page listing links to pages that are gone. In the background", "The report page (**Page**)"],
                ["**Orphan pages**", "The 1st of each month at 6:00", "Lists pages below the top level that no other page links to, on a report page. In the background", "The report page (**Page**)"],
                ["**Archive old meeting notes**", "The 1st of each month at 5:00", "Moves pages labelled `meeting-notes` that haven't changed for 90 days under an Archive page. In the background", "The Archive page (**Page**); the label in **Input**"],
                ["**Bulk relabel**", "Run by hand", "Renames a label on every page of the space: **Input** is the old and the new label, such as `draft wip`. In the background", "**Input**"],
            ]),
            P("Schedules use the space's time zone, as for any scheduled automation. A super admin can hide any of these templates in every space under **Settings → Space automations → Templates offered**, where plugin templates are listed under **From the plugin workbench** (see [Space automations](space-automations.html))."),
            NOTE("**Owner left** finds pages by searching the words of page titles in the space, filtered to the person (the search needs words). A page whose title shares no common word with others in the space can be missed."),
        ])),

    # ------------------------------------------------------------------ workbench-cookbook
    ("workbench-cookbook", dict(
        label="Workbench cookbook", title="Workbench cookbook", icon="list",
        desc="Ready-to-run Workbench scripts: stale pages, bulk labels, a space report as CSV, required sections, archiving, and more",
        keywords=["workbench examples", "script examples", "cookbook", "stale pages", "bulk label", "csv export", "space report", "required sections",
                  "archive old pages", "rename label", "pages without labels", "recipes"],
        blocks=[
            P("Scripts to copy into the [console](workbench.html), change and run. Each starts with a dry run: check the changes it would make, then turn on **Allow changes**. Replace `eng` with your space's key."),

            H("Find stale pages"),
            P("Pages in a space that nobody has published in a year, oldest first, as a table."),
            CODE("const flat = (list) => list.flatMap((p) => [p].concat(flat(p.children || [])));\nconst cutoff = util.dates.addDays(util.dates.now(), -365).slice(0, 10);\nconst stale = [];\nfor (const node of flat(wiki.pages.tree('eng', 10))) {\n  const page = wiki.pages.get(node.id);\n  if (page.updated < cutoff) stale.push({ title: page.title, updated: page.updated, labels: (page.labels || []).join(', ') });\n}\nstale.sort((a, b) => a.updated.localeCompare(b.updated));\ntable(stale);\nreturn stale.length + ' stale pages';"),
            P("Each page is one wiki call: a space of more than about 300 pages needs the [admin console](workbench-admin-console.html) or a background job, or a narrower start (a page id instead of the space key)."),

            H("Label pages in bulk"),
            P("Add a label to every page under a parent page. `set` would replace all labels; `add` keeps the others."),
            CODE("const parent = 'eng/3caecd39-3a97-4c81-8649-0d17478e9503'; // Runbooks\nconst flat = (list) => list.flatMap((p) => [p].concat(flat(p.children || [])));\nconst pages = flat(wiki.pages.tree(parent, 10));\nlet n = 0;\nfor (const p of pages) {\n  if (!wiki.labels.list(p.id).includes('runbook')) {\n    wiki.labels.add(p.id, 'runbook');\n    n++;\n  }\n}\nreturn n + ' pages labelled';"),
            P("A run may make 50 changes in the console by default. Run it again for the rest: pages already labelled are skipped. The wiki lets one person add labels about 60 times a minute, 20 at once; past that a call fails with *Too many requests*, so long runs belong in a background job."),

            H("Rename a label"),
            CODE("const from = 'wip', to = 'draft';\nconst pages = wiki.labels.pages(from, { space: 'eng' });\nfor (const p of pages) wiki.call('set_page_labels', { page_id: p.id, add: [to], remove: [from] });\nreturn pages.length;"),
            P("One call per page changes both labels. The **Bulk relabel** [template](workbench-automations.html#templates) does the same as a space automation, in the background."),

            H("Export a space report as CSV"),
            P("Every page of a space with its path, labels, version and last change, as a file to open in a spreadsheet."),
            CODE("const flat = (list) => list.flatMap((p) => [p].concat(flat(p.children || [])));\nconst rows = flat(wiki.pages.tree('eng', 10)).map((node) => {\n  const p = wiki.pages.get(node.id);\n  return { title: p.title, path: (p.path || []).join(' / '), labels: (p.labels || []).join(' '), version: p.version, updated: p.updated, link: p.link };\n});\ncsv('eng-report', rows, ['title', 'path', 'labels', 'version', 'updated', 'link']);\nreturn rows.length + ' pages';"),
            P("Select **Save file** under the output within the hour. In the admin console, `admin.spaces.all()` gives every space, for a report across them."),

            H("Check required sections"),
            P("Runbooks that miss one of the sections every runbook needs, with what is missing. Add a comment to each with **Allow changes** on."),
            CODE("const required = ['Summary', 'Owner', 'Rollback'];\nconst report = [];\nfor (const p of wiki.labels.pages('runbook', { space: 'eng' })) {\n  const page = wiki.pages.get(p.id);\n  const have = (page.outline || []).map((s) => s.heading)\n    .concat(util.markdown.headings(page.text || '').map((h) => h.text))\n    .map((h) => h.trim().toLowerCase());\n  const missing = required.filter((r) => !have.includes(r.toLowerCase()));\n  if (missing.length) {\n    report.push({ title: page.title, missing: missing.join(', ') });\n    wiki.comments.add(p.id, 'This runbook needs these sections: ' + missing.join(', ') + '.');\n  }\n}\ntable(report);"),
            P("To check every page when it is published, use the **Check required sections** [template](workbench-automations.html#templates) instead."),

            H("Pages without labels"),
            CODE("const flat = (list) => list.flatMap((p) => [p].concat(flat(p.children || [])));\nconst bare = flat(wiki.pages.tree('eng', 10)).filter((n) => wiki.labels.list(n.id).length === 0);\ntable(bare.map((n) => ({ title: n.title, id: n.id })));\nbare.forEach((n) => link(n));"),

            H("Move old meeting notes"),
            CODE("const archive = 'eng/2ba91bd6-7380-4484-ac2a-cc7188423c42'; // the page to move them under\nconst before = util.dates.addDays(util.dates.now(), -90).slice(0, 10);\nlet moved = 0;\nfor (const p of wiki.labels.pages('meeting-notes', { space: 'eng' })) {\n  if (p.updated < before && p.id !== archive) {\n    wiki.pages.move(p.id, archive, { last: true });\n    moved++;\n  }\n}\nreturn moved;"),
            P("Moves can be put back: **Put back changes** returns each page to its old place."),

            H("Who changed a page, version by version"),
            CODE("const id = 'eng/7bb77a63-fb21-4492-a8b9-561468ceab87';\ntable(wiki.pages.versions(id));"),
        ])),

    # ------------------------------------------------------------------ workbench-troubleshooting
    ("workbench-troubleshooting", dict(
        label="Workbench troubleshooting", title="Workbench troubleshooting and FAQ", icon="help",
        desc="What Workbench's messages mean and what to do, and answers to common questions about scripts",
        keywords=["workbench error", "script failed", "ran out of time", "ran out of memory", "too many requests", "scripts are switched off",
                  "run scripts permission", "query needs at least one word", "workbench faq", "runner can't be reached", "put back", "draft"],
        blocks=[
            H("The console isn't there"),
            UL([
                "**No Workbench under Plugins:** scripts are switched off (**Let people run scripts** is off by default), you don't hold **Run scripts**, the plugin isn't installed or active, or the licence is below Pro. Ask an administrator; see [Set up Workbench](workbench-setup.html).",
                "**You don't have the Run scripts permission.** Only super admins and organization admins hold it in this release.",
                "**The admin console is for super admins.** **Settings → Workbench** is the admin console; use **Plugins → Workbench** instead.",
                "**An admin stopped all scripts. New runs are paused until they switch scripts back on.** A super admin used **Stop all scripts**; wait for them to switch scripts back on.",
            ]),

            H("Messages when you run a script"),
            TABLE(["Message", "What to do"], [
                ["*Write a script first.*", "**Script** is empty"],
                ["*A script is at most 100,000 characters.*", "Move parts into [functions](workbench.html#functions)"],
                ["*You already have a script running; wait for it to end.*", "One run at a time in the console (two in the admin console). Wait, or select **Stop**"],
                ["*Changes from user scripts are switched off; use Dry run.*", "Your administrator allows only dry runs"],
                ["*Too many calls right now; try again in a minute.* / *Too many runs started; try again in a minute.*", "You started more than 30 runs in a minute"],
                ["*The script ran out of time*", "It took longer than its seconds (30 at most in the console). Do less per run, or use a background job in the admin console"],
                ["*The script ran out of memory*", "It kept too much at once (about 40 MiB in the console). Keep only the fields you need (ids, titles, dates), not whole pages, in lists"],
                ["*The script was stopped*", "You selected **Stop**, or a super admin stopped all scripts"],
                ["*The script was stopped: scripts were switched off*", "An administrator switched scripts off while it ran"],
                ["*The script waited for something that never happened*", "A promise never settled. Scripts have no timers: don't wait on `setTimeout` or a promise nothing resolves"],
                ["*Line N: TypeError: not a function*", "A misspelt call, such as `wiki.search` for `wiki.pages.search`. The [Functions](workbench.html#functions) tab lists the built-in calls"],
                ["*Line N: Error: this run may make at most N wiki calls* (or *changes*)", "The run reached its limit. What it changed so far stays changed; run it again for the rest, or narrow it"],
                ["*query needs at least one word*", "`wiki.pages.search` needs words. To list pages by label, use `wiki.labels.pages`; for a whole space, `wiki.pages.tree`"],
                ["*give label, prefix or space*", "`wiki.labels.all` needs a `prefix` or a `space`"],
                ["*a page is named by its id, such as \"OPS/1a2b3c\" (got …)*", "Pass a page's `id` (space key, slash, id) or the page object, not its title"],
                ["*Too many requests This person's budget for this kind of change is used up for the moment. Nothing was changed. Wait N seconds, then try once more; do not loop.*", "The wiki's per-person budget for publishing, comments or labels. Change fewer pages per run, or run it in the background in the admin console, where `admin.batch` carries on past single failures"],
                ["*wiki_script_calls_paced: Too many wiki calls this minute; slow down*", "More than 1,200 wiki calls a minute across your runs"],
                ["*ReferenceError: admin is not defined* / *http is not defined*", "`admin` and `http` exist only in the admin console"],
                ["*list_people works only in the admin console* (or another tool)", "An administrator's tool called by `wiki.call` in the console"],
                ["*the dedicated plugin runner can't be reached; ask an administrator (the plugin's run mode is set to the runner)*", "Scripts are set to run on the dedicated runner and it is down. See [The dedicated runner](workbench-runner.html#when-the-runner-is-down)"],
                ["*the server is busy running other scripts; try again*", "Every script slot on the server is in use"],
                ["*the plugin is paused after repeated failures; try again in a minute*", "The plugin failed several times in a row on this server and is paused for a minute"],
                ["*the server running it stopped*", "The server restarted during the run. Run it again"],
            ]),

            H("Put back didn't undo everything"),
            P("Only labels, moves and new pages can be put back. Edits, comments, archived pages and outside requests are marked **Can't be put back**: restore an edited page from its [versions](page-history-and-versions.html), and archived pages from the space. A move whose old parent is gone stays where it is, and the run says so."),

            H("A page I created isn't found"),
            P("`wiki.pages.create` makes a **draft**: it has no published version, no text to read, and doesn't show in searches or label lists. Publish it with `wiki.pages.update(id, { content })`."),

            H("FAQ"),
            TABLE(["Question", "Answer"], [
                ["Can a script see pages I can't?", "No. It runs as you, with your permissions and space roles. A step runs as its automation's owner, in its own space only."],
                ["Can a script delete pages?", "No. It can archive them; archived pages can be restored from the space."],
                ["Is my output kept?", "No. Run records keep who ran what, when, the script and what it changed, for 30 days by default. The output is held only until you read it, at most 15 minutes, and files for an hour."],
                ["Who can see my scripts and runs?", "Your saved scripts and unpublished functions are yours alone. Super admins see everyone's run records under **Run history**."],
                ["Can members run scripts?", "Not in this release: **Run scripts** is held by super admins and organization admins."],
                ["Can a script call another website?", "Only in the admin console, and only hosts an administrator listed. See [Outside services](workbench-admin-console.html#outside-services)."],
                ["Can I use npm packages?", "No. Scripts have the [API](workbench-api.html), the JavaScript language and your functions, nothing else."],
                ["Does a dry run touch the wiki?", "It reads; it never changes. Calls that would change something are listed and skipped."],
                ["What happens to my scripts when my account is erased?", "Your scripts, unpublished functions and run records are deleted. Functions a super admin published stay, without your name."],
                ["Which JavaScript is it?", "Modern JavaScript in the QuickJS engine. No browser or Node.js objects such as `window`, `fetch`, `setTimeout` or `require`."],
            ]),
        ])),
]

# Admin guide pages (admin/).
WORKBENCH_ADMIN = [
    # ------------------------------------------------------------------ workbench-setup
    ("workbench-setup", dict(
        label="Set up Workbench", title="Set up Workbench", icon="settings",
        desc="Install Workbench, switch scripts on, decide who runs them, every setting with its default, the limits, Stop all scripts, how runs are isolated and what is recorded",
        keywords=["workbench setup", "install workbench", "let people run scripts", "run scripts permission", "administer workbench", "workbench settings",
                  "where scripts run", "same runtime", "sandboxed", "dedicated runner", "limits", "quotas", "stop all scripts", "isolation", "security",
                  "audit", "run records", "retention", "allow changes from user scripts", "script steps in automations"],
        blocks=[
            P("[Workbench](workbench.html) runs JavaScript against the wiki: a console for people you allow, an admin console for super admins, and script steps in space automations. This page is for the administrator who installs and runs it."),
            P("**Licence:** Pro or higher, as for every plugin. **Permissions:** `plugins:admin` (super admins) to install it and change its settings."),

            H("Install it"),
            STEPS([
                "Go to Settings → Plugins → Install new → Browse built-in plugins|Workbench's card lists its screens, events and permissions.",
                "Select Install|The setup guide opens with what it needs.",
                "Approve its permissions and select Activate|Review the permissions it asks for (below), tick **I approve these permissions** and choose **Activate**. Its database is created on activation.",
            ]),
            P("Once active, super admins have **Settings → Workbench**, the admin console, at once. Scripts for everyone else and script steps stay **off** until you switch them on."),
            TABLE(["Permission", "What Workbench uses it for"], [
                ["`db:own`", "Its own database schema: saved scripts, functions and their versions, run records and change lists (quota 200 MiB)"],
                ["`actions:serve`", "Running scripts from its screens as the person using them, and offering CSV files to download"],
                ["`jobs:run`", "Background jobs: super admins' long runs and script steps' background runs"],
                ["`automation:actions`, `automation:conditions`", "The **Run a script** and **Script check** steps"],
                ["`audit:write`", "Recording runs, Put back, published functions and Stop all in the audit log"],
                ["`artifacts:read`, `artifacts:write`", "Reading and changing the wiki through its tools, as the person running the script (or the automation's owner), with their access"],
                ["`net:outbound`", "`http.fetch` from admin scripts, only to the hosts you list"],
                ["`events:subscribe`", "`page.purge` and `user.anonymize`: removes a purged page from run records, and an erased person's scripts, functions and runs"],
            ]),
            P("It also adds two permissions to roles: **Run scripts** (`run`) and **Administer Workbench** (`admin`); see [Who can run scripts](#who-can-run-scripts)."),

            H("Switch scripts on"),
            P("Workbench's settings are on its plugin page: **Settings → Plugins → Workbench → Settings**. Turn on **Let people run scripts** and save. People with **Run scripts** now find **Workbench** under **Plugins** in the left nav, and space admins can use script steps."),
            SHOT("workbench-plugin-settings.png", "Settings → Plugins → Workbench → Settings: Let people run scripts, the other switches, Where scripts run, outside hosts and the limits"),
            P("**Settings → Workbench → Settings** shows the same values, read only, with **Stop all scripts**; change them on the plugin page. Every change raises `plugin.settings.update` and is audited."),

            H("Who can run scripts"),
            TABLE(["Permission", "Who holds it", "What it allows"], [
                ["**Run scripts**", "Super admins and organization admins", "The console (**Plugins → Workbench**) and functions, as themselves, while scripts are switched on. An automation's owner needs it for script steps to run"],
                ["**Administer Workbench**", "Super admins", "The admin console (**Settings → Workbench**), publishing functions, everyone's runs, Put back of anyone's run, Stop all scripts, `http.fetch`"],
            ]),
            NOTE("In this release these two permissions follow the roles Workbench names: they can't be given to members or other roles, and a role can't be taken out. Members can't run scripts. To keep organization admins out, leave **Let people run scripts** off: super admins keep the admin console either way."),

            H("Settings"),
            TABLE(["Setting", "Default", "What it does"], [
                ["**Let people run scripts**", "Off", "The master switch for the console and for script steps. Off: the console leaves the nav, steps fail with *Scripts are switched off*, and running user scripts and steps are stopped. The admin console works either way"],
                ["**Allow changes from user scripts**", "On", "Off makes every console run a dry run: **Allow changes** can't be turned on"],
                ["**Script steps in automations**", "On", "**Run a script** and **Script check** run (each in its automation's own space). Off stops running steps, and steps fail with *Scripts are switched off*"],
                ["**Where scripts run**", "`in_process`", "`in_process`: the same runtime, sandboxed (a fresh WebAssembly sandbox in this server). `runner`: the [dedicated runner](workbench-runner.html); if it can't be reached, runs fail. There is no fallback"],
                ["**Outside hosts for http.fetch**", "Empty (none)", "Admin scripts only. Public https hosts separated by spaces or commas, such as `https://api.github.com` or `https://*.atlassian.net`, at most 50. No IP addresses or private names. See [Outside services](workbench-admin-console.html#outside-services)"],
                ["**Keep run records (days)**", "30 (7 to 365)", "Who ran what, when, and what it changed. Never the output"],
                ["**User scripts: seconds**", "30 (1 to 30)", "Time per console run"],
                ["**User scripts: wiki calls**", "300 (1 to 300)", "Wiki calls per console run"],
                ["**User scripts: changes**", "50 (0 to 50)", "Changes per console run"],
                ["**Admin scripts: wiki calls**", "1,000 (1 to 1,000)", "Wiki calls per admin console run"],
                ["**Admin scripts: changes**", "500 (0 to 500)", "Changes per admin console run"],
                ["**Background jobs: wiki calls**", "50,000 (1 to 50,000)", "Per background job. `PLUGIN_JOB_MAX_HOST_CALLS` caps admin jobs too (60,000 by default); script steps' background runs stay within 20,000"],
                ["**Background jobs: changes**", "5,000 (0 to 5,000)", "Per background job"],
                ["**Script steps: wiki calls**", "100 (1 to 100)", "Per script step"],
                ["**Script steps: changes**", "25 (0 to 25)", "Per script step"],
            ]),
            P("Workbench's **Settings** tab on the plugin page also has **Screens**, to switch off the console or the admin console alone (see [Switching single screens off](plugins.html#switching-single-screens-off)), and **Call limits** for its automation steps (see [Automation steps](plugins.html#automation-steps))."),

            H("Limits"),
            P("Every run has limits of its own; the settings above lower them, never raise them."),
            TABLE(["", "Console", "Admin console", "Background job (admin)", "Script step", "Script step in the background"], [
                ["Time", "30 s (setting)", "30 s", "29 min 30 s", "5 s, up to 30 s (step)", "30 min"],
                ["Wiki calls", "300 (setting)", "1,000 (setting)", "50,000 (setting)", "100 (setting)", "20,000 (or the background jobs setting, if lower)"],
                ["Changes", "50 (setting)", "500 (setting)", "5,000 (setting)", "25 (setting)", "1,000"],
                ["Memory", "64 MiB sandbox", "64 MiB sandbox", "256 MiB sandbox", "64 MiB sandbox", "64 MiB sandbox"],
                ["Output", "512 KiB", "700 KiB", "700 KiB", "64 KiB", "256 KiB"],
                ["Runs at once", "1 per person", "2 per super admin", "1 per super admin", "—", "—"],
            ]),
            P("A **Script check** has 500 ms by default and 2 s at most. Across Workbench and every other plugin:"),
            UL([
                "Each person may start **30 runs a minute** and have **3 jobs** running at once.",
                "Wiki calls from scripts are paced at **1,200 a minute per person**.",
                "The wiki's own per-person write budgets apply to scripts as to the person: publishing about 30 a minute (10 at once), comments 30 a minute (15 at once), labels and uploads 60 a minute (20 at once). A script over a budget gets *Too many requests …* and the call changes nothing.",
                "Input to a run is at most 1 MiB; a script at most 100,000 characters and a function 50,000.",
                "A run's output is held until it is read, and dropped after 15 minutes; CSV files are at most 16 MiB and can be downloaded for an hour.",
                "Each server runs at most `PLUGIN_SCRIPT_SLOTS` scripts at once, and Workbench at most 4; see [The dedicated runner](workbench-runner.html#sizing).",
            ]),

            H("Stop all scripts"),
            P("**Settings → Workbench → Settings → Stop all scripts** ends every running console run and script step **within a moment, on every server**, and pauses new ones: the console says *An admin stopped all scripts* and steps fail with *Scripts are switched off: an admin stopped all scripts*. Admin console runs and background jobs aren't stopped or paused, so you can still investigate. **Switch scripts back on** ends the pause."),
            SHOT("workbench-admin-settings.png", "Settings → Workbench → Settings: Stop all scripts, the current settings and the limits per kind of run"),
            P("A script that is stopped gets a few seconds (`PLUGIN_SCRIPT_STOP_GRACE`, 3 s) to end by itself before it is cut off. Turning **Let people run scripts** off stops running console runs and steps the same way; turning **Script steps in automations** off stops running steps."),

            H("How a run is isolated"),
            UL([
                "**A fresh sandbox per run.** Each run starts a new JavaScript engine (QuickJS) inside a new WebAssembly sandbox, which is thrown away when the run ends. Nothing is shared between runs or people.",
                "**No way out but the wiki.** The sandbox has no network, files, clock tricks or processes. Every wiki call leaves the sandbox and is checked by the server **as the person** (or the automation's owner): their permissions, their space roles, the licence, the wiki's budgets.",
                "**Limits enforced from outside.** Time, memory, calls and changes are counted by the server, not the script; a script can't raise them.",
                "**Where it runs is your choice.** In the server's own process (sandboxed), or on the [dedicated runner](workbench-runner.html) on machines of its own. The runner only computes: it holds no database, secret or network access, and every call goes back to the server to be checked.",
                "**Outside services only from admin scripts,** only to the https hosts you list, never to private addresses, and through your proxy if you set one.",
            ]),

            H("What is recorded"),
            P("Workbench keeps **run records** for **Keep run records** days: who ran what, where, the mode (dry run or changes), status, time, calls, the script and the list of changes. Never the output or the result. Super admins see them all under **Settings → Workbench → Run history**; everyone sees their own under **My runs**."),
            P("The audit log records, as `plugin.workbench:<action>`:"),
            TABLE(["Action", "When"], [
                ["`run.started`", "A console run started (with the console and mode)"],
                ["`job.started`", "A background job started"],
                ["`run.viewed`", "A super admin opened someone else's run record"],
                ["`changes.put_back`", "Changes of a run were put back"],
                ["`function.published`, `function.unpublished`", "A function was published or unpublished"],
                ["`scripts.stopped_all`, `scripts.resumed`", "Stop all scripts, and Switch scripts back on"],
                ["`step.changed`", "A script step changed the wiki"],
            ]),
            P("Every change a script makes is also recorded as the wiki's own audit entry for that change, by the person, with `via: plugin:workbench`. A change to **Outside hosts for http.fetch** is recorded as `plugins:outbound_allowlist_update`. See [Logging and audit](logging-and-audit.html)."),
            P("**Data and erasure:** when a page is purged, its rows leave the change lists. When a person is [erased](personal-data.html), their scripts, unpublished functions and run records are deleted; functions they published stay, without their name. Uninstalling Workbench with **Delete data** deletes all of it."),
        ])),

    # ------------------------------------------------------------------ workbench-admin-console
    ("workbench-admin-console", dict(
        label="Workbench admin console", title="Workbench admin console", icon="terminal",
        desc="The super admins' console: higher limits, admin-only calls, background jobs, CSV downloads, outside services with http.fetch, publishing functions and everyone's runs",
        keywords=["workbench admin console", "admin scripts", "background job", "run in background", "csv download", "http.fetch", "outside hosts",
                  "allowed hosts", "publish function", "function library", "run history", "everyone's runs", "admin only"],
        blocks=[
            P("**Settings → Workbench** is the admin console, for super admins. It works like the [console](workbench.html), whether or not scripts are switched on for others, with five tabs: **Console**, **Saved scripts**, **Function library**, **Run history** and **Settings**."),
            UL([
                "Higher limits: 1,000 wiki calls and 500 changes per run by default (see [Limits](workbench-setup.html#limits)).",
                "The admin-only calls: `admin.people`, `admin.spaces`, `admin.audit`, `admin.batch` and `http.fetch` (see [Admin only](workbench-api.html#admin-only)), and the wiki's administrator tools through `wiki.call`.",
                "**Run in background** for long work.",
                "Two runs at once per super admin. Admin runs aren't paused by **Stop all scripts**.",
            ]),
            P("Admin scripts still act **as you**: a call that needs a permission you hold works, every change is yours in the audit log, and the wiki's budgets apply. Saved scripts in the admin console are kept apart from your console's."),

            H("Background jobs"),
            P("**Run in background** starts the script as a job of up to **29 minutes 30 seconds**, with 50,000 wiki calls, 5,000 changes and a 256 MiB sandbox by default. A dry run in the background lists what it would change, like any dry run."),
            SHOT("workbench-admin-console-job.png", "A background job in the admin console that went through every page of every space with admin.batch, with its result and a CSV file to download"),
            UL([
                "The page shows *Running in the background. You can leave this page; the job keeps running.* with the job's progress (`progress(done, total, message)`).",
                "Come back to it in **Run history**; its output waits up to 15 minutes after it ends, and its files an hour.",
                "One background job per super admin at a time: *You already have a background job running; wait for it to end or stop it.*",
                "`admin.batch(items, f)` is made for jobs: it reports progress and records items that fail instead of stopping.",
            ]),
            CODE("// Background job: label every page of every space that has a \"Runbook\" heading.\nconst spaces = admin.spaces.all();\nconst flat = (list) => list.flatMap((p) => [p].concat(flat(p.children || [])));\nconst pages = spaces.flatMap((s) => flat(wiki.pages.tree(s.key, 10)));\nconst r = admin.batch(pages, (p) => {\n  const page = wiki.pages.get(p.id);\n  const headings = (page.outline || []).map((s) => s.heading).concat(util.markdown.headings(page.text || '').map((h) => h.text));\n  if (headings.some((h) => /runbook/i.test(h))) wiki.labels.add(p.id, 'runbook');\n}, { label: 'Checking pages' });\nreturn { checked: r.done, failed: r.failed.length };"),

            H("CSV downloads"),
            P("`csv(name, rows, columns)` offers a file under the output: **File: name.csv** with **Save file**. Files are at most 16 MiB, can be downloaded by the person who ran the script for an hour, and are never kept with the run record. Cells that start with `=`, `+`, `-` or `@` get a leading `'`, so a spreadsheet doesn't run them as formulas."),
            CODE("const rows = admin.people.list().map((p) => ({ name: p.name, role: p.role, status: p.status, last_sign_in: p.last_sign_in || '' }));\ncsv('people', rows);"),

            H("Outside services"),
            P("Admin scripts can call outside https services with `http.fetch(url, { method, headers, body })`, only to the hosts in **Outside hosts for http.fetch** on Workbench's plugin page (empty by default: none)."),
            UL([
                "Write hosts as `https://api.github.com`, or `https://*.atlassian.net` for any subdomain, separated by spaces or commas, at most 50. Only port 443.",
                "Refused when you save: IP addresses, names with one part, public suffixes (`*.com`), and private names such as `localhost` or names under `.local`, `.internal`, `.lan`, `.corp`, `.home` or `.test`.",
                "Each request is checked again when it is made: a host that resolves to a private address is refused (*the host resolves to a private address*), and so is a redirect to one. With `PLUGIN_EGRESS_PROXY` set, requests go through your proxy, which must refuse private addresses too.",
                "10 seconds per request (`PLUGIN_HTTP_TIMEOUT`); responses over 2 MiB are cut and marked `truncated`. Each request counts as a wiki call.",
                "In a dry run only `GET` and `HEAD` requests are made; others are listed as an **Outside request** change. Outside requests can't be put back.",
                "`PLUGIN_EGRESS=false` blocks all of them: *outbound requests from plugins are turned off on this installation*.",
            ]),
            CODE("const r = http.fetch('https://api.github.com/repos/octocat/hello-world/issues?state=open', {\n  headers: { Accept: 'application/vnd.github+json' },\n});\nif (!r.ok) throw new Error('GitHub answered ' + r.status);\ntable(r.json().map((i) => ({ number: i.number, title: i.title })));"),
            WARN("Don't paste tokens into scripts: saved scripts and run records keep the script's text. Use a service that needs no secret, or a read-only token you can rotate."),

            H("Publish functions"),
            P("The **Function library** lists your functions, the published ones and the built-in calls. **Publish** makes one of your functions available to everyone with Run scripts as `fn.<name>`, at its current version (*Published, version N*); **Unpublish** takes it back. Saving a published function publishes the new version."),
            UL([
                "Published names are unique: *A published function already has that name.* You can publish only your own functions.",
                "In someone's scripts, their own function of the same name wins over the published one.",
                "A function that uses `admin` or `http` is always **Admin only**: it is offered only in the admin console. You can also mark any function **Admin console only**.",
                "A published function runs as the person calling it, never as you.",
            ]),

            H("Run history"),
            P("**Run history** lists your own runs; tick **Everyone's runs** to list all: console runs, admin runs, background jobs and automation steps, with when each started, the script, where, the status and the changes. The record that **Open** shows says who ran it, by their user id. **Open** shows the record and the change list, and **Put back changes** works for anyone's run (as you). Opening someone else's run is recorded in the audit log (`run.viewed`). Records are kept for **Keep run records** days, 30 by default."),
            SHOT("workbench-runs.png", "Run history with Everyone's runs ticked: each run with when it started, the script, where it ran, its status and changes"),
        ])),

    # ------------------------------------------------------------------ workbench-runner
    ("workbench-runner", dict(
        label="Workbench runner", title="Workbench: the dedicated runner", icon="server",
        desc="For operators: run Workbench's scripts on a dedicated runner, its image, environment variables, Helm values, sizing, health checks and what happens when it is down",
        keywords=["plugin runner", "dedicated runner", "where scripts run", "PLUGIN_RUNNER_URL", "PLUGIN_RUNNER_TOKEN", "PLUGIN_JOB_MAX_MEMORY",
                  "PLUGIN_SCRIPT_SLOTS", "PLUGIN_EGRESS_PROXY", "PLUGIN_JOB_MAX_HOST_CALLS", "PLUGIN_SCRIPT_STOP_GRACE", "helm", "pluginRunner",
                  "healthz", "sizing", "runner down", "operator", "self-hosting"],
        blocks=[
            P("Workbench runs scripts either **in this server (sandboxed)**, the default, or on a **dedicated runner**: a small program on machines of its own. Both use the same sandbox. The runner keeps heavy or untrusted scripts off the servers that answer people, and you can give it its own CPU, memory and network rules."),
            TABLE(["", "Same runtime, sandboxed (`in_process`)", "Dedicated runner (`runner`)"], [
                ["Where scripts run", "In each wiki server's process, in a fresh WebAssembly sandbox per run", "In the runner's process, on its own hosts or pods"],
                ["Set up", "Nothing", "Run the runner, set two variables on the servers"],
                ["Effect on the server", "Scripts use the server's CPU and memory, within `PLUGIN_SCRIPT_SLOTS`", "None beyond answering the scripts' wiki calls"],
                ["If it fails", "—", "Runs fail with a clear message. **There is no fallback** to the server"],
            ]),
            P("Choose it with **Where scripts run** on Workbench's plugin page (**Settings → Plugins → Workbench → Settings**). The next run goes to the runner; running ones finish where they started."),

            H("How it works"),
            UL([
                "The server sends each run to the runner over HTTP with a shared token: the plugin's code, the run's memory and time limits, and its input.",
                "The runner only computes. Every wiki call the script makes travels back to the server that started the run and is checked and answered there, as the person. The runner holds no database, credential, secret or network access of any plugin.",
                "It is stateless: any server can send any run to any runner, and more replicas add capacity. Runs, progress and Stop stay with the server.",
                "Stop, Stop all scripts and time limits end the request; the runner closes the sandbox at once.",
            ]),

            H("Run the runner"),
            P("The runner is published as a container image, **`ghcr.io/openapi-studio/depotex-plugin-runner`**, tagged like the other images (pin a version or `sha-…` tag). It is one static program running as a non-root user, listening on port **8090**, with no data of its own."),
            CODE("# One token, at least 16 characters, shared by the runner and the servers.\nexport PLUGIN_RUNNER_TOKEN=$(openssl rand -hex 24)\n\n# The runner\ndocker run -d --name plugin-runner -p 8090:8090 \\\n  -e PLUGIN_RUNNER_TOKEN \\\n  ghcr.io/openapi-studio/depotex-plugin-runner:<version>\n\n# Every wiki server\nPLUGIN_RUNNER_URL=http://plugin-runner:8090\nPLUGIN_RUNNER_TOKEN=<the same token>"),
            P("Restart the servers, then set **Where scripts run** to `runner` on Workbench's plugin page and save (Workbench's **Settings** tab then shows **The dedicated runner**). A run in the console shows it is working; **Run history** lists it as usual."),
            WARN("Don't expose the runner outside your network. Only the wiki servers should reach it, and it needs no outgoing connections but DNS."),

            H("Environment variables"),
            TABLE(["Variable", "Where", "Default", "What it does"], [
                ["`PLUGIN_RUNNER_URL`", "Servers", "—", "The runner's address, `http://` or `https://`. Without it, runs set to the runner fail. Needs `PLUGIN_RUNNER_TOKEN`"],
                ["`PLUGIN_RUNNER_TOKEN`", "Both", "—", "The bearer token the server presents. Required on the runner, at least 16 characters. Rotate it by changing it on both and restarting them"],
                ["`BIND_ADDR`, `PORT`", "Runner", "`127.0.0.1`, `8090` (the image: `0.0.0.0`, `8090`)", "Where it listens"],
                ["`PLUGIN_MAX_MEMORY`", "Both", "`67108864` (64 MiB)", "Memory per sandbox for console runs and steps. The lower of the server's and the runner's applies"],
                ["`PLUGIN_JOB_MAX_MEMORY`", "Both", "`268435456` (256 MiB)", "The most a background job's sandbox may have; at least `PLUGIN_MAX_MEMORY`. Set the same value on both"],
                ["`PLUGIN_SCRIPT_SLOTS`", "Both", "Runner: its CPUs, at least 2. Server: `PLUGIN_MAX_CONCURRENT`'s", "Scripts running at once (on a server: in-process scripts)"],
                ["`PLUGIN_SCRIPT_CONCURRENCY`", "Servers", "`2`", "Scripts of one plugin running at once per server, unless the plugin asks for fewer or more (Workbench asks for 4)"],
                ["`PLUGIN_SCRIPT_MAX_HOST_CALLS`", "Servers", "`20000`", "The most wiki calls one script call may make (script steps' background runs)"],
                ["`PLUGIN_SCRIPT_MAX_TIMEOUT`", "Servers", "`5m`", "The longest a script call other than a job may run"],
                ["`PLUGIN_JOB_MAX_HOST_CALLS`", "Servers", "`60000`", "The most wiki calls one background job may make"],
                ["`PLUGIN_JOB_MAX_DURATION`", "Servers", "`1h`", "The longest a background job may run (Workbench's jobs stop at 30 minutes)"],
                ["`PLUGIN_SCRIPT_STOP_GRACE`", "Servers", "`3s`", "How long a stopped script gets to end by itself before it is cut off"],
                ["`PLUGIN_EGRESS_PROXY`", "Servers", "—", "Send `http.fetch` requests through this HTTP proxy. Hosts are still resolved first and refused if private; the proxy must refuse private addresses too"],
                ["`PLUGIN_EGRESS`", "Servers", "`true`", "`false` blocks every plugin web request, `http.fetch` included"],
                ["`PLUGIN_DATABASE_URL`", "Servers", "the wiki's database", "Postgres for plugin schemas, Workbench's included. A separate database is recommended"],
            ]),
            P("The other plugin variables are in [Plugins](plugins.html#settings). The runner reads none of the wiki's settings, database or secrets."),

            H("Kubernetes and Helm"),
            P("The Wiki has no Helm chart of its own yet (see [Install](install.html)). The runner is the same one the Depotex Helm chart deploys with its `pluginRunner` values; on Kubernetes, use them as they are with that chart, or as the template for your own manifests:"),
            CODE("pluginRunner:\n  enabled: true\n  image:\n    repository: ghcr.io/openapi-studio/depotex-plugin-runner\n    tag: \"\"                 # the chart's appVersion\n  replicas: 2\n  tokenSecret:\n    name: plugin-runner     # a Secret you create\n    key: PLUGIN_RUNNER_TOKEN\n  scriptSlots: 8\n  maxMemory: \"\"             # 64 MiB\n  jobMaxMemory: \"268435456\" # 256 MiB; the backend gets the same\n  resources:\n    requests: { cpu: 250m, memory: 512Mi }\n    limits: { memory: 2560Mi }   # 8 slots x 256 MiB + 512 MiB\n\nbackend:\n  plugins:\n    databaseSecret: { name: plugin-db, key: PLUGIN_DATABASE_URL }\n\nnetworkPolicy:\n  enabled: true"),
            UL([
                "A Deployment and a Service on port 8090. The servers get `PLUGIN_RUNNER_URL` and the token from the same Secret.",
                "**Readiness:** `GET /healthz` every 10 s. **Liveness:** `GET /healthz` after 5 s, every 20 s, restarted after 6 failures.",
                "With `networkPolicy.enabled`, only the backend reaches the runner, and the runner reaches nothing but DNS.",
                "`nodeSelector`, `tolerations`, `affinity` and `podAnnotations` put the runner on nodes of its own.",
            ]),

            H("Health checks"),
            P("`GET /healthz` answers `200` (`ok` and its version) while the runner serves; it needs no token. Runs go to `POST /v1/run` with the bearer token; anything else answers `404`, and a missing or wrong token `401`. Watch the servers' logs and **Run history** for failed runs."),

            H("Sizing"),
            UL([
                "**Memory:** slots × `PLUGIN_JOB_MAX_MEMORY` plus about 512 MiB for compiled plugins and the process. With 8 slots and 256 MiB jobs: 2.5 GiB. Fewer slots or smaller jobs need less.",
                "**CPU:** each running script uses up to one core. Slots default to the runner's CPUs.",
                "**Replicas:** add replicas for more scripts at once, and at least two so a restart doesn't fail runs.",
                "**On the servers** (in-process): scripts share `PLUGIN_SCRIPT_SLOTS` with the server's work. Leave headroom for 64 MiB per console run and 256 MiB per background job.",
                "When every slot is busy, a run fails with *the server is busy running other scripts; try again*.",
            ]),

            H("When the runner is down"),
            P("Runs set to the runner fail; they never run on the server instead, because the runner was chosen on purpose."),
            TABLE(["What happens", "What people see"], [
                ["`PLUGIN_RUNNER_URL` isn't set, or the runner can't be reached", "Console runs fail with *the dedicated plugin runner can't be reached; ask an administrator (the plugin's run mode is set to the runner)*; script steps fail in the run log"],
                ["A runner pod goes away during runs", "Those runs fail; the next ones go to another replica"],
                ["The token is wrong", "As if the runner can't be reached"],
            ]),
            P("To keep scripts working while you fix it, set **Where scripts run** back to `in_process`."),
        ])),
]
