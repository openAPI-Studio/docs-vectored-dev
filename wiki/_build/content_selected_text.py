"""User guide: what to do with selected text, on a page and in the editor."""
from engine import H, NOTE, P, SHOT, STEPS, TABLE, UL

SELECTED_TEXT = [
    ("selected-text", dict(
        label="Selected text", title="Selected Text", icon="terminal",
        desc="Select text on a page to comment on it, suggest an edit, make a work item or a new page, ask Kee and more; format and link with a right-click while you write",
        keywords=["select", "selected text", "selection", "highlight", "right click", "right-click", "context menu", "long press", "press and hold",
                  "comment on text", "suggest an edit", "suggestion", "work item from text", "new page from text", "link to text", "send page",
                  "calendar event from text", "open in new tab", "phone", "touch"],
        blocks=[
            H("Overview"),
            P("Select text on a published page and a small bar appears above it with the most used actions. **Right-click** the selected text for all of them. On a phone or tablet, **press and hold** a word: the actions are at the bottom of the screen, and **More** opens the rest."),
            SHOT("selected-text-menu.png", "The menu on selected text: comment, suggest an edit, create from this text, Kee, copy and send"),
            P("You see only what you may do on this page. The same menu, with formatting, works [while you write](#while-you-write)."),
            UL([
                "**Shift + right-click** always opens your browser's own menu. So does a right-click where nothing is selected.",
                "The keyboard's menu key, or **Shift+F10**, opens the menu on the text you selected.",
                "Text the page shows from somewhere else, such as an included page, can be copied, searched and asked about, but not commented on.",
            ]),

            H("Comment on the text"),
            STEPS([
                ("Select the text on the page.", "page.text"),
                "Choose **Comment** in the bar, or right-click the text and choose **Comment on this**.",
                "Write your comment and select **Comment**.",
            ], howto="comment-on-selected-text", task="Comment on selected text of a published page"),
            SHOT("selected-text-comment.png", "A comment on a few words of a page"),
            P("Everyone who can comment on the page can comment on its text, not only the people who edit it. The text gets a coloured line; click it to read the comments, reply or resolve them. The thread is also under the page with the text it is about."),
            P("When the page changes, the comment stays with its words. If they are rewritten or removed, the comment stays under the page with the old words quoted. Resolved threads aren't marked while **Show comments** is on **Open**. The page marks its first 20 threads until more are loaded."),

            H("Suggest an edit"),
            STEPS([
                ("Select the text you would change.", "page.text"),
                "Right-click it and choose **Suggest an edit**.",
                "Change the text under **Change it to**. Leave it empty to suggest taking the text out. **How it will read** shows the result.",
                "Say why, if you like, and select **Send**.",
            ], howto="suggest-an-edit", task="Suggest a change to a page you can't edit"),
            SHOT("selected-text-suggestion.png", "A suggested edit, with Accept and Decline for the page's editors"),
            P("A suggestion is a comment that carries the new text, so it needs the right to comment. The page's editors see **Accept** and **Decline** on it. **Accept** puts the change in the page's draft, ready to [publish](drafts-and-publishing.html), and the page's history names the person who suggested it. If the text was changed meanwhile, accepting says so and nothing is written."),
            NOTE("Accepting only changes text within one paragraph. Text that holds a mention, a date or another block is changed by hand."),

            H("Create a work item"),
            P("With a [linked Agile Planner](agile-planner.html) and your account connected, the selected text becomes a work item. You need the right to create items in Agile Planner, not the right to edit the page."),
            STEPS([
                ("Select the text on the page.", "page.text"),
                "Choose **Work item** in the bar, or right-click the text and choose **Work item in Planner**.",
                "Check the title, the **Planner space** and the **Type**. The description quotes the text and links back to it.",
                "Select **Create**.",
            ], howto="work-item-from-selected-text", task="Create an Agile Planner work item from selected text"),
            SHOT("selected-text-work-item.png", "New work item from the selected text"),
            P("The item shows as a small mark beside the text for readers who may open it in Agile Planner. The page itself doesn't change, and no new version is made."),
            SHOT("selected-text-mark.png", "PAY-1001 beside the text it was made from"),
            UL([
                "Select several rows of a list or table and the menu offers an item for each. Untick the ones you don't want, change titles and types, and put them all under one item. Up to 50 at a time.",
                "**Put it under** takes the key of an existing item. It shows when Agile Planner is on this release or later; on a link made before it, an administrator chooses **Update access** in Agile Planner (**Settings → Applications**).",
            ]),

            H("Create a page with this title"),
            STEPS([
                ("Select the text that names the new page.", "page.text"),
                "Choose **New page** in the bar, or right-click the text and choose **Page with this title**.",
                "Choose where the page goes and what it starts from.",
                "Keep **Turn the selected text into a link to the new page** ticked to link it, if you can edit this page, and select **Create and open**.",
            ], howto="page-from-selected-text", task="Create a new page from selected text and link to it"),
            SHOT("selected-text-new-page.png", "New page from the selected text"),
            P("The link shows to readers at once. When the page has unpublished changes, the link waits in its draft with them."),

            H("More you can do"),
            TABLE(["Choose", "What it does"], [
                ["**Ask a question**", "Asks in [Q&A](qna.html) with the text quoted and the page linked. Questions already asked about it show first. Everyone in your organization can read a question, so on a private space the panel warns you."],
                ["**Calendar event**", "Adds an event to one of the space's [calendars](calendar.html), on the date in the text if there is one"],
                ["**Ask Kee**", "**Explain this**, **Make it shorter to read**, **Translate**, **Find related pages**, **Find the tasks in it** or your own question. Needs [Kee](kee.html) on in the space."],
                ["**Search the wiki for this**", "Opens the search with the text"],
                ["**Copy link to this text**", "Copies an address that opens the page and marks the text"],
                ["**Send to someone**", "Sends the page to up to 10 people who can read it, with a note. They get an alert that opens the page at the text."],
                ["**Edit from here**", "Opens the editor at the text"],
                ["**Copy as a table**", "Copies rows of a table so that they paste into a spreadsheet"],
            ]),

            H("While you write"),
            P("In the page editor, right-click selected text, a link, a table cell, an image or a block. The menu fits what you clicked:"),
            SHOT("selected-text-editor-menu.png", "The editor's menu on selected text"),
            TABLE(["On", "The menu has"], [
                ["Selected text", "Formatting, **Add a link**, **Turn into** (heading, list, quote, panel and more), **Align**, **Comment on this**, **Rewrite with Kee**, **Work item in Planner**, **Page with this title**, cut, copy and paste"],
                ["A link", "**Open**, **Change the link**, **Copy the address**, **Show as a card**, **Remove the link**"],
                ["A table cell", "Rows and columns, header, merge and split, and a work item from the selected rows"],
                ["An image or another block", "**Settings**, a link for an image, a comment, **Duplicate** and **Delete**"],
            ]),
            P("With nothing selected in plain text, a right-click opens your browser's menu, so its spelling suggestions stay in reach."),
            NOTE("Some browsers don't let a menu paste. The menu then names the keys to press."),

            H("Add or change a link"),
            STEPS([
                "In the editor, select the text and press **Ctrl+K** (**⌘K** on a Mac), or right-click it and choose **Add a link**.",
                "Type to find a page, paste an address, or choose **A heading on this page** or **Make a new page with this title**.",
                "Tick **Open in a new tab** if the link should.",
            ], howto="add-a-link", task="Link text to a page, a web address or a heading"),
            SHOT("selected-text-link.png", "Add a link: find a page, a heading or paste an address"),
            P("An image can carry a link too: right-click it and choose **Add a link**."),

            H("On a phone or tablet"),
            P("Press and hold a word and drag the two handles to select more. On a page, the strip at the bottom of the screen has the main actions, in place of your phone's own menu; tap anywhere else to let go of the text. In the editor the strip has bold, italic, underline, link, highlight, comment and Kee, and your phone's own small menu shows as well: both work. **More** has everything else."),
            SHOT("selected-text-phone.png", "On a phone: the actions on a page, everything under More, and the editor's strip"),

            H("Turn it off for yourself"),
            P("Open your profile settings and choose **Selected text** to turn off the bar, the right-click menu or both. The choice is kept in the browser you make it in. With the bar off, a phone shows its own menu on selected text again."),

            H("Choose what readers can do"),
            P("A space's admins decide which actions its readers get."),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Open **Selected text**.", "space-tabs.selected-text"),
                ("Turn each action on or off.", "space-selected-text.switches"),
            ], howto="choose-selected-text-actions", task="Choose what readers of a space can do with selected text"),
            SHOT("selected-text-space-settings.png", "Space settings, Selected text: one switch for each action"),
            P("A switch never gives anyone more rights: commenting still needs the right to comment, creating a page the right to create one. People who edit a page can always make work items from it."),
        ])),
]
