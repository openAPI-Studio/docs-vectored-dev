"""The planning and dependency board: the space's Timeline tab."""
from engine import H, P, UL, OL, TABLE, NOTE, STEPS, SHOT

TIMELINE = [
    ("planning-board", dict(
        label="Planning board", title="Planning and dependency board", icon="flow",
        desc="The Timeline tab: the hierarchy as a tree with bars on a time axis, dependency lines, warnings, grouping and export",
        keywords=["timeline", "planning board", "gantt", "roadmap", "dependencies", "dependency", "blocks", "waits for",
                  "bars", "milestone", "warnings", "zoom", "export png", "export csv", "board.planning.update", "lines", "popover"],
        blocks=[
            P("A planning board shows a space's work as a plan: the hierarchy as a tree on one side, each item's planned dates as a bar on a time axis beside it, and dependencies as lines between the bars. It is the space's **Timeline** tab, which shows in spaces that have a planning board you can open."),
            SHOT("planning-board-overview.png", "The Timeline tab: the tree, bars on the weeks axis, a sprint band, a dependency line and a red warning"),
            H("Create a planning board"),
            STEPS([
                "Start|Open **Boards** under **My work** and choose **Create board**.",
                "Choose the kind|Pick **Planning**, give it a name, and choose its space. A planning board over several spaces needs Pro.",
                "Narrow it|Optionally narrow it with a query, for example `type in (epic, feature)`.",
                "Create|The board opens on the space's **Timeline** tab.",
            ]),
            SHOT("boards-create-planning.png", "The Create board dialog with Planning selected"),
            P("Opening a planning board from **Boards** takes you to its space's Timeline tab. When a space has several planning boards, the tab lets you switch between them."),
            H("The tree"),
            UL([
                "The tree starts at the top level the board's query finds. Open a row to load its children, down to subtasks; rows load 200 at a time (**Load more**).",
                "Items whose parent you can't see on the board are listed under **Under other parents**.",
                "A planning board draws at most 5,000 items. With more, it asks you to narrow its query or use a quick filter.",
                "You see only items you may see. A dependency on an item you can't see is shown only as a lock with a count, and doesn't count towards warnings.",
            ]),
            H("Bars and dates"),
            P("A bar runs from an item's start date to its end date, or between the date fields the board's admins chose. When a date is missing, the bar falls back, in order, to:"),
            OL([
                "the dates of the item's sprint,",
                "the earliest start and latest end of the items below it on the board (its children, their children and so on),",
                "its due date alone, shown as a diamond (a milestone).",
            ]),
            P("Bars drawn from a fallback are lighter. A parent also shows a thin summary bar spanning everything below it, so an Epic's bar covers its stories' sub-tasks too. Only items you can see count. The due date is marked on every row."),
            STEPS([
                "Drag|Drag a bar to move it; drag its start or end edge to change one date.",
                "Or type the dates|Choose the calendar button on a row (**Change the dates of …**) and enter **Start** and **End**; leave one empty to clear it.",
            ]),
            P("Every change goes through the item: its workflow rules, required fields, history and notifications. If someone changed the same date meanwhile, the board shows the latest and asks you to try again. Changing dates needs **Edit items**, and **Schedule items** (`items:schedule`) for the built-in dates."),
            SHOT("planning-board-dates-dialog.png", "The dates dialog of a row"),
            H("Dependencies"),
            STEPS([
                "Drag|Drag from the dot at the end of a bar (or the smaller one before its start) to another bar. Where you drop chooses the timing.",
                "Choose|Pick the link **Type** (for example **blocks**), the **Timing**, and which item waits (**Swap which item waits**), then choose **Add**. Hold Alt as you drop to skip this.",
            ]),
            P("A line runs from the item others wait for to the item that waits, in the colour and dash of its [health](dependencies.html#how-a-dependency-stands). Choose a line, or press Enter or Space on it, to open its popover: the dependency in words, **Go to** either item, **Edit**, agreement buttons and **Remove**, which asks you to confirm. Delete on a focused line goes straight to the confirmation. The row's link button (**Dependencies of …**) lists its dependencies and adds, edits or removes them without dragging. Adding and removing needs **Link items** (`items:link`); the link shows on both items and in their history."),
            P("A dependency on an item you can't see shows as a lock with a count on the bar, and nothing else about the hidden item."),
            P("Everything about lines, chains, stubs, hard dependencies that push dates, focus mode and the minimap is in [Dependency lines on the timeline](timeline-lines.html)."),
            SHOT("planning-board-dependency.png", "Dragging a dependency from one bar to another, and the type picker"),
            H("Warnings"),
            TABLE(["Colour", "Means"], [
                ["Red", "A dependency of the item is in conflict because of the order of the dates: it starts (or finishes) before what it waits for is there. The warning clears once the item waited on is done"],
                ["Amber", "The item ends after its due date, or falls outside its parent's dates"],
            ]),
            P("Two bars that take their dates only from the same sprint are shown at risk on their line, not with a red warning. The CSV export's `warnings` column keeps the earlier rule."),
            H("Group, filter and zoom"),
            UL([
                "Zoom in **Days**, **Weeks**, **Months** or **Quarters**; **Today** scrolls to today. Sprints and releases show as bands on the axis.",
                "Quick filters work as on other boards.",
                "Board admins can group the top rows by space, team, assignee or release. Rows past the board's groups are listed under **Other groups**. People who read the spaces only as public readers see the board ungrouped when the grouping field isn't shown to them.",
            ]),
            H("Settings"),
            P("Board admins (**Change and delete boards**) open **Planning board settings** to choose the date fields bars run between (**Bars start at**, **Bars end at**: Start date and End date, or custom date fields), the grouping, the default zoom and the [dependency line settings](timeline-lines.html#line-settings). The board's name, query, sharing and quick filters are in the board's settings, as for other boards. Saving raises `board.planning.update`, which a policy can refuse."),
            SHOT("planning-board-settings.png", "The planning board settings dialog"),
            H("Export"),
            UL([
                "**Export CSV** saves every row you can see, in tree order, with its dates, the bar drawn, where its dates come from and its warnings, then three dependency columns: `predecessors`, `dependency_health` and `dependency_slack`. It needs **Export search results** (`search:export`) in each of the board's spaces.",
                "**Export PNG** saves a picture of the rows open now, with their dependency lines, under the same permission. A very large board is cut to the image's largest size, and the board tells you so.",
            ]),
            H("Keyboard and screen readers"),
            UL([
                "Bars and lines are buttons a screen reader names with the item, its dates and its warnings, or the dependency in words with its health.",
                "On a focused bar: Left and Right move it, Shift with them changes the end, Alt the start, **D** adds a dependency, **F** shows only its chain, **[** and **]** go along the chain, Enter opens the item.",
                "On a focused line: Enter or Space opens its popover, Delete removes it after you confirm. Escape clears a highlighted chain.",
            ]),
            H("Calendar layout"),
            P("Switch **Layout** to **Calendar** to see the space's [calendar](calendar.html) in the same tab."),
            H("Licence"),
            P("Planning boards are in Standard. A planning board over several spaces needs Pro."),
            NOTE("Program increments are not drawn on the axis yet."),
        ])),
]
