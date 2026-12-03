"""Wiki doc page (macro_toolkit): the Macro toolkit, the plugin the Wiki ships
inside its server, with its twelve blocks. See content.py. Keep in step with
apps/wiki/backend/plugins/macro-toolkit in the depotex repo."""
from engine import H, P, UL, TABLE, NOTE, STEPS, SHOT

MACRO_TOOLKIT = [
    ("macro-toolkit", dict(
        label="Macro toolkit", title="Macro toolkit", icon="grid",
        desc="Twelve plugin blocks for pages: polls, mood check-ins, stopwatches, charts, Markdown, API references, 3D models, typewriter text, sticky notes, reveals, clocks and countdowns",
        keywords=["macro toolkit", "plugin blocks", "poll", "vote", "voting", "mood", "check-in", "stopwatch", "timer", "laps",
                  "chart", "graph", "bar chart", "pie chart", "markdown", "openapi", "swagger", "api reference", "3d", "3d model",
                  "stl", "glb", "gltf", "obj", "3mf", "typewriter", "sticky note", "reveal", "spoiler", "clock", "time zones",
                  "countdown", "block settings", "edit data"],
        blocks=[
            H("Overview"),
            P("The **Macro toolkit** is a plugin that comes with the Wiki. It adds twelve blocks to pages: three that readers take part in, four that show content, and five small ones."),
            TABLE(["Block", "What it is for"], [
                ["[Poll](#poll)", "Ask a question and let readers vote"],
                ["[Mood check-in](#mood-check-in)", "Ask how the team is doing and show the mood at a glance"],
                ["[Stopwatch](#stopwatch)", "A stopwatch with laps, shared by everyone on the page or each reader's own"],
                ["[Chart](#chart)", "A bar, line, area or pie chart of a small table of numbers"],
                ["[Markdown](#markdown)", "Text written in Markdown, shown formatted"],
                ["[OpenAPI reference](#openapi-reference)", "An API reference drawn from an OpenAPI or Swagger file"],
                ["[3D model](#3d-model)", "A 3D model readers can turn and zoom"],
                ["[Typewriter](#typewriter)", "Text that types itself out as readers scroll to it"],
                ["[Sticky note](#sticky-note)", "A short note on coloured paper"],
                ["[Reveal](#reveal)", "Text hidden under a cover until a reader shows it"],
                ["[Clock](#clock)", "The time in up to eight places, analog or digital"],
                ["[Countdown](#countdown)", "Days, hours and minutes left until a date"],
            ]),
            P("**Needs:** a Pro licence or higher, and the plugin installed and active. An administrator installs it from **Settings → Plugins → Install new → Browse built-in plugins** (see [Built-in plugins](plugins.html#built-in-plugins)). Nothing is installed by default."),

            H("Add a block and change its settings"),
            P("In the editor, the blocks are in the **Insert** menu and the **/** menu, grouped under the plugin. Pick one and it is added where the cursor is, with sensible settings to start from."),
            SHOT("editor-insert-plugin-group.png", "The editor's Insert menu with the Macro toolkit's twelve blocks grouped under the plugin"),
            P("Each block's settings are in the side panel's **Block** tab: select **Settings** in the block's header. Changes show in the page at once and can be undone like any edit. Chart, Markdown and OpenAPI reference also have an **Edit** button (**Edit data** or **Edit source**) that opens a larger dialog; its changes reach the block when you select **Save**."),
            SHOT("editor-block-settings.png", "A Poll block selected in the editor, with its settings in the side panel's Block tab: question, type, answers and results"),
            STEPS([
                "Open the page in the editor|Select **Edit** on the page.",
                ("Select Settings in the block's header|The side panel opens on the **Block** tab with the block's settings.", "page-edit.block-settings"),
                ("Change the settings|The block shows each change at once. Required fields that are empty are marked.", "page-edit.block-settings"),
                ("Publish the page|Readers see the new settings once the page is published.", "page-edit.publish"),
            ], howto="change-a-block-settings", task="Change a plugin block's settings, such as a poll's question or a chart's type"),
            P("Poll, Mood check-in and a shared Stopwatch keep what readers do (votes, answers, laps) with the block. It belongs to the page's published version: a block you just added says it opens once the page is published. Editing the page keeps a block's votes and laps; a copy of the page, or a block copied and pasted, starts empty."),

            H("Poll"),
            P("Ask a question and let readers vote. Readers select an answer; with results shown, they see the counts and percentages, the people who voted (as initials) and **Change vote**."),
            SHOT("toolkit-poll.png", "A poll after voting: four answers with counts and percentages, the voters' initials and Change vote"),
            TABLE(["Setting", "What it does"], [
                ["**Question**", "Up to 200 characters. Required."],
                ["**Type**", "**One answer**, **Several answers**, **Thumbs up or down** or **Emoji reactions**."],
                ["**Answers**", "Up to 10, for the first two types. Thumbs and emoji polls don't use them."],
                ["**Show who voted**", "On by default: readers who may see the space's people see who voted for what. Off: counts only."],
                ["**Results before voting**", "Off by default: readers see the results once they have voted, or once the poll is closed."],
                ["**Close the poll**", "Closes it at a date and time, in a time zone (empty: UTC). A closed poll shows its results and takes no votes."],
            ]),
            P("People who edit the page can **Download results** (a CSV file of who voted for what, and when) and **Clear all votes** from the block's settings. **Stored:** one row per vote: the person, the answer and the time."),

            H("Mood check-in"),
            P("Ask how people are doing. Each reader picks one of 2 to 6 choices (an emoji and a label each; Great, Good, Okay, Tired and Rough to start with), and the answers show as counts or as bubbles that grow with their share."),
            SHOT("toolkit-mood.png", "Two mood check-ins: one with named answers shown as counts with initials, and an anonymous one shown as bubbles"),
            TABLE(["Setting", "What it does"], [
                ["**Question**", "Up to 200 characters; \"How are you feeling today?\" to start with."],
                ["**Choices**", "2 to 6, each an emoji and a label of up to 30 characters."],
                ["**Anonymous**", "On by default: only counts are kept, and nobody can see who picked what. Turning it off later never names earlier answers."],
                ["**One answer per person**", "On by default. Off: people can answer again, for example at every meeting."],
                ["**Results before answering**", "Off by default: readers see the results after answering."],
                ["**Show results as**", "**Counts** (bars) or **Bubbles**."],
            ]),
            P("An anonymous answer can't be changed: the Wiki doesn't know which choice was yours. A named answer can. People who edit the page can **Clear all answers**. **Stored:** for named check-ins, each person's choice; for anonymous ones, a count per choice and a one-way mark that says only that someone answered."),

            H("Stopwatch"),
            P("A stopwatch with **Start**, **Pause**, **Lap** and **Reset**, drawn as a ring or as digits, with its laps newest first and the best lap marked."),
            SHOT("toolkit-stopwatch.png", "A running shared stopwatch as a ring, with three laps, the best one marked, and who started it"),
            TABLE(["Setting", "What it does"], [
                ["**Title**", "Up to 80 characters."],
                ["**Time**", "**Shared** (the default): everyone sees the same stopwatch running, on every server. **Personal**: each reader has their own, kept only in their browser tab: nothing is stored and reloading the page starts it again."],
                ["**Who can start it**", "For a shared stopwatch: **Editors** (people who may edit the page) or **All readers**."],
                ["**Show who started it**", "On by default: names the person who started a shared stopwatch."],
                ["**Style**", "**Ring** or **Digits**."],
                ["**Laps**, **Mark the best lap**, **Tenths of a second**", "On by default."],
            ]),
            P("**Stored** for a shared stopwatch: whether it runs, when it started, the time so far, who started it and up to 200 laps."),

            H("Chart"),
            P("A bar, line, area, pie or doughnut chart of a small table: up to 12 labels and 6 series. Colours follow the theme, and screen readers get the numbers as a table."),
            SHOT("toolkit-chart.png", "A bar chart of tickets closed per quarter by two teams, with values, grid lines and a legend"),
            P("**Edit data** opens a grid of labels and series: type numbers as you would write them (`1 200,5`, `1.234,5` and `12%` are understood), add and remove rows and series, or paste cells copied from a spreadsheet into the grid. The preview shows the chart as you go; cells that aren't numbers are marked."),
            SHOT("toolkit-chart-edit.png", "The Edit data dialog of a chart: the grid of quarters and two series, with the chart's preview under it"),
            TABLE(["Setting", "What it does"], [
                ["**Type**", "**Bars**, **Lines**, **Areas**, **Pie** or **Doughnut**."],
                ["**Title**", "Up to 120 characters."],
                ["**Legend**, **Grid lines**", "On by default."],
                ["**Values on the chart**", "Off by default."],
            ]),

            H("Markdown"),
            P("Text written in Markdown, up to 7,000 bytes: headings, bold, italic, strikethrough, code, links, lists, quotes, rules and tables. HTML in the text is shown as text, never run. Links open in a new tab after the Wiki asks; email addresses are copied."),
            SHOT("toolkit-markdown.png", "A Markdown block: a heading, a numbered list with a link, a quote and a table"),
            P("**Edit source** opens the Markdown beside its preview. **Convert to page content** turns the block into ordinary headings, lists and tables of the page, which you then edit like any text; you can undo it."),
            SHOT("editor-block-edit-dialog.png", "The Edit Markdown dialog: the source, its preview and Convert to page content"),

            H("OpenAPI reference"),
            P("An API reference drawn from an OpenAPI 3 or Swagger 2 description, in JSON or YAML: its servers (with a copy button), how it signs in, its endpoints grouped by tag with their parameters, request bodies, responses and examples, and its schemas. There is no **Try it**: the block never calls the API."),
            SHOT("toolkit-openapi.png", "An OpenAPI reference: the API's title and servers, and an endpoint opened with its parameters and responses"),
            TABLE(["Setting", "What it does"], [
                ["**Specification**", "**A file** of the page (YAML or JSON, up to 5 MB; choose or upload it) or **Pasted** (up to 7,000 bytes, in **Edit source**)."],
                ["**Show**", "Servers, Authentication, Endpoints, Schemas and Examples; all to start with."],
                ["**Expanded**", "**None**, **First** or **All**: the endpoints open when the page loads."],
            ]),
            P("**Edit source** checks pasted text as you type and points at the line of a YAML mistake. Search finds the API's title and its endpoints: they are taken when the file is picked or the dialog is saved, so after uploading a new version of the file, open the block's settings once to bring search up to date."),
            SHOT("toolkit-openapi-pasted.png", "Edit source with a pasted OpenAPI description, checked as valid"),

            H("3D model"),
            P("A 3D model from a file of the page: GLB, glTF, STL, OBJ or 3MF, up to 50 MB. Readers drag to turn it and scroll to zoom; with the keyboard, the arrow keys turn it, **+** and **−** zoom and **Home** resets the view. It loads when it scrolls into view."),
            SHOT("toolkit-3d-model.png", "A 3D model of a lighthouse with its file name, Reset view, the keyboard hint, Turn slowly and its caption"),
            TABLE(["Setting", "What it does"], [
                ["**Model**", "A model file of the page. Required."],
                ["**Background**", "**Page**, **Light** or **Dark**."],
                ["**Colour**", "For models without colours of their own (STL, OBJ)."],
                ["**Turn slowly**", "On by default; off for readers who reduce motion."],
                ["**Caption**", "Up to 300 characters."],
            ]),
            NOTE("A `.gltf` file must hold everything inside it: one with separate `.bin` or texture files can't be shown, so use GLB. Textures of 3MF files are left out. A model over 50 MB isn't drawn; readers can download it from the page's files."),

            H("Typewriter"),
            P("Text of up to 2,000 characters that types itself out when readers scroll to it, plain or on a terminal-style background, letter by letter, word by word, line by line or fading in, at a speed from 1 to 5, once or on a loop, with or without a caret, and with a **Replay button** (on by default). Readers who reduce motion see the whole text at once."),
            SHOT("toolkit-typewriter.png", "A typewriter block on a terminal background, with its text typed out and Replay"),

            H("Sticky note"),
            P("A note of up to 500 characters on coloured paper: small, medium or large, inline or full width, with tape, a pin or nothing on top, in the Wiki's font or a handwritten one. **Bold**, *italic*, strikethrough, lists and links work."),
            SHOT("toolkit-sticky.png", "A sticky note with tape: two lines of office reminders"),

            H("Reveal"),
            P("Text of up to 2,000 characters hidden under a blurred or solid cover until a reader selects the button (**Show answer** to start with): quiz answers, spoilers, solutions. **Readers can hide it again** is on by default. A **Solid** cover also hides how long the text is. **Shown in exports** (on by default) shows the text in PDF downloads and when printing."),
            SHOT("toolkit-reveal.png", "A reveal block with its blurred cover and its button, Show the Wi-Fi password"),

            H("Clock"),
            P("The time in up to eight places, each with a label and a time zone (an empty zone shows the reader's own time): analog or digital, small, medium or large, in the reader's format or 12-hour or 24-hour, with or without seconds, and with a **Day and night hint** (a sun or moon, and \"+1 day\" beside the label)."),
            SHOT("toolkit-clock.png", "Three analog clocks, Berlin, New York and Tokyo, with day and night hints and +1 day"),

            H("Countdown"),
            P("The days, hours, minutes and seconds left until a date and time in a time zone, as **Cards** or **Inline**, in the units you choose and an accent colour. An empty time zone counts to the reader's own time. When it ends it shows its message (up to 120 characters) and, for readers who watched it reach zero, confetti once (**Celebration**; skipped for readers who reduce motion)."),
            SHOT("toolkit-countdown.png", "A countdown to a launch as four cards: days, hours, minutes and seconds"),

            H("Who sees what"),
            UL([
                "Readers who may see the people of a space see who voted, who answered a named check-in and who started a stopwatch; others see counts only.",
                "Votes, answers and laps need a signed-in reader. Visitors who aren't signed in, pages that include this page, version previews and exports show each block's text instead (a poll's question and answers, a chart's title).",
                "Votes and laps are refused while the space is archived or the page is in the trash.",
                "Kee and outside AI apps read a block as its text; they don't see votes or answers.",
            ]),

            H("Data and removal"),
            UL([
                "Everything readers do is kept in the plugin's own database, apart from the Wiki's tables. A page's data is deleted when the page is deleted for good (data of pages under it that were deleted together with it stays in the plugin's database until its data is deleted), and a person's votes and named answers are deleted when their account is [anonymized](personal-data.html); anonymous marks can't be traced to anyone and stay.",
                "Uninstalling the plugin asks whether to keep or delete its data. While it is off, its blocks stay in pages and show their text.",
                "An administrator can switch single blocks off on the plugin's **Settings** tab: a switched-off block can't be added any more, and blocks already in pages keep working. See [Switching single screens off](plugins.html#switching-single-screens-off).",
            ]),

            H("From Confluence"),
            P("Pages imported from Confluence Cloud keep the macros of the matching Confluence app as these blocks: see [Plugin macros](confluence-import.html#plugin-macros). Votes, answers and uploaded 3D files were kept by the app outside the pages and aren't in the export."),
        ])),
]
