"""Table view with saved views and undo; item templates and recurring items."""
from engine import H, P, UL, TABLE, NOTE, STEPS, SHOT

PRODUCTIVITY = [
    ("table-view", dict(
        label="Table view", title="Table view and saved views", icon="table",
        desc="Show a tab's items as a table: edit in place with Undo, group, count, save views and export",
        keywords=["table", "spreadsheet", "edit in place", "inline edit", "undo", "group by", "columns",
                  "saved view", "default view", "export", "csv", "keyboard"],
        blocks=[
            P("The **Plan**, **Sprint** and **Flow** tabs of a space can show their items as a table instead of a board. Pick **Table** under **Show as** above the board, or press `g t` (`g b` goes back to the board). Agile Planner remembers your choice for each space and tab in this browser. The table is for people who are signed in; public readers see the board."),
            SHOT("table-view-board.png", "The Sprint tab as a table: columns, a group heading with its count, and the item count"),
            H("Rows and columns"),
            UL([
                "The table shows the items the board shows, limited to the items you may see, in spaces where you hold **Search** (`search:use`). **Load more** brings the next page of rows.",
                "**Columns** picks the columns, up to 50. Values are shown the same way as on the item.",
                "**Group** groups the rows by status, assignee, priority or type; each group shows how many items it holds.",
                "The count above the table counts every matching item. Sums and averages cover the first 10,000 items, and the table says so when there are more.",
                "The **Total** row at the bottom counts the items and, for each number, decimal, duration or token column, offers **Sum**, **Average** or **Count**. Groups show their totals in their headings.",
                "The Plan tab's table opens grouped by assignee with **Story points** and its sum, until you save a view of your own.",
            ]),
            H("Edit in place"),
            STEPS([
                "Pick a cell|Double-click it, or move to it and press Enter or `e`.",
                "Change the value|Choose **Save** (Esc cancels).",
                "Take it back if you need to|Choose **Undo** in the message that appears. Undo is offered for 10 minutes.",
            ]),
            P("Undo puts back the values you changed. A field someone changed since is left as it is (\"Undone, except fields someone changed since\"). Descriptions, parents, links and resolutions are not undone. Only the person who made a change can undo it."),
            NOTE("Cells you can't change show why when you point at them: no permission to edit the item, a field that is read-only in the item's status or not on its edit screen, a calculated value, or a field that needs another permission (assign, reporter, dates, security level). The status changes through a transition, on the item or on the board, not in a cell."),
            SHOT("table-view-edit.png", "A cell being edited, and the Undo message after saving"),
            H("Keyboard"),
            TABLE(["Keys", "What they do"], [
                ["Arrow keys, `j` / `k`", "Move between cells, and to the next or previous row"],
                ["Enter, `e`", "Edit the cell"],
                ["`o`", "Open the item"],
                ["Esc", "Cancel the edit"],
            ]),
            P("Press `?` for every shortcut of the screen, and Ctrl K for the [command palette](getting-around.html#command-palette-and-shortcuts)."),
            H("Saved views"),
            P("Save the columns, grouping and filter as a view with **Save view**, and pick a view under **Saved view**. A view is yours unless you tick **Share with everyone in the space**, which needs **Create boards** (`boards:create`) in the space. A space can have a default view, marked **space default**, which everyone who has no view of their own sees; a space admin (**space:settings**) sets it through the [REST API](rest-api.html#table-view-templates-recurring-items-and-undo) for now. A person keeps at most 200 views."),
            SHOT("table-view-save.png", "The Save view dialog with the share option"),
            H("Export"),
            P("**Export CSV** saves the rows (at most 10,000) with the columns of the table, from the spaces where you hold **Export search results** (`search:export`). Cells that would start a spreadsheet formula are quoted."),
            H("Events"),
            P("Saving and deleting views raises `planner.view.saved` and `planner.view.deleted`, and setting a space's default view `planner.view.default`; policies can refuse them, for example shared views. Edits in the table raise the item's own events. See [Events](events.html#table-view-templates-recurring-items-and-undo)."),
        ])),

    ("item-templates", dict(
        label="Item templates & recurring items", title="Item templates and recurring items", icon="calendar-check",
        desc="Create work items with their children from a template, and make items on a schedule",
        keywords=["item template", "template", "children", "checklist", "recurring", "repeat", "schedule", "cron",
                  "series", "templates:manage"],
        blocks=[
            P("An item template fills in a new work item: its type, summary and fields, and up to 50 child items made with it. A recurring series makes an item on a schedule, from a template or as a copy of an item."),
            H("Creating an item from a template"),
            P("When a space has templates, **New item** offers **From a template**, which fills in the type and summary, and the [table view](table-view.html) offers **New from template**. Summaries may use `{date}`, `{week}`, `{month}` and `{year}`, filled in on the day the item is made. The item and its children are created as you, with every rule of the space applied, so you need **items:create**; children that can't be created are listed."),
            SHOT("item-templates-menu.png", "New from template in the table view"),
            P("Anyone who can browse the space sees its templates. Creating, changing and deleting them needs **Manage templates** (`templates:manage`) and is done through the [REST API](rest-api.html#table-view-templates-recurring-items-and-undo) for now. A space holds at most 500 templates."),
            H("Recurring items"),
            P("A series repeats daily, weekly on the weekdays you choose, monthly on a day (the last day in shorter months), or by a cron expression, every so many days, weeks or months, at a local time in the space's time zone, from a start date until an end date or a number of items. A cron expression fires at most once an hour. **Only after the previous one is done** waits until the last item is done before making the next."),
            NOTE("Series are set up through the [REST API](rest-api.html#table-view-templates-recurring-items-and-undo) for now (`/api/planner/spaces/{key}/recurring`); the screen comes in a later update. Creating a series needs **items:create**, and AI agent accounts can't create one."),
            UL([
                "Items are made as the series' owner, with the access the owner had when they set it up: an API token's scopes still apply. The owner needs **items:create**.",
                "A series pauses, and says why, when its owner leaves or is deactivated, when the token it was set up with is revoked, when an item is refused (a missing permission, a rule), or when its template or item is gone.",
                "Someone else with **Manage templates** may change a series; it then pauses until its owner resumes it (`owner_must_resume`). When its template is changed by someone other than its owner, it pauses too (`template_changed`).",
                "A server that was down makes the latest missed item once, not every missed one.",
                "A space holds at most 500 series.",
            ]),
            H("Events"),
            P("Templates raise `planner.item_template.saved` and `.deleted`, series `planner.recurring.saved` and `.deleted`, and each item a series makes `planner.recurring.occurrence`. Items made from templates and series raise their own item events. See [Events](events.html#table-view-templates-recurring-items-and-undo)."),
        ])),
]
