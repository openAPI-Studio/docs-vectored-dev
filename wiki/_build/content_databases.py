"""User guide: databases, and their fields."""
from engine import CODE, H, NOTE, OL, P, SHOT, STEPS, TABLE, UL, WARN

DATABASES = [
    # -------------------------------------------------------- databases
    ("databases", dict(
        label="Databases", title="Databases", icon="grid",
        desc="Lists with typed fields in a space: tables, boards, calendars, charts and forms over the same entries, live on your pages",
        keywords=["database", "databases", "table", "list", "entries", "entry", "row", "column", "field", "view", "views", "board", "kanban", "gallery", "cards", "timeline", "gantt",
                  "chart", "form", "survey", "register", "tracker", "inventory", "decision log", "risk register", "csv", "import", "export", "confluence database", "notion"],
        blocks=[
            H("Overview"),
            P("A **database** is a list that knows what is in it. Each line is an **entry**, such as a customer, a decision or a laptop. Each column is a **field** with a type, such as a date, a person or a choice with a colour. A **view** is one way to look at the same entries: a table, a board, cards, a calendar, a timeline, a chart or a form."),
            P("Databases live in a space's page tree, beside its pages, and follow the space's access. What people change shows at once for everyone; there is no draft to publish. They are part of every licence."),
            SHOT("databases-table.png", "A database as a table: entries with a status, an owner, a date and tags, and the views above it"),

            H("Make a database"),
            P("You need to be able to edit pages in the space."),
            STEPS([
                "Choose **Create → Database** in the header, or **New database** in the **+** menu of the space's page tree.",
                "Give it a name, and choose where it goes in the page tree.",
                ("Under **Start with**, choose **Empty**, **A template** or **A CSV file**.", "database-new.start"),
                ("Choose **Create database**.", "database-new.create"),
            ], howto="make-a-database", task="Make a new database in a space, empty, from a template or from a CSV file"),
            SHOT("databases-new.png", "A new database that starts from a template"),
            P("The templates are **Task list**, **Decision log**, **Risk register**, **Asset list**, **Supplier list**, **Content plan** and **Meeting notes index**. Each brings fields and views you can change afterwards."),
            P("A table that is already on a page can become a database too: put the cursor in it, and choose **Turn into a database** in the table's menu. Each row becomes an entry, and the page shows the database in the table's place."),

            H("Add and change entries"),
            STEPS([
                ("Open the database and choose **New entry**.", "database.new-entry"),
                ("Fill in the fields in the panel that opens. Each one is saved when you leave it.", "database.entry"),
                "Add **Notes** for anything longer: text with headings, lists, links and mentions.",
                "Close the panel. The entry is in the view.",
            ], howto="add-a-database-entry", task="Add an entry to a database and fill in its fields"),
            P("In a table you can also type straight into a cell, as in a spreadsheet:"),
            UL([
                "Move with the arrow keys, press **Enter** to change a cell and **Esc** to leave it as it was.",
                "Copy and paste cells to and from a spreadsheet. What doesn't fit its field is left out, and a message says how many cells.",
                "**Ctrl+Z** (⌘Z on a Mac) takes back your last changes to cells.",
                "Tick entries at the start of their lines to set a field, duplicate or delete them all at once, up to 500 at a time. A deletion can be undone from the message that follows it.",
                "Drag an entry by its handle to change the order, while the view isn't sorted.",
            ]),
            H("An entry's comments and history"),
            P("Open an entry to comment on it, mention people and see its **History**: who changed what, when, and whether it came from a form, an automation, Kee or an app. Choose **Undo** beside a change to put the earlier values back."),
            P("The eye at the top of an entry watches it, and the one at the top of the database watches all of it. You are told in your [alerts](alerts.html) when it changes. A **Person** field can also tell people when they are added to it."),
            SHOT("databases-entry.png", "An open entry: its fields, notes, comments and history beside the table"),

            H("Views"),
            P("Every view shows the same entries. Change one in the board and it is changed in the table."),
            TABLE(["View", "Good for"], [
                ["**Table**", "Everything at a glance, with sums, averages or counts under the columns (**Calculate**)"],
                ["**Board**", "Cards in columns by a field, such as the status. Drag a card to another column to change it. Add **Rows** to split the board by a second field"],
                ["**Cards**", "A gallery, with a picture from a **Files** field if you like"],
                ["**Calendar**", "Entries on their dates. Drag one to another day to move its date"],
                ["**Timeline**", "Bars from one date to another, by weeks, months or a year"],
                ["**Chart**", "Columns, a line, a ring or one number: how many entries, or the sum, average, lowest or highest of a number, for each status, person, month and so on"],
                ["**Form**", "Questions for other people. Each answer becomes an entry. See [Forms](#forms)"],
            ]),
            STEPS([
                ("Choose **+** after the views.", "database.add-view"),
                "Choose the kind of view and give it a name. Tick **Only for me** to keep it to yourself.",
                ("Choose **Fields** for what it shows and in which order.", "database.fields"),
                ("Choose **Filter** to show only some entries.", "database.filter"),
                "Choose **Save for everyone**, or **Save as new view** to leave the first one as it was.",
            ], howto="add-a-database-view", task="Add a view to a database, such as a board, a calendar or a chart, and choose what it shows"),
            SHOT("databases-board.png", "The same entries as a board by status"),
            P("Filters, sorting and grouping you change are only yours until you save them, so you can look around without disturbing anyone. **Reset** goes back to the saved view."),
            UL([
                "**Filter** takes conditions joined by **and** or **or**, and groups of conditions. Dates can move with the calendar: **This week**, **The next … days**. A person can be **Me**, which is each reader.",
                "**Sort** takes up to five fields. **Group** splits a table or cards by a field; dates can be grouped by day, week, month, quarter or year.",
                "**Colour entries**, under **Fields**, marks entries that match a condition, such as red for overdue.",
                "The search box looks through the entries' titles, text and notes.",
            ]),
            SHOT("databases-chart.png", "A chart of a database: the sum of a number for each status"),
            P("The dates of a calendar or timeline view can also appear in the [space's calendar](space-calendars.html): switch on **Show in the space's calendar** under **Layout**. Each person sees only the entries they may see."),

            H("Forms"),
            P("A form view asks people for what you need, and files each answer as an entry. Choose which fields to ask for, word the questions, and say what is shown after sending."),
            STEPS([
                "Open the form from its link, or on the page it is on.",
                "Answer the questions. The ones with a star need an answer.",
                ("Choose **Send**.", "database-form.send"),
            ], howto="fill-in-a-database-form", task="Fill in and send a form that belongs to a database"),
            SHOT("databases-form.png", "A form that makes an entry of each answer"),
            UL([
                "**Who can fill it in** is everyone who can read the space, or only people who edit it. Someone who can only read can send answers this way without being able to change entries.",
                "People sign in to answer. Each answer carries their name.",
                "**Copy the form's link** gives an address that opens only the form. Switch off **Accept answers** to close it.",
            ]),

            H("Show a database on a page"),
            STEPS([
                "In the [editor](editor.html), type **/database** and press **Enter**.",
                "Choose the database and the view.",
                "Choose how tall it is, whether its title shows, and whether readers can filter and sort. Choose **Insert**.",
            ], howto="show-a-database-on-a-page", task="Show a view of a database on a page"),
            SHOT("databases-on-a-page.png", "A page with a board of a database, and a value from an entry in the sentence above it"),
            P("The page always shows the entries as they are now, and people who may change them can do so right there. What readers see depends on their own access to the database, not on the page's."),
            P("**/value** puts a single field of one entry in a sentence, such as a renewal date. It changes by itself when the entry does. Pages exported as Word or PDF hold the entries as they were at that moment, as a table."),
            P("You can also add a database to [your dashboard](dashboard.html#choose-your-cards) with the card **A database**."),

            H("Who may do what"),
            P("People who can read the space can read its databases, and people who can edit the space can change entries, fields and views. You can narrow this in the database's **⋯** menu; you can never give someone more than the space does."),
            TABLE(["To", "Do this", "Who"], [
                ["Keep fields and views as they are", "**Lock fields and views**, or **Lock view** on one view", "Space admins"],
                ["Let people see, change or delete only their own entries", "**Who may do what with entries**. An entry is its maker's, and also belongs to the people in a **Person** field you choose. Space admins see and change every entry", "Space admins"],
                ["Hide a field, or stop editors changing it", "**Edit field → Description and access → Who sees it**, **Who changes it**", "Space admins"],
                ["Limit the whole database to some people", "**Who can open it**, as for a page. See [Page locks](page-locks.html)", "People who may lock pages"],
            ]),
            P("Someone who can't see a field sees nothing worked out from it either: not in totals, charts, formulas, filters, exports, search or answers from Kee."),

            H("Import and export"),
            UL([
                "**⋯ → Import from CSV** adds the lines of a file as entries, up to 10 MB. You see the columns first and choose for each a field that is there, a new field, or to leave it out.",
                "**⋯ → Export as CSV** downloads the entries of the view you are looking at, with its filter and only the fields you may see.",
                "A [space export](space-export.html) can include the space's databases with their fields, views and entries. Comments on entries and their history stay behind.",
            ]),
            SHOT("databases-import.png", "Importing a CSV file: what each column becomes"),

            H("Delete and restore"),
            P("A deleted entry stays in the database for 30 days: **⋯ → Deleted entries → Restore**. A deleted database goes to the [space's trash](pages-and-the-page-tree.html#deleting-and-the-trash) with everything in it. Deleting a **field** also deletes what entries hold in it, and that can't be undone."),

            H("Search, automations and Kee"),
            UL([
                "[Search](search.html) finds databases and their entries.",
                "[Space automations](automate-a-space.html) (Pro) can start when an entry is added, changed or deleted, when a date comes near, when someone sends a form or presses a **Button** field, and can add, find, change and delete entries.",
                "[Ask Kee](ask-kee.html) finds, counts and reads entries, and proposes new entries, changes, fields or a whole database for you to apply. Outside AI apps can do the same where your administrators allow it. See [What Kee can do](kee-tools.html#the-tools).",
            ]),

            H("Limits"),
            TABLE(["What", "At most"], [
                ["Entries in a database", "10,000"],
                ["Fields, and shared views, in a database", "100 each"],
                ["Your own views in a database", "50"],
                ["Text in a field", "10,000 characters"],
                ["Choices of a field", "200"],
                ["People, tags, pages or files in one field of an entry", "50"],
                ["Linked entries in one field of an entry", "1,000"],
            ]),
            H("API"),
            P("Everything here is in the REST API under `/api/spaces/{key}/databases`: databases, fields, views, entries, queries, history, forms, import and export. Field ids don't change when a field is renamed. `GET /api/openapi.json` describes each route."),
        ])),

    # -------------------------------------------------------- database-fields
    ("database-fields", dict(
        label="Database fields", title="Database Fields and Formulas", icon="list",
        desc="Every type of field, links between databases, values looked up from linked entries, formulas and buttons",
        keywords=["field", "fields", "field type", "column", "relation", "link databases", "lookup", "look up", "rollup", "sum", "formula", "formulas", "functions", "button", "choice", "tags", "person",
                  "work item", "planner", "page field", "page details", "required", "currency", "percent", "automation key"],
        blocks=[
            H("Add a field"),
            STEPS([
                ("At the end of the table's head, choose **+** (**Add a field**).", "database.add-field"),
                ("Choose the kind of field.", "database.field-types"),
                "Give it a name and its settings, such as the choices and their colours. Tick **Required** if an entry can't be saved without it.",
                "Choose **Save**.",
            ], howto="add-a-database-field", task="Add a field, such as a date, a person or a choice, to a database"),
            SHOT("databases-field-types.png", "The kinds of field to choose from"),
            P("To change a field, open the menu in its column's head. A field can become another kind; what doesn't fit the new kind is cleared, and you are warned first."),

            H("Fields you fill in"),
            TABLE(["Field", "Holds"], [
                ["**Text**", "Words, on one line or several"],
                ["**Number**", "A number, an amount of money or a percentage, with the decimal places you choose"],
                ["**Choice**", "One from a list, each with a colour"],
                ["**Tags**", "Any number from a list"],
                ["**Date**", "A day, with a time if you like"],
                ["**Person**", "One or more people who can read the space. **Tell people when they are added** sends them an alert"],
                ["**Tick box**", "Yes or no"],
                ["**Link**", "A web or email address"],
                ["**Files**", "Pictures and documents"],
            ]),
            H("Fields from the wiki and Agile Planner"),
            TABLE(["Field", "Holds"], [
                ["**Page**", "Pages of the wiki, with their live titles"],
                ["**Page details**", "The status, labels, last change or author of the page in a **Page** field"],
                ["**Work item**", "Work items of [Agile Planner](agile-planner.html), with their live status"],
                ["**Link to a database**", "Entries of this or another database. See below"],
            ]),
            P("Each reader sees only the titles they may see. A page or an entry they can't open shows as one they can't see, without its name."),

            H("Link two databases"),
            P("Say you have **Customers** and **Requests**, and want to see which customers asked for what."),
            OL([
                "In **Requests**, add a field of the kind **Link to a database** and pick **Customers**.",
                "Leave **Also show it on the other side** ticked to give **Customers** a field that lists its requests. You need to be able to edit that database too.",
                "Pick customers in each request. Both sides stay in step.",
                "Add a **Look up** field to show something from the linked entries: every value, or their sum, average, lowest, highest or number. For example, the seats of all customers who asked.",
            ]),

            H("Fields that work themselves out"),
            TABLE(["Field", "Holds"], [
                ["**Look up**", "A value or a sum from linked entries"],
                ["**Formula**", "Worked out from the entry's other fields"],
                ["**Number of the entry**", "Counts up by itself, with letters in front if you like (`REQ-12`). A number is never used twice"],
                ["**Created**, **Created by**, **Changed**, **Changed by**", "When, and by whom"],
                ["**Button**", "Starts an [automation](automate-a-space.html) for the entry when someone presses it. Make an automation that starts with **Button pressed**"],
            ]),
            H("Formulas"),
            P("Put field names in curly brackets, text in double quotes, and combine them with `+ - * /`, `&` to join text, and `= != < <= > >=`, `and`, `or`, `not` to compare."),
            CODE('{Seats} * {Price}\nif({Due} < today(), "Overdue", "On time")\ndays(today(), {Renews on})\n{Customer} & " (" & {Country} & ")"\nround({Votes} * 2 + {Seats} / 10, 0)'),
            TABLE(["Functions", "For"], [
                ["`if(test, then, else)`, `empty(x)`", "Choosing between values"],
                ["`round` `floor` `ceil` `abs` `min` `max` `sum` `average` `number`", "Numbers"],
                ["`text` `length` `lower` `upper` `trim` `contains` `replace` `join`", "Text"],
                ["`today` `now` `date` `days` `adddays` `addmonths` `year` `month` `day` `weekday`", "Dates"],
            ]),
            P("A formula can use other formulas, but not itself. Renaming a field renames it in every formula. Someone who can't see one of the fields a formula uses doesn't see the formula's result."),

            H("Fields in automations"),
            P("Automations read a field as `{{entry.fields.<key>}}`, where the key comes from its name: **Target date** is `target_date`. The builder offers the keys as you type."),
            WARN("Renaming a field changes its key. Check the automations that use it."),
        ])),
]
