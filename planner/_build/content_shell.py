"""Getting around: the navigation, Home, My work, a space's tabs, the command palette."""
from engine import H, P, UL, TABLE, NOTE, SHOT

SHELL = [
    ("getting-around", dict(
        label="Getting around", title="Getting around Agile Planner", icon="book",
        desc="The navigation, Home, My work, a space's tabs, and the command palette with its shortcuts",
        keywords=["navigation", "home", "my work", "spaces list", "tabs", "plan", "sprint", "flow", "insights",
                  "dashboards", "command palette", "ctrl k", "shortcuts", "keyboard", "search box"],
        blocks=[
            P("After you sign in, with a password or single sign-on, and after the setup wizard, Agile Planner opens on **Home**. The left navigation has four entries: **Home**, **My work**, **Dashboards** and **Spaces**. Search is in the top bar. Agile Planner's administration (space roles, schemes, work types, fields, workflows, link types, time tracking, notifications, attachments, dashboards and orphaned content) is one **Planner** group in **Settings**, and each entry shows only to people who hold its permission."),
            SHOT("shell-home.png", "Home with two spaces, and the Spaces list in the left navigation"),
            H("Home"),
            P("Home lists your spaces, each with its key, its template (Scrum, Kanban…) and its name; choose one to open it. **All spaces** opens the full list, with archived spaces and a search box. People with **Create Planner spaces** create a space here with **Create space**; the new space opens as soon as it is created."),
            H("My work"),
            P("My work leads to your **Timesheet** (with a licence that includes timesheets), the **Boards**, the **Teams** and **Search**, and lists the saved searches you added to your favourites and the teams you are in."),
            H("Spaces in the navigation"),
            P("Under **Spaces** the navigation lists your spaces by key and name. **All spaces** opens the full list."),
            H("Searching from the top bar"),
            P("The search box in the top bar finds work items, spaces and saved filters as you type. **Search all work items** opens the [Search tab](search-and-filters.html) with your words."),
            H("Inside a space"),
            P("A space opens on its first tab. Its header shows the key, the template, the lead and the members, and **New item** for people who may create work items (see [Creating a work item](work-items.html#creating-a-work-item)). An archived space says so: it can be read, not changed."),
            SHOT("space-shell-kanban.png", "A Kanban space: its header with New item, and the Flow and Settings tabs"),
            P("The tabs follow how the space works. Tabs of features a space doesn't use, or that you may not open, are left out, not shown locked."),
            TABLE(["Tab", "Shows", "Which spaces have it"], [
                ["**Plan**", "Sprints with each person's load, then the backlog ([Sprints](sprints.html)); on a Kanban board, its backlog", "Scrum, Scrumban and SAFe spaces"],
                ["**Sprint**", "The running sprint's strip and the Scrum board", "Scrum and SAFe spaces"],
                ["**Flow**", "The Kanban board", "Kanban, Scrumban and Blank spaces"],
                ["**Insights**", "[Reports](insights.html) on the space's boards", "Everyone with **View reports** in the space"],
                ["**Dashboards**", "The space's [dashboards](dashboards.html)", "Signed-in people who browse the space beyond its public part"],
                ["**Settings**", "The space's [settings](spaces.html#space-settings)", "The space's members and admins"],
            ]),
            P("A Blank space with a Scrum board also gets Plan and Sprint. Plan, Sprint and Flow show the space's [default board](boards.html#a-space-s-default-board). When a space has several boards of the tab's kind, pick one above the board; Agile Planner remembers your choice in this browser. A space without a board of the kind offers **Create a board**. Sprint and Flow link to the space's [releases](releases.html). Each of the three tabs can also show its items as a [table](table-view.html)."),
            H("Command palette and shortcuts"),
            P("Press **Ctrl K** (**⌘ K** on a Mac) on any page to open the command palette. Type to find a command, or type an item key such as `PAY-42` and press Enter to open the item. The palette is there for people who are signed in."),
            TABLE(["Keys", "What they do"], [
                ["Ctrl K, ⌘ K", "Open the command palette"],
                ["?", "List the shortcuts of the screen you are on"],
                ["g b", "On the Plan, Sprint and Flow tabs: show the board"],
                ["g t", "On the Plan, Sprint and Flow tabs: show the table"],
            ]),
            P("Shortcuts never fire while you type in a field. To turn the single-key shortcuts off for this browser, choose **Turn single-key shortcuts off** in the palette; Ctrl K still opens it. The [table view](table-view.html#keyboard) has keys of its own."),
            NOTE("Each person's choices of board, of board or table, and whether shortcuts are on are kept in their browser only. Another browser starts with the defaults."),
        ])),
]
