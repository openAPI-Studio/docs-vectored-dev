"""Wiki doc pages (user guide, part B): publishing, reviews, history,
comments, editing together, copies and templates, images and videos, labels,
import and export, Q&A, calendar, analytics and phones.

Keep in step with apps/wiki in the depotex repo (internal/pages, collab,
attachments, imports, exports, qna, calendar, analytics and the frontend).
"""
from engine import H, P, UL, OL, TABLE, NOTE, WARN, STEPS, CODE, SHOT

USER_B = [
    ("drafts-and-publishing", dict(
        label="Drafts &amp; publishing", title="Drafts and Publishing", icon="send",
        desc="Page status, saving as you type, the draft's history, publishing a version and publishing later",
        keywords=["draft", "publish", "status", "in review", "archived", "autosave", "save", "version", "minor change",
                  "schedule", "scheduled publish", "draft history", "snapshot", "preview"],
        blocks=[
            H("Overview"),
            P("Every page has a **draft** that the people who edit it change together, and **versions** that readers see. "
              "Editing never changes what readers see: the draft becomes the next version only when someone publishes it. "
              "Opening a page you may edit (the space's Editor and Admin roles) opens it in the editor; everyone else gets the reading view."),
            SHOT("drafts-and-publishing-editor.png", "A page in the editor: the save state and Publish at the top, and the page's status in Page details"),

            H("Status"),
            P("**Page details**, beside the page (under it on a phone), shows the page's status. Pick another one to change it:"),
            TABLE(["Status", "Who sees the page"], [
                ["**Draft**", "Only people who can edit pages in the space. New pages start here."],
                ["**In review**", "The same as a draft: a sign for the other editors that the page is waiting to be checked. See [Reviews](reviews.html)."],
                ["**Published**", "Everyone who can read the space, at the latest version."],
                ["**Archived**", "Only people who can edit pages, like a draft: the page is kept, out of readers' way."],
            ]),
            P("Picking **Published** opens the publish dialog, because publishing always makes a version. "
              "Under the status a line says what readers see now: nothing until the page is published, or the version they get until you publish again."),

            H("Saving as you type"),
            P("There is no Save button. Every change is saved within moments, and the top of the editor says where it stands:"),
            TABLE(["It says", "Meaning"], [
                ["**All changes saved**", "The server has stored every change you made."],
                ["**Saving…**", "Changes are on their way."],
                ["**Offline. Your changes are kept in this tab and saved when the connection returns.**", "You can keep typing; nothing is lost while the tab stays open."],
                ["**Editing stopped**", "The page can't be edited from this tab any more (it was deleted, your access changed or your session ended). The message says what to do."],
            ]),
            P("While you have changes in the editor that aren't published yet, the page's icon in the browser tab shows a small **>** mark, so you can spot it among your tabs. Publishing, or closing the editor, takes the mark off. Changes you made on an earlier visit and never published don't show the mark."),
            P("If you leave the page before everything is saved, the Wiki keeps sending your changes in the background and warns you before you close the site. "
              "See [Editing together](editing-together.html) for working on a page with other people."),

            H("Preview"),
            P("**Preview** at the top shows the draft as readers will see it once you publish, with its cover, heading and figure numbers. **Edit** goes back to the editor."),

            H("Unpublished changes"),
            P("Once a page is published, a label beside **Publish** counts what readers don't see yet, such as **3 unpublished changes**. Select it for the list: the title, the content, the cover, and each picture, slide deck or file you replaced, by name. The label goes when you publish."),
            SHOT("drafts-and-publishing-unpublished.png", "The unpublished changes label beside Publish, opened: Content edited, Cover changed and a replaced slide deck"),
            P("Any one of them is enough to publish a new version. The published page shows you the same as every reader, so a file you replaced shows its old version there until you publish. An [attachments list](files-and-attachments.html) always shows the latest files."),

            H("Publish a version"),
            STEPS([
                ("Open the page and select **Edit**|The editor opens on the page's draft. Change what you need; it is saved as you type.", "page.edit"),
                ("Select **Publish**|At the top of the editor, or **Published** under the status.", "page-edit.publish"),
                "Say what changed (optional)|A short note, such as \"Fixed the escalation steps\", shown with the version in the page's history.",
                "Tick **Minor change, such as a typo** if it is one|People watching the page aren't told about a minor change.",
                "Select **Publish**|The draft becomes the page's next version: version 1, 2, 3 and so on. The dialog waits until your latest changes are saved first. The editor then closes and you see the page as readers do.",
            ], howto="edit-and-publish-a-page", task="Edit a page and publish the changes"),
            SHOT("drafts-and-publishing-publish.png", "The publish dialog: a note about what changed and the minor change box"),
            UL([
                "A page can only be published under published pages: publish the page above it first.",
                "If nothing changed since the last version, there is nothing to publish and the Wiki says so.",
                "Publishing tells the people who watch the page (unless it was minor) and the people the new version mentions for the first time. See [Profile & notifications](profile-and-notifications.html).",
                "Your administrators can set a [policy](policies.html) that a page needs an approved review before it is published.",
            ]),

            H("Publish later"),
            P("Under **Plans** in Page details, **Schedule a publish** publishes the draft as it is now at a time you pick, from a minute to a year ahead, as you, with an optional note and minor change box. "
              "Only members of the space who edit pages can schedule one, and only in the browser."),
            WARN("Any edit to the page after you schedule it, by you or anyone else, cancels the publish: the Wiki publishes exactly the draft you scheduled or nothing. Schedule once the draft is final. If the draft changed, Plans says so and offers **Schedule again**, and you get an alert at the time it would have published."),
            P("**Change time** moves the publish and **Cancel publish** drops it. A page has one scheduled publish at a time. "
              "Scheduled publishes show on the [calendar](calendar.html). They are dropped when you sign out of your other sessions or change your password, and you get an alert when one couldn't be made."),
            SHOT("drafts-and-publishing-plans.png", "Plans in Page details: a page scheduled to publish"),

            H("Draft history"),
            P("Between versions, the Wiki keeps snapshots of the draft: a couple of minutes after people stop editing, and every ten minutes while they keep going. "
              "**Draft history** in Page details lists the newest five, each with **Open**, **Compare** (with the snapshot before) and **Restore**; **All draft snapshots** opens the full list on the page's history page."),
            UL([
                "Each snapshot names who edited since the one before (when you may see people in the space).",
                "**Restore** replaces the draft for everyone editing the page. The draft as it was is kept in the history first, and readers see nothing new until someone publishes.",
                "Snapshots are kept for 30 days, at most 200 per page, and only people who can edit the page see them.",
            ]),
            P("Published versions have their own history, which readers can open too: see [Page history & versions](page-history-and-versions.html)."),
        ])),

    ("reviews", dict(
        label="Reviews", title="Reviews and Review-by Dates", icon="check",
        desc="Ask people to review a draft, approve or ask for changes, and keep pages from going stale",
        keywords=["review", "review request", "approve", "approval", "ask for changes", "reviewer", "due date", "overdue",
                  "review by", "stale", "reminder", "email", "morning email"],
        blocks=[
            H("Overview"),
            P("A review request asks people who edit the space to read a page's draft and approve it or ask for changes. "
              "Reviews live in **Reviews**, in the editor's Page details: only people who can edit pages in the space see and answer them."),
            SHOT("reviews-section.png", "Reviews in Page details: one reviewer approved, one was asked and the request is due on a date"),

            H("Ask for a review"),
            STEPS([
                "Open the page and find **Reviews**|In Page details, beside the page.",
                "Select **Ask for review**|Search people who edit this space and pick up to 10. You can't ask yourself.",
                "Add a note and a date (both optional)|What the reviewer should look at, and **Review by**: a day up to a year ahead.",
                "Select **Send request**|Each reviewer gets an alert and an email now, and is reminded when the date comes (see [Reminders](#reminders)). Reviewers whose account is suspended aren't told.",
            ]),
            SHOT("reviews-request.png", "The Ask for a review dialog with a reviewer picked, a note and a date"),
            P("Asking for a review needs permission to see people in the space, because it names them. You can't ask the same person twice while their request is open; "
              "**Cancel request** withdraws one (nobody is told)."),

            H("Answer a request"),
            P("When you are asked, open the page from the alert. Your request shows **Approve** and **Ask for changes**:"),
            UL([
                "**Approve** with an optional note.",
                "**Ask for changes** with a note that says what should change.",
            ]),
            P("The person who asked gets an alert either way. Requests show **Waiting**, **Approved**, **Changes requested** or **Cancelled**, with **Due** or **Overdue since** and a date. "
              "An answer given before the page was last published is marked **Given before the last publish**: it was about an earlier draft."),
            NOTE("Your administrators can require an approval before a page is published, with a [policy](policies.html). Each reviewer counts once, by their latest answer since the last publish."),

            H("On the calendar"),
            P("Open requests show on the [calendar](calendar.html) on the day they are due, as **Review due**. In [My calendar](my-calendar.html), **Only reviews asked of me** leaves out the ones asked of other people."),

            H("Review-by dates"),
            P("A review-by date is a reminder that a page should be checked again by a certain day, so it doesn't go stale. "
              "Under **Plans** in Page details, **Set a review-by date** picks a day up to five years ahead; **Change the date** and **Remove the date** change it. "
              "Under **Who looks after it** you can name someone else who edits the space. The person who looks after it (whoever set the date, if nobody is named) is reminded a week before and on the day, and alerted once it has passed. When they left or can no longer edit the page, the space's admins are told instead. Review-by dates show on the calendar too, and readers see a published page's date there."),
            P("The page is on [the list of reviews](dashboard.html#all-your-reviews) of whoever looks after it."),

            H("Still right"),
            P("When you checked a page and nothing needs to change, say so instead of publishing it again. Nothing on the page changes and its readers don't see it."),
            STEPS([
                "Open **Reviews** from your [dashboard](dashboard.html#all-your-reviews) and find the page.",
                ("Choose **Still right**. It is also beside the date under **Plans** in Page details.", "reviews.still-right"),
                "Under **Check it again**, choose when to be reminded next, or **Don't check it again**.",
                "Choose **Still right** to save.",
            ], howto="say-a-page-is-still-right", task="Say a page is still right and set the next date to check it"),
            SHOT("reviews-still-right.png", "The Still right window, with when to check the page again"),

            H("Hand a page to someone else"),
            P("Someone else can look after a page's date: they find it on their review list and get the reminders. They need to be able to edit the space, and you need to see its people."),
            STEPS([
                "Open **Reviews** from your dashboard and find the page.",
                ("Open its **⋯** menu and choose **Hand over to someone**.", "reviews.more"),
                "Find the person, and change the date if you like.",
                "Choose **Hand over**. They get an alert.",
            ], howto="hand-a-page-to-someone-else", task="Let someone else check a page by its review-by date"),
            SHOT("reviews-hand-over.png", "Handing a page over: who looks after it, and until when"),
            H("Reminders"),
            P("Reviews asked of you and pages you keep up to date come in one email in the morning, only on days when something is due: a review two days before its date, on the day and the day after, a review-by date a week before and on the day. On the day itself there is an alert too."),
            SHOT("reviews-morning-email.png", "The morning email: two reviews asked of you, one overdue and one due today, and a page you keep up to date"),
            P("Choose the hour, or turn these emails or alerts off, under **Calendar and reviews** in your profile settings. See [What you are told](calendar-invitations.html#what-you-are-told)."),
            P("Pages nobody has published in 180 days also show in [content health](analytics.html#content-health)."),
        ])),

    ("page-history-and-versions", dict(
        label="Page history &amp; versions", title="Page History and Versions", icon="history",
        desc="Every published version of a page, compared side by side, and restoring an old one",
        keywords=["history", "versions", "compare", "diff", "difference", "restore", "roll back", "revert", "old version",
                  "changes"],
        blocks=[
            H("Overview"),
            P("Each time a page is published, the Wiki keeps that version for good: its title and content, its cover, the files it shows, who published it and when, the note about what changed, and whether it was minor. "
              "Versions are numbered 1, 2, 3 and so on. Readers always see the latest one."),

            H("Versions in the editor"),
            P("The **History** tab beside the page lists the newest versions, with **Older versions** for the rest. Under each one you see what it changed: the title, the content, the cover, and how many files were replaced. **Draft** at the top lists what isn't published yet."),
            SHOT("page-history-changes.png", "The History tab of the editor: the draft with Cover changed, and version 2 with Content edited, Cover changed and 1 file replaced"),
            P("Each version has:"),
            TABLE(["Button", "What it does"], [
                ["**Open**", "Shows that version as readers saw it."],
                ["**Compare**", "Compares it with the version before."],
                ["**Restore**", "Replaces the draft with that version, for everyone editing the page: its text, its cover and the files it showed. Then the publish dialog opens. Readers see it once you publish."],
            ]),
            P("Restoring changes only the draft: you can still edit before you publish, or undo it. A version published from a restore says which version it restores, as long as the draft wasn't changed in between."),
            NOTE("A file comes back as a new version of itself, so the newer one stays in the file's **Versions**. Versions published before 23 December 2026 don't show a cover, and restoring one leaves the page's cover as it is."),
            STEPS([
                ("Open the page and select **Edit**.", "page.edit"),
                ("Open **Page details**, the side panel of the editor, if it is hidden.", "page-edit.details"),
                ("Under **Versions**, find the version (**Older versions** shows the rest) and select **Restore**.", "page-edit.versions"),
                ("Check the draft, then select **Publish**. Readers see the restored text once it is published.", "page-edit.publish"),
            ], howto="restore-a-page-version", task="Restore an earlier version of a page"),

            H("Compare two versions"),
            P("**Page history** under the title of a published page (once it has more than one version), or **Page history and comparison** in the editor, opens the page's history. "
              "Readers of the space can open it for published pages; people who edit pages can for every page."),
            SHOT("page-history-and-versions-compare.png", "Page history comparing two versions side by side, with an added and a changed block"),
            STEPS([
                ("Open the page and choose **⋯ → Page history**.", "page.more"),
                ("Pick the two versions in **Compare** and **With**. The newest against the one before is picked for you.", "page-history.compare"),
                "Switch between **Inline** and **Side by side**, and select **Show … unchanged blocks** to see what stayed the same.",
            ], howto="see-page-history", task="See a page's history and compare two versions"),
            UL([
                "Pick the two versions in **Compare** and **With**: by default the newest against the one before.",
                "**Inline** shows the changes in one column, **Side by side** in two (on wider screens).",
                "Added and removed words are marked inside each block, and a change the text doesn't show (an image's caption, a table cell, a box's settings) is named under it.",
                "A changed cover, picture, slide deck or other replaced file is shown at the top, the older one beside the newer one, even when the words are the same.",
                "Unchanged parts are folded; select **Show … unchanged blocks** to see them.",
            ]),
            SHOT("page-history-files.png", "Page history: the older and newer cover side by side with Width changed, and a replaced slide deck shown before and after"),
            P("People who edit the page can switch **Show** to **Draft history** to compare snapshots of the draft the same way. See [Drafts & publishing](drafts-and-publishing.html#draft-history)."),

            H("What changed, in words"),
            P("While [Kee](kee.html) is on, comparing two published versions offers **What changed, in words**: Kee describes the changes between them in a few plain sentences, above the comparison."),
            SHOT("page-history-change-summary.png", "Page history comparing version 3 with version 4, with What changed from version 3 to 4 written by Kee above the marked changes"),
            STEPS([
                ("Open the page and choose **⋯ → Page history**.", "page.more"),
                ("Pick the two versions in **Compare** and **With**.", "page-history.compare"),
                "Select **What changed, in words**. The description appears as it is written; **Hide the summary** folds it away.",
            ], howto="describe-changes-between-versions", task="Have Kee describe in words what changed between two versions of a page"),
            UL([
                "A description is made once for each pair of versions and language, then reused by everyone who compares the same two: the footer says **reused without a new request** or **made just now and kept for other readers**. Making a new one counts as one request against your [daily limit](kee.html#your-daily-limit).",
                "When the versions differ in many places, Kee describes the first of them and says so; the comparison below always shows everything.",
                "Two versions with the same content say **Nothing to describe**.",
                "Not offered in a space where Kee is off, or when an administrator turned **Change summaries** off.",
                "Kee can be wrong: the marked comparison is what really changed.",
            ]),

            H("Versions written with Kee"),
            P("When a result from [Kee](kee-editor.html) was put on a page, the next published version is marked **with Kee**: in the **Compare** and **With** pickers of the page history and in the editor's versions. The mark says only that the version holds text applied from Kee, not who used it or which words."),
            SHOT("kee-history-mark.png", "Page history comparing version 1 with version 2, marked with Kee"),
            P("The same goes for a change Kee proposed and you applied in [Ask Kee](ask-kee.html#proposed-changes). A version published from a draft that an [outside AI app](connect-ai-apps.html) wrote into is marked **With an AI app** instead, and names the app. These marks show while Kee or outside AI apps are on; the audit log says how every version came about either way."),
            P("A space's admins can also tell readers: with **Tell readers when a page holds text written with Kee** on in the space's **Settings → Kee**, such pages show \"Parts of this page were written with Kee and checked by its authors.\" above the text. See [Kee in a space](kee-data.html#kee-in-a-space)."),

            H("Deleted pages"),
            P("Deleting a page moves it, with the pages under it, to the space's trash, where people who can edit pages can restore it with all its versions until it is removed for good. "
              "See [Pages & the page tree](pages-and-the-page-tree.html)."),
        ])),

    ("comments", dict(
        label="Comments", title="Comments", icon="list",
        desc="Comment on a page or on part of it, reply, mention people and resolve threads",
        keywords=["comment", "comments", "reply", "thread", "inline comment", "resolve", "reopen", "mention", "@",
                  "rich comment", "formatting", "image in a comment", "screenshot", "link", "code block", "rewrite comment", "kee"],
        blocks=[
            H("Overview"),
            P("People signed in who can read a page see its comments under it. Anyone with the space's Commenter, Editor or Admin role can comment and reply; Viewers read them."),
            SHOT("comments-threads.png", "Comments under a page: a thread with a reply, the filter and the comment box"),
            P("The list starts with the open threads; the menu at its right switches to **Resolved** or **All**. When every thread is resolved, choose **Show resolved comments** to see them."),

            H("Comment and reply"),
            STEPS([
                "Open the page and go to the end of its text.",
                ("Click **Add a comment…** and write. Type **@** to mention someone.", "page.comment"),
                "Select **Comment**. The people watching the page are told.",
            ], howto="comment-on-a-page", task="Comment on a page"),
            UL([
                "Write in **Add a comment…** under the page and select **Comment**.",
                "**Reply** answers a thread. Replies go one level deep, up to 50 per thread.",
                "Type **@** to mention someone (when you may see people in the space): they get an alert. Mentions reach only people the space allows.",
                "A comment is plain text, up to 5,000 characters, unless you open the formatting editor (below). The address of a page or a Planner item shows its [current title](links-and-dates.html).",
            ]),

            H("Formatting, links and images"),
            P("The comment box stays a simple text box. When a comment needs more, open the full editor: **Formatting** under the box takes what you wrote into it."),
            SHOT("comments-rich-editor.png", "A comment opened in the formatting editor: bold text, a list, a link and a screenshot"),
            UL([
                "The editor's toolbar has bold, italic, underline, strikethrough, code, link, bulleted and numbered lists, quote, code block and date. **@** mentions people as in the box, and **[[** finds a page or work item to link to.",
                "**Add an image** (beside **Formatting**), the image button in the editor, pasting a screenshot or dropping an image adds it: PNG, JPEG, GIF or WebP, up to 20 MB and 10 images per comment.",
                "**Plain text** folds the editor back into the box while the comment has no formatting or images.",
                "On a phone the editor opens full screen. Close it to see the page; your comment is kept until you post it.",
                "Formatted comments work for comments under a page, replies, comments on part of a page and the editor's Comments tab. Comments on a whiteboard stay plain text.",
                "Images you add are seen only by you until you post the comment, then by everyone who can read the page's comments. Images in a comment you never post are deleted after a day.",
            ]),

            H("Rewrite a comment with Kee"),
            P("Where Kee's writing help is on, **Ask Kee** under the comment box rewrites what you wrote: **Improve writing**, **Shorten** or **Fix spelling and grammar**, a tone, a translation, or your own request such as *make it more direct*. "
              "You see what changed, can ask for more changes, then choose **Use this** to put the result in the box or **Keep mine**. Nothing is posted until you post it. See [Writing with Kee](kee-editor.html#rewrite-a-comment)."),
            SHOT("comments-kee-rewrite.png", "Kee rewriting a comment: the changes marked, Use this, Keep mine and Try again"),

            H("Comment on part of a page"),
            P("On a published page, everyone who can comment selects the text and chooses **Comment**. They can also [suggest an edit](selected-text.html#suggest-an-edit), which the page's editors accept or decline. See [Selected text](selected-text.html). "
              "In the editor, select the text, then use the comment button in the toolbar or right-click it. "
              "The thread shows the text it is about (**On part of the page**), and **Show in the page** finds it. If that text is later removed, the thread says so and stays."),

            H("Resolve, edit and delete"),
            TABLE(["Action", "Who"], [
                ["**Resolve** and **Reopen** a thread", "The person who started it, and anyone who can edit pages in the space"],
                ["**Edit comment**", "The person who wrote it"],
                ["**Delete**", "The person who wrote it, and the space's admins. Deleting a thread's first comment deletes its replies."],
            ]),
            P("**Show comments** switches between **Open**, **Resolved** and **All** threads."),

            H("Alerts"),
            P("A new comment tells the people it mentions, and otherwise the earlier people in the thread and the page's watchers, each once and never the writer. "
              "Editing a comment tells only people newly mentioned in it. See [Alerts](alerts.html)."),
        ])),

    ("editing-together", dict(
        label="Editing together", title="Editing Together", icon="users",
        desc="Several people in one page at once: cursors, who is editing, and what happens offline",
        keywords=["collaboration", "real time", "live", "co-editing", "together", "presence", "cursor", "offline", "connection",
                  "reconnect", "websocket"],
        blocks=[
            H("Overview"),
            P("Everyone who edits a page works on the same draft at the same time. Changes appear for the others as you type, each person's cursor shows with their name, "
              "and nothing anyone writes overwrites someone else's work: changes made at the same moment are merged."),
            SHOT("editing-together-presence.png", "Two people in one page: both faces at the top of the editor, and the other person's cursor with their name"),
            UL([
                "The faces at the top of the editor show who has the page open: you first, then the others, each with their profile picture, or their initials when they have none. Point at the faces to read the names.",
                "Undo takes back your own changes, not other people's.",
                "Restoring a version or a draft snapshot changes the draft for everyone, as one change.",
            ]),

            H("Who can join"),
            P("People with the space's Editor or Admin role, signed in in the browser. Readers never see the live draft: they see the published version until the next publish. "
              "If your access changes or your session ends while a page is open, editing stops within half a minute and the editor says why."),

            H("When the connection drops"),
            P("You can keep typing. The editor says **Offline. Your changes are kept in this tab and saved when the connection returns.** "
              "When it returns, your changes are sent and merged with what others wrote meanwhile. Keep the tab open until it says **All changes saved**: changes not yet saved live only in that tab."),
            NOTE("If the editor says live editing can't connect, the server's reverse proxy may not pass live connections on. Tell your administrator: the [install guide](install.html) has the setting."),

            H("Limits"),
            P("A page's draft can hold a lot of content, but a single very large change, or a page that has reached its size limit, is refused: the editor stops and asks you to undo the last change or split the content into more pages."),
        ])),

    ("copies-and-templates", dict(
        label="Copies &amp; templates", title="Copies and Templates", icon="file",
        desc="Copy a page into any space you write in, start pages or whole page trees from templates, and write a space's own templates",
        keywords=["copy", "duplicate page", "template", "templates", "page template", "blueprint", "page tree", "template library", "template editor", "customise", "save as template", "start from"],
        blocks=[
            H("Copy a page"),
            P("**Copy** in the reading view (or Page details in the editor) makes a new page with this page's content and images:"),
            STEPS([
                "Select **Copy**|Signed in, you can copy any page you can read.",
                "Pick the title, space and place|The title starts as \"… (copy)\". **Space** lists the spaces where you can add pages, and **Put it under** picks a page there or the top level.",
                "Select **Copy page**|The copy starts as a draft.",
            ]),
            UL([
                "If you edit the page, the copy takes its current draft; otherwise the latest published version.",
                "Pages under it aren't copied.",
                "Up to 100 images (256 MB together) are copied with it; the Wiki tells you if some weren't.",
            ]),
            SHOT("copies-and-templates-copy.png", "The Copy dialog: title, space and where the copy goes"),

            H("Start from a template"),
            P("When you create a page, **Start from** offers **Empty page** and the templates you can use in this space: the space's own under **This space**, and the ones your administrators keep for every space under **Library**. "
              "Search them, or pick a group such as **Meetings** or **Engineering**."),
            SHOT("pages-new-page.png", "New page: a template with pages picked, the pages it creates and a preview of its top page"),
            UL([
                "A template is **one page** or **a tree of pages**. One with a pages badge (such as **6 pages**) creates its top page with your title and every page under it, all as drafts, in one go. The button says how many: **Create 6 pages**.",
                "The preview shows the pages a template creates and the content of its top page before you create anything.",
                "A page under the top page keeps the title the template gives it. If a page beside it already has that title, the top page's name is added (**Goals and scope – Hermes rollout**).",
                "Pages keep their content when the template changes later.",
            ]),
            P("The library starts with twelve ready-made templates: Meeting notes, Decision record, How-to guide, Postmortem, Product requirements, Retrospective, Service runbook and Weekly status report (one page each), and Knowledge base, Project workspace, Software release and Team space starter (a tree of pages each). Your administrators can change them and add their own."),

            H("A space's templates"),
            P("Space admins manage what the space offers under **Templates** in the space's Settings tab."),
            SHOT("copies-and-templates-space.png", "A space's Templates settings: its own templates, and the library's with a switch for this space"),
            UL([
                "**This space's templates** are the space's own: up to 100, with names unique in the space. Each has **Edit** (name, description, group and icon), **Edit content**, **Add to library** (for people who manage the library) and **Delete**.",
                "**From the library** lists the templates kept for every space. Switch one off to hide it from this space's **New page**; other spaces aren't affected.",
                "**Customise** keeps this space's own version of a library template. It opens in the template editor, is marked **Customised**, and is offered here instead of the library's. **Reset to library** deletes the copy and offers the library's version again.",
                "Deleting or changing a template never changes pages made from it.",
            ]),

            H("Write or edit a template"),
            P("**New template** opens the template editor on an empty template, and **Edit content** opens it on an existing one. It is the page editor with a list of the template's pages beside it."),
            SHOT("copies-and-templates-editor.png", "The template editor: the template's pages and details on the left, the selected page's content on the right"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Templates** under **Content** in the settings list.", "space-tabs.templates"),
                ("Select **New template**. The template editor opens on an empty template.", "space-templates.new"),
                "Give it a name under **Details**, write the top page, and add more pages under **Pages** if the template should create several.",
                ("Select **Save**. The template is offered under **New page** in this space at once.", "space-template.save"),
            ], howto="create-a-space-template", task="Create a page template for a space"),
            UL([
                "**Pages**: **Top page** is the page that takes the title people type. **Add page** adds a page under it; each page's menu has **Rename**, **Add page under it**, **Move up**, **Move down**, **Move in a level**, **Move out a level** and **Delete page**. Select a page to edit its content.",
                "**Details**: the name, an optional description shown when people pick a template, an optional group, and an icon.",
                "**Save** saves the details, every page and its content together. Leaving with unsaved changes asks first. If someone else saved the template while you were editing, your save is refused: reload to get their version.",
            ]),
            TABLE(["Limit", "Value"], [
                ["Pages in one template", "50, counting the top page"],
                ["Levels", "5, counting the top page"],
                ["Page titles", "Unique among the pages beside them"],
                ["Content", "Text, tables and blocks. Templates hold no images or videos, and people can't be mentioned while editing one."],
            ]),

            H("Make a template from a page"),
            P("**Save as template** in a page's Page details saves the page's draft as it is now, without its images, as a **New template**, or replaces an existing one (**Replace one** keeps its name and description). "
              "**Include child pages** makes the pages under it that you can read part of the template. **New template** in the space's Templates settings offers the same under **From an existing page**."),
            SHOT("copies-and-templates-save.png", "Save as template: a new template's name and description"),
        ])),

    ("attachments-and-media", dict(
        label="Images &amp; videos", title="Images and Videos", icon="grid",
        desc="Add images with captions and videos (uploaded or from an allowed site) to a page; other files are in Files and attachments",
        keywords=["image", "images", "picture", "frame", "frames", "polaroid", "shadow", "circle", "upload", "paste", "drag", "caption", "alt text", "figure", "video", "youtube",
                  "vimeo", "subtitles", "attachment", "attachments", "file"],
        blocks=[
            H("Images"),
            P("Add an image with the image button in the editor's toolbar, by pasting it, or by dropping the file onto the page. PNG, JPEG, GIF and WebP images up to 20 MB are taken, at most 16,384 pixels a side and 50 million in all."),
            P("Select an image to open its settings:"),
            TABLE(["Setting", "What it does"], [
                ["**Alternative text**", "Describes the image for people who can't see it. Leave it empty only for a decorative image."],
                ["**Caption**", "One line under the image. With **Figure numbers** on in Page details, captioned images are numbered Figure 1, Figure 2, … for readers."],
                ["**Width**", "Small (a quarter), Medium (half), Large (three quarters) or Full width."],
                ["**Position**", "Left, Center or Right."],
                ["**Frame**", "**Plain** (the default), **Polaroid** (a white card with the caption inside), **Shadow** (the picture lifted off the page) or **Circle** (cropped to a round, at most half the column wide, for portraits and logos)."],
            ]),
            SHOT("page-image-frames.png", "Four images on a page: Polaroid, Shadow, Circle and no frame"),
            P("Frames are offered once every server of the installation runs the version that brought them (see [Upgrades](upgrades.html#new-blocks-during-an-upgrade)). Framed pictures imported from Confluence keep their frame (see [Plugin macros](confluence-import.html#plugin-macros))."),
            SHOT("attachments-and-media-image.png", "The image settings dialog: alternative text, caption, width, position and frame"),
            P("**Remove image** takes it out of the draft; readers keep seeing it in the versions that have it. Images pasted from other websites aren't taken: download and add the file."),

            H("How readers see images"),
            P("A page shows a smaller, compressed copy of each picture, so it opens quickly on a slow connection too. A picture loads when the reader scrolls near it. Pictures added before this was introduced get their copies the first time someone opens the page."),
            UL([
                "**Click a picture** to open the original over the page, as sharp as it was uploaded, with a button to download it. A picture that is a link opens its link instead.",
                "Animated images, small images and images a copy wouldn't make much smaller are shown as they were uploaded.",
                "The copies are only for people who may see the picture: access is checked each time it is shown, as for the original. They don't count towards the page's 1 GB.",
            ]),

            H("Videos"),
            P("Add a video from the toolbar or the **/** menu. **Where the video comes from** is either:"),
            UL([
                "**Upload a file**: MP4 or WebM, up to 200 MB. A poster frame is taken from it when it's added. Add **Subtitles (optional)** as a WebVTT (.vtt) file up to 512 KB, with its language (such as `en` or `pt-BR`). Readers play it in the browser's own player; it plays where the browser supports its format (H.264 MP4 and VP9 WebM play nearly everywhere).",
                "**Link from a video site**: paste a link to a video on a site your administrator allows (YouTube and Vimeo when allowed, and others they add in Settings → Security → Video sites). A YouTube or Vimeo page link is turned into its player, keeping the start time.",
            ]),
            P("Both take a **Caption**, a **Start at** time (m:ss) and a width. In the editor a linked video shows as a card naming its site; readers get the site's player. If a site is taken off the list, its videos show a notice instead."),
            SHOT("attachments-and-media-video.png", "The Video dialog: upload a file or link from an allowed video site"),

            H("Limits"),
            TABLE(["Limit", "Value"], [
                ["Image", "20 MB, 16,384 pixels a side, 50 million pixels"],
                ["Video", "200 MB, MP4 or WebM"],
                ["Subtitles", "512 KB, WebVTT, one track per video"],
                ["Per page", "500 files and 1 GB together"],
            ]),
            P("PDFs and any other files (Word, Excel, archives…) can be attached too, up to the size your administrator sets, and shown as a File block, an attachments list or a gallery: see [Files and attachments](files-and-attachments.html)."),

            H("Who sees them"),
            P("People who edit a page see every image and video in its draft. Readers see only those in a published version of the page, and files uploaded through an [attachments list](files-and-attachments.html#attachments-list)."),
        ])),

    ("labels-and-feedback", dict(
        label="Labels &amp; feedback", title="Labels and \"Was this page helpful?\"", icon="tag",
        desc="Label pages and spaces across the Wiki, find pages by label, manage labels in Settings, and tell a page's owner whether it helped",
        keywords=["label", "labels", "tag", "tags", "settings labels", "rename label", "merge labels", "remove label", "label filter", "helpful", "was this page helpful", "like", "dislike", "feedback",
                  "rating", "vote"],
        blocks=[
            H("Labels"),
            P("Labels group pages across spaces, such as `runbook` or `onboarding`. They are shared by the whole Wiki: the same label in two spaces is one label."),
            UL([
                "People who edit a page add labels under **Labels** in Page details: type one and press Enter or a comma, or pick a suggestion. Up to 50 per page.",
                "A label is letters, digits, `-`, `_` or `.`, without spaces, up to 50 characters, and is kept in lower case.",
                "Labels show at the end of a published page. Signed in, select one to open the [search results](search.html) filtered by that label: every published page and post with it, in the spaces you can read. Add more labels or other filters there.",
                "Spaces carry labels too, up to 10 each, set by the space's admins in its settings ([Spaces](spaces.html#icon-labels-and-category)), and the space list can be filtered by a label.",
            ]),
            STEPS([
                ("Open the page and select **Edit**.", "page.edit"),
                ("Open **Page details**, the side panel of the editor, if it is hidden.", "page-edit.details"),
                ("Under **Labels**, type a label and press Enter, or pick a suggestion. It is saved at once.", "page-edit.labels"),
                "To take a label off, select the **×** next to it.",
            ], howto="label-a-page", task="Add a label to a page or remove one"),
            STEPS([
                "Select a label at the end of a page, or search for something and open the results page.",
                ("Open the filters (on a phone, **Filters**).", "search.filters"),
                "Under **Label**, select **Add a label**, type the first letters and pick the label. Add more labels the same way; tick **Has every label** to find only pages with all of them.",
            ], howto="find-pages-with-a-label", task="Find every page that carries a label"),
            NOTE("**Labels** is no longer in the left navigation: a label's own page and `/labels` addresses open the search results with that label. Managing labels moved to **Settings → Labels** (below)."),

            H("Manage labels in Settings"),
            P("Administrators who manage labels (`wiki_labels:manage`, super admins by default) open **Settings → Labels**. It lists every label with how many pages and spaces carry it; **Find a label** finds one by its first letters, and selecting a label opens the search results with it."),
            SHOT("settings-labels.png", "Settings → Labels: every label with its pages and spaces, and Rename and Remove beside each"),
            UL([
                "**Rename** changes a label on every page and space. Renaming to a label that exists merges the two; the dialog warns before it does.",
                "**Remove** takes the label off every page and space, after you confirm. This can't be undone.",
                "Selecting a space count opens the space list filtered by the label.",
            ]),
            STEPS([
                "Open **Settings** and select **Labels**.",
                "Find the label under **Find a label**.",
                "Select **Rename** beside it, type the **New name** and select **Rename**. If a label with that name exists, the two become one.",
                "Or select **Remove** and confirm: the label comes off every page and space.",
            ], howto="rename-or-remove-a-label", task="Rename, merge or remove a label everywhere in the Wiki"),

            H("Was this page helpful?"),
            P("Under a published page, signed-in readers answer **Was this page helpful?** with **Yes** or **No**, and can change or take back their answer."),
            UL([
                "After **No**, you can say **What’s missing or wrong?** in a note of up to 1,000 characters. The note goes to the page's creator and the space's admins **without your name**; the creator gets an alert.",
                "Everyone sees how many people found the page helpful. Names of people who liked it show to those who may see people in the space.",
                "In the editor, **Was it helpful?** in Page details shows the counts and, for the page's creator and the space's admins, the notes.",
            ]),
            SHOT("labels-and-feedback-helpful.png", "Was this page helpful? after a reader answered No, with the note field"),
            P("Pages marked unhelpful most often show in [content health](analytics.html#content-health)."),
        ])),

    ("import-and-export", dict(
        label="Import &amp; export", title="Import and Export", icon="briefcase",
        desc="Bring Markdown or a Confluence space into a space, and download a page as Word or PDF",
        keywords=["import", "export", "markdown", "md", "zip", "confluence", "word", "docx", "pdf", "download", "print"],
        blocks=[
            NOTE("To take a whole space, or one page with everything under it, to another wiki or keep it as a backup, export it as a space archive instead: see [Export a space](space-export.html)."),
            H("Download a page as Word or PDF"),
            P("Open a published page's **⋯** menu and choose **Download Word document (.docx)** or **Download PDF**. In the editor the same menu has them once the page has a version. "
              "Anyone who can read the page can download it, readers who aren't signed in too."),
            SHOT("import-and-export-download.png", "A page's ⋯ menu with Download Word document and Download PDF"),
            UL([
                "The file holds the published version you are looking at, never the draft: heading and figure numbers, tables of contents, lists, tables, code, boxes, images with captions, and the content of blocks that show other pages you may read.",
                "PNG, JPEG and GIF images are included; other images and videos become a note or a link.",
                "The Word file shows every language. The PDF draws Latin, Greek, Cyrillic and Japanese text; other scripts and emoji don't show there yet, so use Word for them. Pages are A4.",
                "A very large page can take too long to turn into a file; try again later or download a smaller page. When many people export at once, the Wiki asks you to try again in a moment.",
                "A [blog post](blogs.html)'s file starts with its title, its date and authors, and its cover image.",
                "File blocks print as a line with the file's name, kind and size, linked to the file; an attachments list as the files you may see (up to 100); a gallery as its images one under another (up to 24). A PDF shown in the page isn't drawn, only its line.",
                "Pages by label, Blog posts, Contributors, Change history and Task report blocks print as lines with their details, as you may see them; a link card as a box with its title, description, site and address. Dates are written in your language.",
            ]),
            SHOT("export-blog-post-pdf.png", "The first page of a blog post downloaded as PDF: title, date and authors, cover image"),

            H("Import Markdown"),
            P("A space's admins import Markdown on the **Import** tab of the space's settings: one `.md` file, or a `.zip` of a folder of `.md` files with their images."),
            UL([
                "Each folder becomes a page holding its files' pages; a folder's `index.md`, `README.md` or `_index.md` is that page's text.",
                "A file's title comes from its front matter `title`, else its first top-level heading, else its name. A leading number (`02-setup.md`) sets the order and is left out of the title.",
                "Tables, task lists, strikethrough, links between the files and the images they show are kept. HTML inside the Markdown is left out.",
                "Importing the same folder again into the same space updates the pages it made, except pages edited here since.",
            ]),
            P("The upload is checked first, and nothing is written until you start the import from its report. Each page gets one version."),
            SHOT("import-and-export-report.png", "The Import tab's report for a checked export, before the import starts"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                "Open the **Import** tab and select **Choose file**: a Confluence space export (`.zip`), one `.md` file, or a `.zip` of Markdown files.",
                "Wait while it uploads and is checked. Nothing is written to the space yet.",
                "Read the report. Choose **Where the pages go** (the top level, or under a page with **Change**), and for a Confluence export the **Versions** (all or the latest only) and where blog posts go.",
                "Select **Import N pages**. **Cancel import** stops it after the page it is writing; **Discard this export** drops a checked upload. **Earlier imports** lists what was imported before.",
            ], howto="import-pages-into-a-space", task="Import a Confluence space export or Markdown files into a space"),
            P("After an import, Kee can find the imported pages that need tidying (blocks that did not come across, empty layout, headings, links that had no target) and propose a tidied version of each for you to apply. See [Tidy imported pages with Kee](kee-import-cleanup.html)."),

            H("Import from Confluence"),
            P("A Confluence space export (Space tools → Export, XML, full export, as a `.zip`) is imported the same way, with its page tree, versions, comments, labels, images and videos, and people matched by email. "
              "See [Import from Confluence](confluence-import.html) for the steps and what converts."),
            P("When the export has blog posts and the space's [blog](blogs.html) is on, the report asks **Where blog posts go**:"),
            UL([
                "**On the space's blog** (the default): each becomes a post on the Blog tab, dated when it was written in Confluence, with its authors where they have an account here. Followers aren't alerted about imported posts.",
                "**Under a page**: as before blogs came to the Wiki, the posts become pages under a page with the title you give.",
            ]),
            P("With the space's blog off, blog posts always go under a page."),
            SHOT("import-blog-posts.png", "A checked Confluence export with a blog post: Where blog posts go, On the space's blog or Under a page"),
            H("What the import report says"),
            P("Before an import starts, its report counts what the export holds and what will change on the way. Besides pages, versions, comments and people, it can say:"),
            SHOT("import-report.png", "A checked Confluence export's report: files, files missing, a simplified filter and a widened list"),
            TABLE(["Line", "Means"], [
                ["**Files**", "The attachments that will be imported: images, videos, PDFs and any other file."],
                ["**N files can't be attached here**", "Files with a blocked extension or larger than the largest file your administrator allows (Settings → Security → Attachments) are left out."],
                ["**N files macros or links show are missing from the export**", "A macro or link names a file the export doesn't hold: it is kept as an imported macro or as text."],
                ["**N attachments lists have file name filters the wiki can't express**", "The list shows every file of its page. Edit its **File name filter** after the import if needed."],
                ["**N lists of pages or posts had filters the wiki doesn't have**", "An excluded label, a space that isn't in the Wiki, an author or a date range was dropped from a list of pages, of posts or of tasks: it may list more than in Confluence."],
            ]),
            P("Which macros become which blocks is listed in [How Confluence macros are imported](confluence-import.html#how-confluence-macros-are-imported). Macros of Confluence Cloud apps are offered to the Wiki's active plugins; the [Macro toolkit](macro-toolkit.html) turns its own app's macros into its blocks (see [Plugin macros](confluence-import.html#plugin-macros))."),
            NOTE("Imports are for the space's admins, and your administrator can turn them off or limit the upload size."),
        ])),

    ("blogs", dict(
        label="Space blogs", title="Space blogs", icon="rss",
        desc="Dated posts for a space's updates, announcements and stories: reading, following, writing and managing a blog",
        keywords=["blog", "blogs", "post", "posts", "announcement", "news", "updates", "follow", "featured", "co-author", "cover", "archive", "summary", "feed", "atom", "rss", "feed reader", "review", "approval", "notify followers", "company blogs", "dashboard", "latest posts", "confluence", "import", "export", "pdf", "word"],
        blocks=[
            H("Overview"),
            P("Every space can have a **blog**: dated posts for its updates, announcements and stories, newest first. A post is written, published, commented on and versioned like a page, but it isn't part of the page tree: it lives on the space's **Blog** tab, has an address of its own, a date, its authors, a summary and an optional cover image."),
            P("New spaces start with the blog on. In spaces that existed before blogs came to the Wiki, it is off until a space admin turns it on."),

            H("Reading a blog"),
            P("Open a space and choose the **Blog** tab. A post the space's admins featured comes first, then the published posts, newest first; **More posts** loads older ones. **Archive** on the side lists the months with posts: choose one to see that month's only, or **All posts** to go back."),
            SHOT("blog-tab.png", "A space's Blog tab: the featured post, the posts newest first, your drafts and the archive by month"),
            P("Open a post to read it: its cover, title, date and authors, the published text, its labels and its comments. When the authors closed comments, the post says so, and the comments it already has stay."),
            SHOT("blog-post.png", "A post as readers see it, with Edit for its authors and Feature for the space's admins"),
            P("If the blog is off, the space shows no **Blog** tab in its side bar, and an address that goes to the blog says the space has no blog. Posts written while it was on aren't shown in a list, but links to them still work. Space admins turn the blog on again in **Space settings → Blog**."),

            H("Following a blog"),
            P("**Follow** on the Blog tab adds you to the blog's followers; the tab shows how many there are. **Unfollow** takes you off again. You need to be signed in."),
            P("When a post is published for the first time, its blog's followers get an alert with a link to it (in the bell menu, and by email or digest as their alert preferences say). Its authors aren't told, nor anyone who can no longer read the space. Authors can turn this off for a small post, such as a correction; later publishes of a post tell nobody."),

            H("Following in a feed reader"),
            P("**Feed** on the Blog tab gives addresses a feed reader (Feedly, Thunderbird, Outlook and others that read Atom feeds) uses to show new posts: each post's title, summary, date, authors and a link."),
            UL([
                "**Public address of this blog**: shown when the space is public and its admins allow a public feed. Anyone can read it without signing in.",
                "**Your personal address**: choose **Make an address** to get two addresses, one for this blog and one for every blog you can read. They read the blogs as you, without signing in, so keep them to yourself. They are shown only once: copy them right away.",
            ]),
            P("Lost the address, or shared it by mistake? Choose **Make a new address**: the old one stops working. **Stop the address** turns it off. Signing out of your other sessions also stops it."),
            SHOT("blog-feed.png", "The Feed dialog: the blog's public address and your personal addresses, shown once"),

            H("The company Blogs page"),
            P("**Blogs** in the left menu gathers the posts of every blog you can read, newest first, twelve at a time with **Load more**. Each post shows its space (a link to that blog), title, summary, authors, date, and how many comments and likes it has."),
            UL([
                "**Following** shows posts from the blogs you follow; **All spaces** shows every blog. The page starts on Following when you follow at least one blog.",
                "**Space** narrows the list to one blog.",
                "**Blogs you follow** lists the blogs you follow, each a link to its Blog tab.",
                "**Feed** gives your personal feed address for every blog you can read (see [Following in a feed reader](#following-in-a-feed-reader)).",
            ]),
            STEPS([
                "Choose **Blogs** in the left menu.",
                "Pick **Following** for the blogs you follow, or **All spaces** for every blog you can read.",
                "Pick a blog under **Space** to see only its posts.",
                "Choose **Load more** to see older posts, or a post to read it.",
            ], howto="read-posts-from-every-blog", task="Read the newest posts of every blog you can read"),
            SHOT("blog-company.png", "The company Blogs page: Following and All spaces, the space filter, posts with their comments and likes, and the blogs you follow"),
            P("A space's posts appear here only while its admins keep **Show posts in the company Blogs page** on. While [anonymous access](anonymous-access.html) is on, visitors who aren't signed in see the posts of public spaces, without the tabs or a feed address."),

            H("Latest posts on your dashboard"),
            P("The **Latest blog posts** card of [your dashboard](dashboard.html) shows the five newest posts from the blogs you follow and from the spaces you are a member of, with **All blogs** to open the Blogs page. Add the card with **Customise** if you don't have it."),
            STEPS([
                "Choose **Dashboard** in the left menu.",
                "Find the **Latest posts** card and choose a post to read it.",
                "Choose **All blogs** to open the company Blogs page.",
            ], howto="see-the-latest-posts-on-your-dashboard", task="See the newest posts of your blogs on the dashboard"),
            SHOT("blog-dashboard.png", "The dashboard's Latest posts card"),
            P("Posts are also found by [search](search.html), by the words of their title. **Download** on a post saves it as Word or PDF, with its date, authors and cover image ([Import and export](import-and-export.html))."),
            P("A plugin your administrator installed may add a panel beside a blog's posts."),

            H("Blog posts on a page"),
            P("To show a blog's newest posts on a page, such as the space's overview, type **/blog** in the editor. The **Blog posts** block lists the latest posts of this space's blog, or of other blogs, with their date, authors and summary; its settings choose the blogs, labels, how many (3, 5 or 10) and whether to show the summaries. Each reader sees only posts they may read. See [Lists of pages and page information](lists-of-pages.html#blog-posts)."),
            SHOT("page-blog-posts-block.png", "A Blog posts block: the three latest posts of the space's blog, with their date, authors and summary"),

            H("Writing a post"),
            P("**New post** appears on the Blog tab for people who may write posts in the space: editors and admins, and commenters too when the space allows it (see [Managing a space's blog](#managing-a-space-s-blog))."),
            STEPS([
                "Choose **New post** and give it a title. The post starts as a draft that only you, its co-authors and the space's admins see.",
                "Write it in the editor, as you would a page. Several authors can write at the same time. See [The editor](editor.html).",
                "Give it a cover above the title, as you would a page: a new post starts with a pattern picked for it; use **Change cover** for another pattern, a brand image or your own image, **Reposition**, **Shuffle**, or the bin to remove it. See [Covers](covers.html#page-covers).",
                "In the editor's side panel, under **Post**, add a **Summary** (shown in lists and feeds, at most 300 characters), whether it **Takes comments**, whether to **Tell followers when it's published**, and its **Authors**.",
                "If the space reviews posts, ask for a review (see [Review before publishing](#review-before-publishing)).",
                "Choose **Publish**. The post appears on the Blog tab, dated the day it was first published; later publishes update it and keep that date.",
            ], howto="write-a-blog-post", task="Write and publish a post on a space's blog"),
            SHOT("blog-editor-post-settings.png", "The editor for a post: its cover above the title, and the Post panel with summary, comments and co-authors"),
            P("A post written before posts had covers keeps its cover image until someone gives it a cover above the title, which replaces it. Until then the **Post** panel shows it as **Earlier cover image**, with **Remove**."),
            P("Your unpublished posts are listed under **Your drafts** on the Blog tab, to pick up where you left off."),

            H("Review before publishing"),
            P("A space's admins can ask for every post to be reviewed before it is first published. Then **Publish** works only once someone who edits the space approved the post and no reviewer's request for changes is still open; the Post panel in the editor says where the post stands. Space admins can publish without a review, and later publishes of a published post need none."),
            STEPS([
                "In the editor, under **Reviews** in the side panel, choose **Ask for review** and pick one or more editors of the space, with a note and a date if you like.",
                "Each reviewer gets an alert. Opening the post shows them the draft as it is now, with the review requests under it, where they choose **Approve** or **Ask for changes**.",
                "After changes, ask the reviewer again: their newest answer is the one that counts.",
                "Once approved, publish the post.",
            ]),
            SHOT("blog-review.png", "A reviewer reading a draft post, with the review requests under it"),
            P("A reviewer reads the draft and its images and answers the request; they can't edit the post."),

            H("Co-authors"),
            P("A post's creator can add up to 10 co-authors, found by name among the space's people. Each must be someone who may write posts in the space. Co-authors edit, publish and change the post's settings as its creator does; the post lists them after its creator."),

            H("Who can change a post"),
            P("Only a post's authors and the space's admins edit a post, change its settings or delete it. Other editors of the space read it like everyone else and don't see its drafts. An author who can no longer write posts in the space (their role changed, or the blog was turned off) can no longer edit it; the space's admins still can."),
            TABLE(["You are", "Read posts", "Write posts", "Edit a post", "Feature a post, blog settings"], [
                ["Viewer", "Yes", "No", "No", "No"],
                ["Commenter", "Yes", "If the space allows", "Your own", "No"],
                ["Editor", "Yes", "Yes", "Your own", "No"],
                ["Admin", "Yes", "Yes", "Any", "Yes"],
            ]),

            H("Managing a space's blog"),
            P("Space admins find the blog's settings in **Space settings**, on the **Blog** tab:"),
            UL([
                "**Blog on**: shows the Blog tab's posts and lets people write them. Turning it off hides the posts and keeps them.",
                "**Who writes posts**: editors and admins, or commenters too.",
                "**New posts take comments**: the starting choice for new posts; each post's authors can still change it.",
                "**Show posts in the company Blogs page**: whether the space's published posts also appear on the Wiki's Blogs page, for everyone who can see the space.",
                "**Review posts before they are published**: a post's first publish needs an approval (see [Review before publishing](#review-before-publishing)).",
                "**Public feed**: while the space is public, anyone can follow its blog in a feed reader without signing in. Off, only signed-in people and personal feed addresses read it.",
            ]),
            STEPS([
                ("Open the space and choose **Space settings** in its left menu.", "space-rail.settings"),
                "Open the **Blog** tab.",
                "Change the settings you need (listed above).",
                "Choose **Save blog settings**.",
            ], howto="change-a-spaces-blog-settings", task="Turn a space's blog on or off and change who writes posts, comments, review and the feed"),
            SHOT("blog-settings.png", "Space settings, Blog: on or off, who writes posts, comments on new posts, the company Blogs page, review before publishing and the public feed"),
            P("Posts from a Confluence space export come in as posts of the blog when you import the export on the space's **Import** tab ([Import and export](import-and-export.html#import-from-confluence))."),
            P("To feature a post, open it and choose **Feature**: it moves to the top of the Blog tab until another post is featured or you choose **Stop featuring**. Only published posts can be featured."),
            STEPS([
                "Open the space's **Blog** tab and choose the post. It must be published.",
                "Choose **Feature**. The post moves to the top of the Blog tab.",
                "To end it, open the post again and choose **Stop featuring**.",
            ], howto="feature-a-blog-post", task="Feature a published post at the top of a space's blog"),
            NOTE("Changes to a blog's settings, to a post's own settings and to the featured post raise events that policies, automation and plugins can use (`blog.settings.update`, `blog.post.update`, `blog.post.feature`, `blog.follow`), and are in the audit log. A post's first publish raises `blog.post.publish`, which a policy can refuse; making a personal feed address raises `blog.feed.create` and stopping it `blog.feed.delete`. Creating, publishing and deleting a post also raise the page events with `kind` set to `blog`. See [Events](events.html)."),
        ],
    )),
    ("whiteboards", dict(
        label="Whiteboards", title="Whiteboards", icon="grid",
        desc="Live whiteboards in a space: drawing and planning together, facilitation, versions, the whiteboard block, phones and keys",
        keywords=["whiteboard", "whiteboards", "board", "canvas", "sticky", "sticky note", "drawing", "pen", "shape", "connector", "flowchart", "mind map", "retrospective", "brainstorm", "kanban", "frame", "timer", "voting", "dot voting", "private mode", "hide notes", "facilitation", "follow me", "versions", "history", "export", "svg", "pdf", "template", "enterprise", "keyboard", "screen reader", "items", "planner", "work item", "card", "sprint", "status", "assignee", "estimate", "story points"],
        blocks=[
            H("Overview"),
            P("A **whiteboard** is a live canvas in a space where people draw, write sticky notes, sketch flows and plan together, each seeing the others' cursors and changes as they happen. It sits in the space's page tree like a page, has its own history of versions, and can be shown inside a page with the whiteboard block."),
            SHOT("whiteboard-live.png", "A whiteboard with two other people on it: their cursors with names, a note one of them selected, the toolbar and the zoom bar"),
            NOTE("Whiteboards need an **Enterprise** licence ([Licensing](licensing.html)). Without one, the Create menu and the space don't offer them, and opening one says what it needs. Whiteboards made while the licence covered them stay in the page tree."),

            H("Reading and editing"),
            P("A whiteboard opens to read, like a page: the space's menu and page tree stay beside it, and nothing on it can be moved or changed by accident. Drag to move around, zoom, find, open cards' links, comment, and look at its history. If you may edit, you see other people's changes and pointers as they happen."),
            SHOT("whiteboard-reading.png", "A whiteboard open to read beside the space's page tree, with Comment, comments, History, full screen, the menu and Edit in the bar"),
            STEPS([
                "Choose **Edit** at the end of the bar (or press **E**) to draw. The whiteboard takes the whole width, with the toolbar and an **Editing** mark beside its name.",
                "Draw, write and move things. Everything is saved as you go.",
                "Choose **Close** at the end of the header to go back to reading, at the same place and zoom.",
            ]),
            SHOT("whiteboard-editing.png", "The same whiteboard being edited: the toolbar on the left, the Editing mark beside the name and Close at the end of the header"),
            UL([
                "**Full screen** (the two arrows in the bar) gives the whole window to the whiteboard, still to read. **Exit full screen** or **Esc** goes back.",
                "A whiteboard you just made, or duplicated, opens ready to edit.",
                "People who may not edit have no **Edit** button; see [Read-only view](#read-only-view).",
                "While someone runs a session (a vote, hidden notes, or **Follow me**), a bar over the whiteboard offers **Join** to those who may edit. It opens the editor, so you can vote and add notes.",
            ]),
            SHOT("whiteboard-full-screen.png", "A whiteboard read in full screen: its name and Read only at the start, Edit and Exit full screen at the end"),
            SHOT("whiteboard-join.png", "A whiteboard being read while a vote runs: the bar says a session is running and offers Join"),

            H("Making a whiteboard"),
            P("People who edit a space make whiteboards. Choose **Create → Whiteboard** in the header, or **New whiteboard** on a space's overview, then:"),
            STEPS([
                "Give it a **Name** and pick the **Space**, and under **Location** where it goes: the top level of the space or under a published page. Nothing goes under a whiteboard.",
                "Under **Start from**, pick a canvas type, a ready-made layout from the **Library** (see [Template library](#template-library)), or one of **This space's templates**.",
                "Optionally pick the **Background** (dots, grid or plain) and the **Canvas size** (endless, a 16:9 slide or A4). A slide or A4 board shows the page's edges, and **Zoom to fit** fits them.",
                "Tick **Hide notes until revealed** when people should write without seeing each other's notes first (a retrospective, a silent brainstorm). See [Private mode](#private-mode).",
                "Choose **Create whiteboard**. It is live at once: there is no draft and nothing to publish.",
            ], howto="make-a-whiteboard", task="Make a whiteboard in a space"),
            P("You can also ask Kee **Open a whiteboard for our retro in this space**: it proposes a whiteboard with a name, a canvas type and where it goes, and makes it when you select **Apply**. Open it from the link on the card."),
            SHOT("whiteboard-new.png", "The new whiteboard form: name, space, location, and the canvas types to start from"),
            TABLE(["Canvas type", "Starts with"], [
                ["**Blank**", "An empty canvas"],
                ["**Brainstorm**", "A topic in the middle and four zones (ideas, questions, risks, next steps) with notes ready"],
                ["**Retrospective**", "Three frames: Went well, To improve, Actions"],
                ["**Flowchart**", "A grid with snapping on, start and end shapes, a step, a decision and elbow arrows"],
                ["**Mind map**", "One idea in the middle with branches on both sides; Enter and Tab add nodes (see [Mind maps](#mind-maps))"],
                ["**Kanban**", "To do, Doing and Done columns with a card"],
            ]),
            P("The board's starting text is in the language of the person who made it. Everything on it can be changed after."),

            H("Tools"),
            P("While you edit, the toolbar is on the left (at the bottom on a phone). Each tool has a key, shown in its tooltip:"),
            TABLE(["Tool", "Key", "What it does"], [
                ["**Select**", "V", "Select, move, resize and turn items; drag on empty canvas to select several with a box, or hold Alt and drag to draw round them"],
                ["**Hand**", "H, or hold Space", "Move around the board"],
                ["**Pen** and **Highlighter**", "P, M", "Draw freehand in a colour and width; the highlighter is see-through. The pen can draw **Dashed** or **Dotted**. Hold Shift for a straight line"],
                ["**Smart shape**", "S", "Draw a rough circle, box, triangle, diamond, line or arrow and it becomes a clean one; hold Shift to keep your ink, or choose **Keep my ink** after"],
                ["**Eraser**", "E", "Removes the part of an ink stroke it passes over; hold Alt to remove whole strokes. Locked strokes stay"],
                ["**Sticky note**", "N", "Eight colours and three sizes; text shrinks to fit. **Show my name on new notes** tags notes with your name"],
                ["**Shape**", "R", "78 shapes in four sets, each with text; see [Shapes, lines and tables](#shapes-lines-and-tables)"],
                ["**Connector**", "L", "A straight, elbow or curved line, solid, dashed or dotted, with a choice of ends, attached to the items it joins: it follows them when they move"],
                ["**Text**", "T", "Free text on the board"],
                ["**Frame**", "F", "A named area that groups what is in it; moving the frame moves its items"],
                ["**Comment**", "C", "Pin a comment to a place or an item (see [Comments](#comments))"],
                ["**Laser pointer**", "K", "A trail everyone sees for a second, to point at something; nothing is kept"],
                ["**Table**", "", "A table of three by three cells to write in; see [Tables](#tables)"],
                ["**Image or file** and **Link card**", "", "Add images (PNG, JPEG, GIF or WebP) or any other file, also by dropping them on the board: a picture is shown as itself, any other file as a [file card](#file-cards). Or add a card linking a page, a whiteboard or a Planner item. Pasting an address makes a card too; see [Live links](links-and-dates.html)"],
            ]),
            P("Select items to get the bar above them: colour, fill and border, text size and alignment, line style and ends, opacity, order (front, back), **Lock**, **Duplicate**, and under **More**: **Copy the look** and **Paste the look** (one item's colours, line, text size and opacity given to others), group, align, distribute, copy and delete. Copy and paste work between whiteboards. Undo and redo take back only your own changes, never someone else's."),
            P("The ⋯ menu holds **Canvas** (background, size and snap to grid, for everyone), **Save as template**, **Duplicate** and the downloads."),

            H("Working together"),
            SHOT("whiteboard-people.png", "The faces of the people on a whiteboard, with their profile pictures or initials, and how many are here"),
            UL([
                "Everyone on the board sees each other's cursors with their names and what they are doing (drawing, typing, moving), their selections, and strokes and moves as they happen. The faces in the header show who is here, with each person's profile picture, or their initials when they have none.",
                "Click someone's face to **follow** them: your view moves with theirs until you move on your own.",
                "Changes are saved as you make them (**Live · saved**). If the connection drops, keep the tab open: your changes go out when it is back. After two minutes offline the board turns read-only until it reconnects, and nothing you changed is lost.",
                "Up to 50 people can be on one whiteboard at a time on each server.",
            ]),

            H("Reactions"),
            P("Select an item and a row of marks appears under it: 👍 ❤️ 🎉 😄 🤔 👀. Click one to react; click it again to take yours back. Each person can give each mark once per item, and everyone sees the counts under the item straight away."),
            SHOT("whiteboard-reactions.png", "Three notes on a whiteboard with reaction counts under them, and the row of six marks under the selected note"),
            UL([
                "A reaction is not a change of the item: it doesn't appear in undo and doesn't move the item's author or date.",
                "Reacting needs edit access to the whiteboard. Readers of the live board see the counts; the read-only view and exported pictures don't show reactions.",
                "While a vote is running, the vote buttons take the place of the reactions. Reactions go away with the item when it is deleted.",
            ]),
            H("Finding your way"),
            P("Three tools help on a large whiteboard. Their buttons sit beside the zoom buttons at the bottom of the board; on a phone, **Frames** and **Find on this whiteboard** are in the ⋯ menu."),
            SHOT("whiteboard-finding-your-way.png", "A whiteboard with the frames list open on the side and the find bar at the top showing 2 of 4, with the frame it found selected"),
            UL([
                "**Find on this whiteboard** (Ctrl+F, or ⌘F on a Mac): type words, then press Enter for the next item that holds them and Shift+Enter for the one before. The item is selected and brought into view, and the bar shows which find you are on, such as *2 of 5*. Capitals and accents don't matter. Notes, shapes, text, frame names, table cells, icons by their name and cards by their title are found; a note someone still keeps hidden is not. Escape closes the bar.",
                "**Map of the whiteboard**: a small picture of everything on the board, with the part on your screen outlined. Click or drag in it to look somewhere else; with the map focused, the arrow keys move the view. It hides while a side panel is open and is not shown on a phone.",
                "**Frames**: every frame with a small picture of what is in it. Click one to bring the whole frame into view. A frame without a name is listed as *Frame 3*, by its place.",
            ]),
            P("With edit access you can also tidy the frames from the list: the pencil renames a frame in place (Enter saves, Escape leaves it), and a frame moves by dragging it, with its up and down buttons, or with Alt and the arrow keys. The order is kept for everyone on the board. Until someone reorders, frames are listed in reading order: left to right, then down."),
            H("Presenting"),
            P("**Present** in the header (in the ⋯ menu on a phone) shows the whiteboard frame by frame, like slides. It needs edit access. The frames are shown in the order of the **Frames** list, starting with the selected frame, or with the first one when nothing is selected. Each frame fills the screen, the drawing tools step aside, and everyone on the whiteboard is asked to follow you, so they see what you see. Anyone can stop following and look around on their own."),
            SHOT("whiteboard-presenting.png", "A frame shown as a slide with the presentation bar under it: previous and next, the frame's name and 2 of 9, the laser pointer, how many people follow, the six cheers and End"),
            P("The bar at the bottom has what you need while you talk:"),
            UL([
                "**Previous frame** and **Next frame**, with the frame's name and its place, such as *Risks · 2 of 7*. The arrow keys, Page Up, Page Down and Space turn the slides too.",
                "**Laser pointer**: a trail that follows your pointer on everyone's screen and fades by itself.",
                "The time left, when a [timer](#timer) is running.",
                "How many people follow you.",
                "**Cheer**: six marks. One click sends the mark flying up on everyone's screen. People who follow you have the same marks in the bar that says whom they follow. Cheers are not kept anywhere.",
                "**End**, or Escape, brings the tools back and stops asking people to follow.",
            ]),
            NOTE("A whiteboard without frames can't be shown as slides: draw a frame around each part you want to show first. To present to people who are not on the whiteboard, share your screen in your meeting app."),
            H("Facilitation"),
            P("**Facilitate** in the header (in the ⋯ menu on a phone) opens tools to run a session for everyone on the board. Anyone who can draw on the whiteboard can use them; what they start, everyone sees in the bar at the top of the board."),
            SHOT("whiteboard-facilitation.png", "A retrospective being facilitated: the timer and voting in the bar, vote buttons on the notes, a note hidden until revealed, and the Facilitate panel"),
            H("Leading a session"),
            P("The **Session** part at the top of the Facilitate panel is for running a session with a group."),
            SHOT("whiteboard-session.png", "The Session part of the Facilitate panel: who leads, Lead this session, Save a session summary, and the switches for hiding names and the timer sound"),
            UL([
                "**Lead this session**: while you lead and are on the whiteboard, only you run the timer, voting, private mode and **Follow me**; for everyone else those tools are greyed out and the panel says who leads. **Stop leading** hands them back to everyone. If the leader leaves the whiteboard, everyone can use the tools again, so a session is never stuck. Leading is an agreement between the people on the board, not a permission: who may draw is still decided by the whiteboard's access.",
                "**Hide who made each note**: notes that show their maker's name stop showing it, for everyone, on the whiteboard, in its read-only view and in the list of items, until someone clears the tick. The names are not removed: they come back when it is switched off.",
                "**Play a sound for me when the timer ends**: two soft notes when the time is up. It is off until you tick it, and the choice is yours alone, kept in this browser.",
                "**Save a session summary**: keeps the whiteboard as it is now in its **History**, under a name such as *Session 30 Dec 2026 · 14 notes · 23 votes*. You can go back to it or rename it there like any named version.",
            ]),
            H("Timer"),
            P("Pick 1, 3, 5, 10 or 15 minutes. Everyone sees the same time left, whatever their computer's clock says. **Pause**, **Resume**, **+1 min** and **Stop** work for everyone. When it runs out, the bar says **Time's up** (screen readers announce it)."),
            H("Voting"),
            STEPS([
                "On the whiteboard, choose **Facilitate** in the header (in the ⋯ menu on a phone) and open **Voting**.",
                "Choose how many **Votes each** person has (up to 20) and, under **Where**, the frames to vote in, or none for the whole whiteboard.",
                "Choose **Start voting**. Each note and shape gets a **+** button; each click is a vote, and **−** takes one back. The bar shows how many votes you have left and how many people voted. The panel lists who has voted.",
                "Choose **End voting**. Every note shows its count, and the panel ranks the results: choose one to go to it. **Sort notes by votes** lines the voted-on notes up in each frame, most votes first (one undo brings them back; locked notes stay where they are). **Clear the results** removes them.",
            ], howto="run-a-vote-on-a-whiteboard", task="Run a dot vote on a whiteboard with Facilitate"),
            P("Results stay hidden until voting ends, so nobody follows the crowd."),
            H("Private mode"),
            P("**Hide notes until revealed** hides the notes other people add from then on: each person sees their own notes, and everyone else's as gray **Hidden until revealed** placeholders, until someone chooses **Reveal all notes**. The panel shows how many people are still writing. Notes that were on the board before stay visible, and hidden notes take no votes until they are revealed."),
            P("A board made with **Hide notes until revealed** starts in private mode, with its starting notes visible. Hidden notes are also hidden in the read-only view, thumbnails, downloads and search."),
            NOTE("Private mode is for focus, not secrecy: a hidden note's text reaches the browsers of everyone who can draw on the board."),
            H("Bring everyone here"),
            P("**Follow me** makes everyone on the board follow your view, so they see what you show; people who are reading follow too, and can **Join** to take part. Each person stops following when they move on their own; **Stop leading** ends it for all."),

            H("Mind maps"),
            P("On a mind map, select a node and press **Enter** to add a sibling or **Tab** to add a child, joined by a line. The map lays itself out: children on the side their branch is on, without overlaps, the centre where it was. Each addition is one undo step."),

            H("Comments"),
            P("People who may comment pin a comment to a place or an item: choose **Comment** (C), then click the whiteboard where it goes (**Cancel** or **Esc** stops); a pin on an item moves with it. **Comments** in the header lists the board's threads; **Show on the whiteboard** goes to one. Readers who may comment pin comments on the read-only view too. See [Comments](comments.html)."),

            H("Versions and history"),
            P("**History** in the header opens the versions on the side of the board. The board keeps a version on its own each time people stop changing it for a while (kept 30 days), and you can **Name the board as it is now** or name an automatic version; named versions are kept until deleted. Choose a version to see it, then **Restore this version** to put its items back as a new change everyone sees, or download it."),
            SHOT("whiteboard-history.png", "A flowchart with its history open: a named version and an automatic one"),
            P("**Download as SVG** or **Download as PDF** saves the board, a version or a frame."),

            H("Shapes, lines and tables"),
            P("The shapes panel opens beside the toolbar with the **Shape** tool. Shapes come in four sets: **Basic** (polygons, arrows, callouts, a cloud, a heart), **Flowchart** (document, subprocess, manual input, delay, stored data and the rest), **Software** (class, actor, package, component, note, lifeline, queue) and **Wireframe** (browser window, phone, button, text field, tabs, dialog). **Find a shape** searches all sets by name. Pick a shape, then click or drag on the board. A selected shape can be changed into any other from the bar above it, and keeps its text and colours."),
            SHOT("whiteboard-shapes-lines-tables.png", "Flowchart and software shapes, lines with different styles and ends, and two tables on a whiteboard"),
            P("Select a line for **Line** in its bar: the route, **Line style** (solid, dashed, dotted), **Line width** (thin to heavy), and what is at its **Start** and **End**: nothing, an arrow, an open arrow, a dot, a diamond or a bar. **Opacity** in the bar makes any item see-through (100%, 75%, 50%, 25%)."),
            P("The panel also has **Lanes**: pick how many and **Add as columns** or **Add as rows**. Each lane is a frame with a name, so what you drop in a lane belongs to it, and the lanes move together until you ungroup them. **Stamps** puts a mark such as 👍, ✅ or ❓ on the board, to move onto a note or a card."),
            P("**Icons.** Under the stamps, the panel has the product's icon set, about 2,000 icons. Type a name in **Find an icon** (for example *calendar*, *arrow* or *cloud*) and click an icon to put it in the middle of the view, in the pen's colour. An icon is an item like any other: move, resize, turn, group and copy it, change its colour, and choose **Thin** to **Heavy** for its line in the bar above it. Pictures and exports of the board show icons too."),
            SHOT("whiteboard-icons.png", "The shapes panel with the icon search showing icons for cloud, and three icons placed on the board"),
            H("Formatting text"),
            P("Text in a note, a shape or a text item can be formatted. While you write, a small bar above the text has **Bold**, **Italic**, **Underline**, **Strikethrough**, **Bulleted list**, **Numbered list** and **Link**. Select the words and press a button, or use **Ctrl+B**, **Ctrl+I**, **Ctrl+U** and **Ctrl+Shift+X** (Cmd on a Mac). Pressing the button again takes the formatting off."),
            SHOT("whiteboard-text-formatting.png", "A note being written with the formatting bar above it, beside notes with bold words, a bulleted list, a struck-out line and a link"),
            UL([
                "The formatting is written as marks round the words, which show while you write and turn into the look when you finish: `**bold**`, `*italic*`, `__underline__`, `~~strikethrough~~`. You can type the marks yourself.",
                "A line that starts with `- ` is a bullet and one that starts with `1. ` is numbered. **Enter** in a list starts the next item; **Enter** on an empty item ends the list.",
                "**Link** makes the selected words a link and waits for the address after `https://`. Only web addresses (http and https) become links. Select the item to see its links at the top of the board; each opens in a new tab. In the read-only view the words themselves are the link.",
                "Marks without their other half, or with a space just inside them, stay as you typed them, so `5 * 3 * 2` is not italic.",
            ]),
            NOTE("Pictures of the board (PNG, PDF, the preview in a page) and search show the words without the marks and without the bold or italic look. Text in tables, frame names and labels on lines is not formatted."),
            P("**Bending a line.** Select a line and drag the diamond in its middle: the line goes through the point you drag it to, as a corner on a straight line, a bow on a curved one and a moved middle piece on an elbow line. The bend follows when both ends move. **Remove the bend** in the line's bar makes it direct again."),
            H("Tables"),
            P("**Table** in the toolbar puts a table of three by three cells in the middle of the view. Double-click a cell to write in it: **Tab** goes to the next cell, **Enter** to the cell below, **Escape** finishes. Two people can write in different cells at the same time."),
            UL([
                "Select the table for **Table** in its bar: **Add a row**, **Add a column**, remove the last row or column, and **Heading row** (the first row shaded and bold).",
                "Select the table and drag a diamond on a line between two columns to make one wider and the other narrower. New columns start at the average width.",
                "Drag a corner to resize it; rows share the height evenly and columns keep their shares of the width. Fill, border, text size and alignment apply to the whole table.",
                "Copy cells in a spreadsheet and paste on the board: they arrive as a table. A copied table pastes into a spreadsheet as cells.",
                "A table has at most 30 rows and 30 columns, and 200 characters in a cell.",
            ]),

            H("Planner on a whiteboard"),
            P("When the wiki is [linked with Planner](agile-planner.html) and you have connected your account, a whiteboard shows work items as live cards and lets you change them without leaving the board. Everything is read and changed as you: you see only the items you may see in Planner, and you can change only what you may change there."),
            SHOT("whiteboard-planner-cards.png", "A whiteboard with Planner cards laid out by status: each card shows the key, type, summary, status, estimate and assignee"),
            H("Planner cards"),
            P("A Planner card shows the item's key and type, its summary, its status, its estimate in story points and who it is assigned to. The board keeps only the item's address, so each person sees the card as Planner shows the item to them: someone who may not see the item sees a plain link. Paste an item's address on the board to make a card, or add many at once (below). Make a card small and it shows only the key and the summary."),
            P("Select one card for its bar:"),
            UL([
                "**Status** lists the moves the item's workflow offers you now. When a move asks for something first (a field, an approval), the bar says so and **Open** takes you to the item in Planner.",
                "**Assignee** finds people the item can go to, or **Unassigned**.",
                "**Estimate** sets or clears the story points.",
                "**Open** shows the item's details in the panel the wiki's links use, and from there in Planner.",
            ]),
            P("A change is made in Planner at once, under your name, and the other people on the board see the card change within moments. **Undo** on the board never undoes a change in Planner: change it back from the card. When Planner refuses a change, the card says why and stays as it was."),
            SHOT("whiteboard-planner-card-bar.png", "A selected Planner card with its bar: status, assignee, estimate and Open"),
            H("Add from Planner"),
            STEPS([
                "Choose **Planner** in the toolbar (on a phone: the ⋯ menu).",
                "Pick where the items come from: **Search** (words, or a query in Planner's query language), a saved **Filter**, a **Sprint** of a Planner space, or the children of a **Parent** item.",
                "Tick the items you want, or **Select all**. One go adds up to 200 cards.",
                "Pick the **Layout**: a grid, columns by status, rows by assignee, columns by parent, or one of the planning layouts (see [Story map, roadmap and cycle planning](#story-map-roadmap-and-cycle-planning)).",
                "Optionally tick **Keep the frame in step** (below), then choose **Add**. The cards arrive in a new frame named after their source, as one step you can undo.",
            ]),
            SHOT("whiteboard-planner-add.png", "Add from Planner: a sprint chosen as the source, the items found, and the layout"),

            H("Story map, roadmap and cycle planning"),
            P("Three layouts of **Add from Planner** put the cards in a table of columns and rows, with a name over each column and before each row. Cards of the same column and row stack, and items without the thing a layout sorts by come last, under **None**."),
            TABLE(["Layout", "Across", "Down", "Good for"], [
                ["**Story map**", "A column for each parent (the step or epic)", "A row for each sprint", "Seeing what each sprint delivers of each step"],
                ["**Roadmap**", "A column for each month, by an item's due date, or its start date when it has no due date", "A row for each parent", "Epics and features over the coming months"],
                ["**Cycle planning**", "A column for each sprint", "A row for each Planner space", "Several teams planning the same sprints, with lines between cards as dependencies"],
            ]),
            P("They work with any source: a query such as `type = epic`, a saved filter or a sprint. A frame that follows a query keeps its layout when you bring it in step. The layouts place the cards; to change an item's sprint, dates or parent, open it in Planner, or use a sprint's frame (see [Sprint frames](#sprint-frames))."),
            SHOT("whiteboard-planner-story-map.png", "Planner cards as a story map: parents across the top, a row for each sprint"),
            H("Goal and team cards"),
            P("A whiteboard can also hold a card for a Planner **goal** or **team**. In **Add from Planner**, choose **Goals and teams**, type part of a name and choose **Add** beside the one you want. The tab is there when the linked Planner shows goals or teams to the wiki."),
            UL([
                "A **goal** card shows the goal's name, its progress as a percentage when it has key results, and its health (on track, at risk, off track or done).",
                "A **team** card shows the team's name and how many people are in it.",
                "Select a card and choose **Open in Planner** to go to the goal or the team.",
            ]),
            P("Only the card's address is kept on the whiteboard. What it says is read from Planner for each person looking, so someone who may not see the goal or the team in Planner sees **Not available to you**, and someone who has not connected their Planner account is asked to connect. Goal and team cards have no status bar and are left alone by frames that follow a query, dependencies and sprint frames."),
            SHOT("whiteboard-planner-goal-team.png", "A goal card with its progress and health beside a team card"),
            H("Frames that follow a query"),
            P("A frame added with **Keep the frame in step** remembers its search, filter, sprint or parent. Select the frame for its bar: it says how many items are new and how many no longer match, and **Refresh** adds cards for the new ones and removes the cards of those that left. Cards you moved stay where you put them. A frame never changes by itself, so nothing moves under people who are working on it. **Stop following** keeps the cards and forgets the query."),
            H("Turn notes into work items"),
            STEPS([
                "Select one or more sticky notes (up to 50) and choose **Create work items**.",
                "Pick the Planner space and the type. Each note's first line becomes the summary and the rest the description; change them in the list before you create.",
                "Choose **Create**. Each note is replaced by the card of its new item, and the item's **Wiki pages** in Planner name the whiteboard.",
            ]),
            P("Undo on the board brings the notes back; the items stay in Planner. A note Planner refuses stays a note, with the reason."),
            SHOT("whiteboard-planner-notes.png", "Create work items: three notes with their summaries, the Planner space and the type"),
            NOTE("Changing an item from a card needs a link that allows it. After the update that brings this, a Planner administrator chooses **Update access** for the linked wiki in Planner (**Settings → Applications → Linked instances**), and each person connects their account once more. Until then cards show items, and their bar says what is needed."),

            H("Lines as dependencies"),
            P("Draw a line from one Planner card to another and the board can save it in Planner as a dependency: the item at the line's end waits for the item at its start."),
            STEPS([
                "Draw a line between two cards of the same Planner and select it.",
                "In the bar, pick the kind of dependency (the kinds your Planner uses, such as **Blocks**) and the timing: **Finish to start** unless you choose another.",
                "Choose **Save as a dependency**. The line takes the colour of the dependency's health and Planner shows the dependency on both items.",
            ]),
            UL([
                "**Health colours.** A saved line is green when the dependency is on track, amber when it is at risk, red in a conflict, and grey when it is done or has no dates yet. Select the line to read it in words. The colours are for the live board; the read view and exports draw the line as it was drawn.",
                "**Dependencies Planner already has.** When items on the board depend on each other in Planner and no line shows it, the board offers **Draw dependencies from Planner** while nothing is selected.",
                "**Removing one.** Select a saved line and choose **Remove in Planner**; the board asks first, then removes the dependency and the line. If you delete a saved line, the board asks whether the dependency goes too. **Keep** leaves it in Planner.",
                "**Each person sees their own.** The board stores the line only. Whether it is a dependency is read from Planner as you, so a dependency between items you can't see stays a plain line for you.",
            ]),
            P("Lag, a note and the other details of a dependency are edited in Planner. A line to anything that isn't a Planner card is only a line."),
            SHOT("whiteboard-planner-dependencies.png", "Four Planner cards joined by lines in the colours of their dependencies: on track, in conflict and at risk"),

            H("Sprint frames"),
            P("A frame you add from a sprint with **Keep in step** is that sprint's frame. Put two or three side by side, with the backlog beside them, and plan by dragging."),
            P("**The backlog.** Under **Planner → Sprint**, the list starts with the backlog of each board, marked **Backlog**. Add it with **Keep in step** like a sprint. Dropping a card into the backlog's frame takes the item out of its sprint; dragging a card from it into a sprint's frame plans it. The backlog has no capacity, so its bar shows only the points on its cards."),
            P("For lanes by person, choose **Rows by assignee** when you add a sprint: each person gets a row with their cards."),
            P("**Start from Planner.** In Planner, a sprint on the plan screen of a board has a **Whiteboard** menu with **Open planning whiteboard** and **Start a retrospective whiteboard**. Either opens the new whiteboard form here in a new tab, in the Wiki space chosen for the Planner space, with the name filled in (a retrospective starts on the retrospective canvas). Change what you like and create it: the sprint's items are put on the board once, as cards in a frame that follows the sprint. The menu shows only while the Planner space has a Wiki space, and you need to be able to add pages to that space."),
            SHOT("whiteboard-planner-from-sprint.png", "The new whiteboard form opened from a sprint in Planner: the name Sprint 7 planning filled in and a note that the board starts with the sprint's items"),
            UL([
                "**Drag to move.** Drop a Planner card into a sprint's frame and its item moves to that sprint in Planner at once. A message confirms it with **Undo**, which moves the item back to the sprint it came from, or to the backlog, and the card back to its place.",
                "**Capacity.** The frame's bar adds up the story points on its cards. When the sprint has a capacity in points in Planner, the bar shows the points against it and turns red with the amount it is over.",
                "**When Planner says no.** If Planner refuses the move, for example because you may not plan sprints on that board, the card goes back where it was and the message says why.",
            ]),
            P("Only a card you drop yourself moves its item. Cards that **Refresh** places, and cards other people move, change nothing in Planner on your behalf. Dragging a card out of a sprint's frame onto the empty board leaves the item in its sprint."),
            NOTE("Sprint frames need a link that allows planning sprints. After the update that brings this, a Planner administrator chooses **Update access** for the linked wiki once more, and people connect to Planner again."),
            SHOT("whiteboard-planner-sprint-frames.png", "Two sprint frames side by side, one within its capacity and one over it, with a message offering Undo after a card was dropped"),

            H("Estimate together"),
            P("Select a Planner card that sits in a sprint's frame and choose **Estimate together** to size it as a team, with the sizes and rules of that sprint's board in Planner."),
            STEPS([
                "One person chooses **Start a round**. Everyone else on the board sees that the item is being estimated and chooses **Join**.",
                "Each person picks a size. The dialog shows who has picked, never what, until someone chooses **Show the picks**.",
                "All picks are shown at once. The size most people picked is suggested: choose the size you agree on and **Save to the item**, or **End without saving**.",
            ]),
            P("The saved size is the item's story points in Planner, and the card and the frame's capacity bar show it at once. The picks are kept by Planner, not by the wiki or the board, so nobody can read another person's pick early. Planner decides who may take part and who may save a size."),
            NOTE("This needs a link that allows team estimation: a Planner administrator chooses **Update access** for the linked wiki after the update, and people connect to Planner again."),
            SHOT("whiteboard-planner-estimate.png", "The Estimate together dialog after the picks are shown: three people's sizes and the agreed size ready to save"),

            H("Retrospectives that end in work"),
            P("Run the retrospective on a whiteboard, then turn what the team agreed on into action items of the sprint's retrospective in Planner."),
            STEPS([
                "Start the retrospective in Planner, so there is an open one to add to.",
                "On the board, select the notes that should become work and choose **Make Planner items**.",
                "Under **Make them**, choose **Action items of a retrospective**, pick the Planner space and the retrospective, and create them.",
            ]),
            P("Each note becomes an action item of that retrospective, and a card for it takes the note's place. The board is now tied to the retrospective: while nothing is selected, a bar shows its name, how many of its action items are done and how many from last time are still open. **Show on the board** adds a frame with the action items that have no card yet, last time's open ones included, so the next session can start by looking at them."),
            P("**Untie** ends the tie for everyone on the board and changes nothing in Planner. Planner decides who may make action items; a closed retrospective takes no more, and the dialog says so. The retrospective's own cards and votes in Planner are not shown on the board."),
            NOTE("This needs a link that allows running retrospectives: a Planner administrator chooses **Update access** for the linked wiki after the update, and people connect to Planner again."),
            SHOT("whiteboard-planner-retro.png", "A retrospective board whose bar says two of three action items are done and one is still open from last time"),

            H("Template library"),
            P("The library holds 33 ready-made layouts. Each is built from ordinary items (frames, notes, shapes, lines, tables), so everything in it can be moved, renamed, restyled or deleted, and its words are in your language."),
            SHOT("whiteboard-template-library.png", "The template library: the search field, the groups, and cards with a small picture of each layout"),
            TABLE(["Group", "Layouts"], [
                ["**Retrospectives**", "Start, stop, continue · Mad, sad, glad · Liked, learned, lacked, longed for · Sailboat · Incident review"],
                ["**Strategy**", "Strengths and threats · Four-box grid (effort and impact) · Urgent and important · Stakeholder map · Pros and cons · One-page business plan"],
                ["**Design and research**", "Customer journey · Empathy map · Persona · Wireframe: web page · Wireframe: phone screen · User flow · Service blueprint"],
                ["**Planning**", "Now, next, later · Weekly plan · Meeting agenda · Decision log · Who does what · Risk list · Project kickoff · Milestones"],
                ["**Engineering**", "System diagram · Decision tree · Team chart · Five whys"],
                ["**Workshops**", "Know, wonder, learned · Parking lot · Idea rounds"],
            ]),
            P("There are two ways to use one:"),
            UL([
                "**For a new whiteboard**: in the new whiteboard form, choose **Library** under **Start from**, pick a layout and create the whiteboard. It opens with the layout on it.",
                "**On a whiteboard you have open**: choose **Template library** in the whiteboard's ⋯ menu, pick a layout and choose **Add to the whiteboard**. It is added in the middle of what you are looking at, or beside everything on the board when something is already there, so it never lands on top of other items. The view moves to it, it is selected, and one undo takes it away. It needs edit access.",
            ]),
            P("Narrow the list with the groups, or type part of a name in **Find a template**. The library is the same in every space; a layout of your own is saved with **Save as template** (see [Templates and copies](#templates-and-copies))."),
            H("File cards"),
            P("A whiteboard takes more than pictures. Choose **Image or file** in the toolbar, or drop files on the board: a video, a sound, a PDF or any other file becomes a card that shows the file's name and what it is. It needs edit access. The file is kept with the whiteboard, like its images."),
            SHOT("whiteboard-file-cards.png", "A video card, a PDF card and a CSV file card on a whiteboard, with the video card selected and Play and Download at the top right"),
            P("Select a card (or click it in the read-only view) for what it offers, at the top right of the board:"),
            UL([
                "**Play**, for a video or a sound: it plays right there, over the board, for you alone. **Close the player** puts it away.",
                "**Open**, for a PDF: it opens in a new browser tab.",
                "**Download**, for every file.",
            ]),
            P("A card can be moved, resized, grouped, joined with lines and put in a frame like any other item, and **Find on the board** finds it by its file's name. The files follow the same rules as files on pages: the largest size and the blocked file types your administrators set under **Attachments**. A whiteboard holds up to 500 images and files together. A copy of the whiteboard takes its files along; a template made from it leaves them out, like images."),
            NOTE("Everyone who can open the whiteboard can open its files. Cards for wiki pages, other whiteboards and Planner items are **Link cards**: they show the current title and are added with **Link card** or by pasting an address."),
            H("Kee on the whiteboard"),
            P("Kee can help on a whiteboard. Choose **Ask Kee** in the whiteboard's ⋯ menu to open it beside the board. It is there when your organization has set up Kee with its writing help, you may use Kee, and the space has not turned Kee off. Kee only proposes: nothing on the whiteboard changes until you apply it."),
            SHOT("whiteboard-kee.png", "Kee beside a whiteboard: the four things it can do, and a proposed grouping with Apply and Discard"),
            TABLE(["Choose", "What Kee does", "When you apply it"], [
                ["**Group**", "Sorts the sticky notes into themes and names each group. Type how to group if you want (\"by cause, in at most five groups\"). It needs at least three notes.", "The notes move into a column per group, each under its name, below what is already on the whiteboard. Nothing is deleted or resized, locked notes stay where they are, and one undo puts everything back."],
                ["**Summarise**", "Sums up what the whiteboard says: the themes, what was decided and what is still open.", "**Add as a note** puts the summary on the whiteboard as a sticky note. **Copy** takes it elsewhere."],
                ["**Draw**", "Drafts a flowchart from your words, and from the selected items when there are any.", "The flowchart is added as shapes and lines you can edit, in the middle of your screen or beside what is already on the board, as one undo step."],
                ["**Ask**", "Answers a question from what is written on the whiteboard, and says so when the whiteboard does not answer it.", "**Add as a note**, or **Copy**."],
            ]),
            UL([
                "Kee reads the selected items, or the whole whiteboard when nothing is selected: the text of notes, shapes, text, tables, frame titles and cards, up to 300 items. The line under the box says how many.",
                "Kee is sent only what you are shown. While private mode hides other people's notes from you, they are not sent.",
                "People who can read a whiteboard but not draw on it get **Summarise** and **Ask**, and the answer stays in the panel.",
                "Each request counts toward your daily Kee requests, like the writing help in the page editor.",
            ]),

            H("Importing and copying as a picture"),
            P("**Import** in the whiteboard's ⋯ menu brings a diagram or a list onto the whiteboard as ordinary items: you can move them, restyle them and join them like anything you drew yourself. It needs edit access. Everything is read in your browser, and one undo takes the whole import away."),
            SHOT("whiteboard-import.png", "The Import dialog with Diagram text chosen, a short flowchart pasted in, Choose a file and Add to the whiteboard"),
            TABLE(["What", "How", "What you get"], [
                ["**Diagram text**", "Paste a flowchart written as Mermaid text (it starts with `flowchart` or `graph`), or choose a `.mmd` or text file.", "A shape for each box, in the shape the text asks for (box, rounded box, diamond, circle, cylinder), laid out top to bottom or left to right, and a line for each arrow with its label. Dashed arrows stay dashed. Colours and groups are not kept."],
                ["**draw.io file**", "Choose a `.drawio` or `.xml` file, or paste its contents.", "The first page: every shape in its place, with its size and text, and every line that joins two shapes, with its label. Colours and pictures are not kept."],
                ["**CSV**", "Paste rows or choose a `.csv` file. Commas, semicolons and tabs all work.", "**A table** (up to 30 rows and 30 columns), or **Notes**: one note per row, its cells on lines of their own. Tick **The first row holds the column names** to leave that row out of the notes."],
            ]),
            P("The new items are added in the middle of what you are looking at, or beside everything on the board when something is already there. The view moves to them and they stay selected, so you can drag them to their place at once. A file can be up to 2 MB, an import up to 500 shapes, and a CSV up to 200 notes."),
            P("To take a part of the whiteboard somewhere else, select the items, open **⋯** on the bar above them and choose **Copy as picture**. A PNG of the selection is put on your clipboard, ready to paste into a wiki page, a chat or a slide. Where the browser can't copy pictures, the PNG is downloaded instead. Notes hidden from you in private mode are not in the picture."),
            H("Templates and copies"),
            P("**Save as template** (⋯ menu, space admins) makes a whiteboard template of the space: new whiteboards can start from it under **This space's templates**. **Duplicate** makes a copy beside the board, with its images. Images aren't part of a template."),

            H("The whiteboard block"),
            P("Show a whiteboard inside a page: in the [editor](editor.html), type **/whiteboard**, pick a whiteboard of the space and its height, and optionally a frame. Readers see the board's latest picture and **Open the whiteboard**. A reader who may not see the board, or a board that was deleted, shows nothing."),
            SHOT("whiteboard-block.png", "A page with a whiteboard block: the board's picture and a link to open it"),

            H("Read-only view"),
            P("Viewers and guests see a read-only view: the board as last saved, with pan, zoom, the items list, comments (for those who may comment), history and downloads. It refreshes every 30 seconds while open. Visitors of a public space who aren't signed in see the board, its picture and its comments, but not its history or downloads; signing in shows those."),
            SHOT("whiteboard-read-view.png", "The read-only view of a whiteboard"),

            H("The items list and keyboard"),
            P("The list button in the zoom bar opens **Items on this whiteboard**: everything on the board in reading order, frame by frame and row by row, with what each item is, who made a note and where its arrows go. **Find an item** searches it. Choose an item to go to it. With a keyboard, the arrow keys move from item to item and select it on the board, and **Enter** writes in it."),
            TABLE(["Key", "Does"], [
                ["V H P M S E N R L T F C K", "Pick a tool (see [Tools](#tools))"],
                ["Space (held)", "Hand, while held"],
                ["Arrows (Shift for further)", "Move the selected items"],
                ["Enter or F2", "Write in the selected item"],
                ["Delete", "Delete the selected items"],
                ["Ctrl+Z, Ctrl+Shift+Z", "Undo and redo your own changes"],
                ["Ctrl+A, Ctrl+C, Ctrl+V, Ctrl+D", "Select all, copy, paste, duplicate"],
                ["Ctrl+G (Shift to ungroup), Ctrl+Shift+L", "Group, lock"],
                ["] and [ (Ctrl for front or back)", "Stacking order"],
                ["Enter, Tab on a mind map", "Add a sibling, a child"],
            ]),
            P("Screen readers announce when someone else changes or removes the item you have selected. On a Mac, use Cmd instead of Ctrl."),

            H("On a phone"),
            P("On a phone a whiteboard opens to read too: **Edit** is at the top, and **Close** takes its place while you edit."),
            SHOT("mobile-whiteboard-reading.png", "A whiteboard open to read on a phone, with comments, the menu and Edit at the top"),
            P("While you edit, the toolbar keeps **Select**, **Hand**, **Pen**, **Sticky note**, **Shape**, **Text**, **More tools** and undo at the bottom. **More tools** (⋯ at the end of the row) opens a sheet with the rest: highlighter, smart shape, eraser, line, frame, comment, laser, **Image or file**, **Page link**, **Table** and redo. The header's buttons move into its ⋯ menu: items, frames, find, comments, history, **Planner**, **Present**, facilitation, the template library and import. A selected Planner card shows one button with its key and status; tap it to change the status, assignee and estimate in a sheet from the bottom. Pinch to zoom and drag with two fingers to move around; view, pan, add and edit notes and draw with your finger. The items list opens as a sheet from the bottom, and the item you pick shows above it."),
            SHOT("mobile-whiteboard.png", "A whiteboard being edited on a phone: Close at the top, the tools at the bottom and the zoom bar"),
            SHOT("mobile-whiteboard-items.png", "The items list as a bottom sheet on a phone, with the picked note shown above it"),

            H("Who can do what"),
            TABLE(["You are", "View", "Comment", "Draw and facilitate", "Make, save as template, delete"], [
                ["Viewer (and guests)", "Read-only view, history and downloads", "No", "No", "No"],
                ["Public visitor, not signed in", "Read-only view, without history or downloads", "No", "No", "No"],
                ["Commenter", "Read-only view", "Yes", "No", "No"],
                ["Editor", "Live, to read until they choose Edit", "Yes", "Yes", "Make and delete; templates need a space admin"],
                ["Admin", "Live, to read until they choose Edit", "Yes", "Yes", "Yes"],
            ]),

            H("Limits"),
            TABLE(["What", "Limit"], [
                ["Items on a whiteboard", "20,000"],
                ["Images on a whiteboard", "500"],
                ["Text in one item", "2,000 characters"],
                ["People on a whiteboard at once", "50 on each server, 3 connections each"],
                ["Automatic versions", "Kept 30 days, at most 200 per board; named versions are kept"],
                ["Votes each in a round", "20"],
                ["A timer", "Up to 4 hours"],
            ]),
            P("A whiteboard that reaches its item or image limit, or grows too large to read, stops taking changes and says why. It keeps showing the board as it was last read. An editor can reset it from **History**: to one of its versions, or with **Reset the board to how it was last shown** when there is none to pick. A board that can still be read is kept as a version first. Notes hidden by private mode come back blank after a reset to how the board was last shown."),
            P("A whiteboard too complex to download (thousands of large shapes or long texts) answers **This whiteboard is too complex to export**: download one of its frames instead. Its picture in pages and lists is still drawn, as far as it goes. Drawing pictures on request is limited per person (about 30 a minute) and per server, so a very busy server may ask you to try again in a moment."),
            NOTE("Creating a whiteboard raises `page.create` with `kind` `board`; changes raise `board.update` once people stop for a while, and versions raise `board.version.create`, `board.version.restore` and `board.version.delete` (`board.reset` when a stopped board is reset). The board's watchers are told about changes. Timers, voting and private mode raise no events. See [Events](events.html)."),
        ],
    )),
    ("qna", dict(
        label="Q&amp;A", title="Q&amp;A", icon="help",
        desc="Ask your organization a question, answer, vote, accept the answer that worked, and follow topics",
        keywords=["q&a", "qna", "questions", "answers", "ask", "vote", "upvote", "accept", "accepted answer", "tags", "follow",
                  "reputation", "duplicate", "public question", "stack overflow", "answer my own question", "self-answer", "kee", "ai apps", "mcp", "added with"],
        blocks=[
            H("Overview"),
            P("**Q&A** in the left menu is a place for questions and answers across your organization, separate from spaces. "
              "Everyone in the organization reads, asks, answers and votes; the organization's admins moderate. Answers that help get votes, and the person who asked accepts the one that worked."),
            SHOT("qna-list.png", "The Q&A list: questions with their votes, answers and tags, and the tabs and order"),

            H("Find a question"),
            UL([
                "The tabs show **All**, **Unanswered**, **Mine** and **Following**; **Order** sorts by **Active**, **Newest** or **Most votes**.",
                "Select a tag to see its questions. Questions also come up in the Wiki's [search](search.html).",
                "Search looks at a question's title, its details and its **answers**. A question found by an answer shows the passage that matched, marked **From the accepted answer** or **From an answer**, and opens at that answer.",
            ]),
            SHOT("search-answer-match.png", "Search results for a word that is only in an answer: the question, marked From the accepted answer, with the passage"),

            H("Ask a question"),
            STEPS([
                "Select **Ask a question**|In Q&A, or **+ Create** at the top of the Wiki.",
                "Write a specific title|10 to 200 characters. While you type, **Questions that may already answer yours** lists similar ones.",
                "Add the details|What you expected, what happened, what you tried. The editor has headings, lists, quotes, code blocks, tables, links and images (paste or add them, up to 20 per post), and **@** mentions people in your organization.",
                "Add up to 5 tags|Lower-case words such as `backups`; suggestions show as you type.",
                "Select **Post question**|You follow it from now on.",
            ], howto="ask-a-question-in-qna", task="Ask your organization a question in Q&A"),
            H("Answer your own question"),
            P("When you solved something other people will run into, post the question and its answer together, so nobody has to ask it again."),
            STEPS([
                "Select **Ask a question** in Q&A and write the title and the details, as someone with the problem would ask it.",
                "Tick **Answer my own question** and write in **Your answer**.",
                "Leave **Mark it as the accepted answer** ticked when the answer is known to work. You can accept another one later.",
                "Select **Post question and answer**. Both are posted at the same time.",
            ], howto="answer-your-own-question", task="Post a question in Q&A together with its answer"),
            SHOT("qna-answer-own-question.png", "The ask form with Answer my own question ticked: the details, your answer and Mark it as the accepted answer"),
            P("Others can still answer, vote and comment. Accepting your own answer gives no reputation points; votes on it do."),

            H("Questions about a page"),
            P("Under a published page, **Questions about this page** lists questions that link to it, and **Ask about this page** starts a question with a link to it. "
              "A question lists the **Wiki pages** it links to that you can read."),

            H("Suggestions from Kee"),
            P("When an administrator turned on [scheduled help](kee-scheduled-help.html), a few minutes after you ask a question you may see **Kee suggests** under it: **Pages that may answer this**, questions **Asked before**, people who **Could answer** and **Tags that fit**."),
            SHOT("qna-kee-suggests.png", "Kee suggests under a new question: a page that may answer it and a person who could answer, seen only by the asker"),
            UL([
                "Only you, the asker, see them, and only pages and questions you can read.",
                "Pages come only from spaces whose admins allowed it, never from pages under a page lock.",
                "Kee matches words in titles, so the suggestions are a hint, not an answer. Kee can be wrong.",
                "**Hide these suggestions** (the cross) removes them for good.",
            ]),

            H("Kee and AI apps in Q&A"),
            P("[Ask Kee](ask-kee.html) reads the questions and answers you can read. When an answer comes from Q&A, the question is listed under **Sources**, marked **Accepted answer** when the fact came from the accepted one, and opens at that answer."),
            SHOT("ask-kee-qna-answer.png", "Ask Kee answering from Q&A, with the question under Sources marked Accepted answer"),
            P("Ask Kee can also write for you: ask a question (with its answer too), answer one, comment, edit your own posts, or accept an answer to your own question. It shows a card with the full text first. **Apply** posts it as you; until then nothing is posted."),
            SHOT("ask-kee-qna-proposal.png", "A proposed question with its answer in the Ask Kee panel, with Apply, Ask for changes and Discard"),
            P("An AI app you [connected](connect-ai-apps.html), such as Claude, Cursor or VS Code, does the same through these tools. Reading works in every connection; posting needs a connection that may change things and an administrator who set **Questions and answers** to **Read and change**."),
            TABLE(["Tool", "What it does"], [
                ["`search_questions`", "Finds questions by words (in answers too), tag or the page they link to, or lists the unanswered ones"],
                ["`get_question`", "Reads one question with its answers, the accepted one first, and their comments"],
                ["`list_question_tags`", "Lists the tags in use, or the ones you follow"],
                ["`ask_question`", "Asks a question, with its answer in the same step when there is one"],
                ["`answer_question`", "Answers a question"],
                ["`comment_on_question`", "Comments on a question or an answer"],
                ["`update_question`", "Edits your own question: title, details or tags"],
                ["`update_answer`", "Edits your own answer, or accepts an answer to your own question"],
            ]),
            P("What an AI app posts is posted as you and shows **Added with** and the app's name (**Added with an AI app** when it connects with a key), to everyone signed in. What you applied in Ask Kee has no label: you read it first."),
            SHOT("qna-added-with-app.png", "A question and its accepted answer, each with the label Added with Claude Desktop"),
            UL([
                "Kee and AI apps never vote, delete, close a question, mark duplicates or make a question public.",
                "AI apps can't post to a public question.",
                "Links to pages you can't read are left out of what they are given.",
                "Your moderators can keep Kee and AI apps out of Q&A altogether. See [Q&A settings](qna-moderation.html#q-a-settings).",
            ]),

            H("Answer, vote and accept"),
            UL([
                "Write in **Your answer** and select **Post answer**. Your answer is saved as a draft while you type and kept for 30 days; **Discard draft** throws it away. Answering follows the question.",
                "Vote a question or an answer up (**This is useful**) or down (**This isn't useful**). You can't vote on your own posts.",
                "The person who asked (or a moderator) selects **Accept this answer** on the one that worked; **Take back the accept** undoes it. One answer is accepted at a time.",
                "Comments under a question or an answer are short notes on one line, up to 600 characters and 30 per post.",
            ]),
            STEPS([
                "Open the question from **Q&A** in the left menu.",
                "Write in **Your answer** and select **Post answer**.",
                "Vote on answers with **This is useful** or **This isn't useful**.",
                "If you asked the question, select **Accept this answer** on the one that worked.",
            ], howto="answer-a-question", task="Answer, vote on and accept answers to a Q&A question"),
            SHOT("qna-question.png", "A question with its votes, an accepted answer and comments"),

            H("Edit, history and delete"),
            P("You edit your own questions, answers and comments. **History** shows what a post said before each edit, to its author and moderators. "
              "You can delete your own question while it has no answers, and your own answers and comments."),

            H("Follow"),
            P("**Follow** on a question tells you about new answers; **Follow tag** on a tag tells you about new questions with it. The **Following** tab lists both. You also get an alert when someone comments on your post, accepts your answer or mentions you."),

            H("Reputation"),
            P("People earn points for posts others find useful: 10 for each vote up and 2 off for each vote down on their questions and answers, and 15 for each accepted answer (not on their own question). "
              "Points show next to names and are counted again every 15 minutes."),

            H("Moderation"),
            P("Moderators (the organization's admins) edit, **Close** and **Reopen**, and delete any post; **Mark as duplicate** points a question to an earlier one (it then takes no answers); **Lock comments**; and merge one tag into another. "
              "See [Q&A moderation](qna-moderation.html)."),

            H("Public questions"),
            P("When your administrators allow anonymous access and the moderators turn on **Allow public questions** in Q&A **Settings**, a question can be a **Public question**: anyone can read it and its answers, even without signing in, at the Wiki's **Public questions** list. People are shown there by name only."),
            UL([
                "The person who asked can make a question public before anyone answers or comments; moderators can at any time.",
                "Signed-out readers can't answer or vote: **Answer or vote in Q&A** sends them to sign in.",
                "Turning the setting off hides every public question again.",
            ]),
        ])),

    ("calendar", dict(
        label="Calendars", title="Calendars", icon="calendar",
        desc="Named calendars in every space, your own calendar of the ones you choose, page dates, and who can do what",
        keywords=["calendar", "calendars", "my calendar", "space calendar", "event", "events", "leave", "time off", "holiday", "vacation",
                  "out of office", "page dates", "week view", "month view", "list view", "permissions", "limits", "api"],
        blocks=[
            H("Overview"),
            P("Each space has its own calendars: as many as it needs, up to 20, each with a name, a colour and an icon, such as Releases, On-call rota or Time off. "
              "**Calendar** in the left menu is **My calendar**: the calendars you chose from every space, side by side."),
            SHOT("calendar-month.png", "My calendar, month view: the calendar list on the left with Find a calendar, Favourites, a group per space and Page dates in my spaces; multi-day events as bars across the days"),
            TABLE(["Where", "What it shows", "More"], [
                ["**Calendars** in a space's sidebar", "The calendars of that space, its page dates, and if you like the rest of your own calendar on top", "[Calendars of a space](space-calendars.html)"],
                ["**Calendar** in the left menu", "My calendar: the calendars you put in it, from every space", "[My calendar](my-calendar.html)"],
                ["A calendar app (Outlook, Google Calendar, Apple Calendar)", "One calendar, or your whole calendar, through a secret address", "[Use a calendar in another calendar app](my-calendar.html#use-a-calendar-in-another-calendar-app)"],
                ["A **Calendar** block on a page", "Chosen calendars as a month, a week or an upcoming list, for everyone who reads the page", "[Calendars on a page](calendar-blocks.html)"],
                ["A space's overview", "**Coming up this week** in the weekly digest", "[The weekly space digest](kee-space-digest.html#coming-up-this-week)"],
            ]),
            P("Adding, changing and repeating events works the same on both screens: see [Events](calendar-events.html)."),

            H("Views"),
            UL([
                "**Month**, **Week** and **List** change the view; the arrows and **Today** move through time.",
                "**Month** shows multi-day events as one bar across the days, and timed events with their time.",
                "**Week** has an hour for each row, an **All day** row on top and a line at the current time. Timed events sit at their hours, side by side when they overlap.",
                "**List** shows the next 30 days, day by day.",
                "On a phone the calendars become chips above the calendar, each day of the month shows dots, and tapping a day lists its events under the calendar. See [On a phone](mobile.html#calendar-and-q-a).",
            ]),
            SHOT("calendar-week.png", "My calendar, week view: hours down the side, the All day row with a two-day bar, timed events side by side and the line at the current time"),

            H("What shows"),
            P("Each event carries its calendar's colour and icon. Leave keeps its plane icon so it is recognisable in any calendar."),
            TABLE(["Kind", "Comes from", "Who sees it"], [
                ["**Event**", "People the calendar lets add events", "Everyone who reads the space"],
                ["**Leave**", "People who add their own leave (**My leave**, or **Add time off**)", "Everyone who reads the space; whose leave it is only to people who may see people's profiles in the space, others see the title alone"],
                ["**Scheduled publish**", "A [publish someone scheduled](drafts-and-publishing.html#publish-later), in the space's page dates", "People who edit pages in the space"],
                ["**Review due**", "An open [review request](reviews.html), on the day it is due, in the page dates", "People who edit pages in the space"],
                ["**Review-by date**", "A page's [review-by date](reviews.html#review-by-dates), in the page dates", "Editors for every page; readers for published pages"],
            ]),
            P("**Page dates** are worked out from the space's pages. Each space has them as one automatic calendar, listed under **Automatic**: it can be shown, hidden, starred or put in your calendar, but not edited. Selecting a page date opens its page."),

            H("Who can do what"),
            P("Calendars use the permissions spaces already have; there is no separate calendar permission."),
            TABLE(["What", "Who"], [
                ["See a space's calendars and their events", "Anyone signed in who can read the space"],
                ["Create a calendar, change its settings, archive or delete it", "People who can change the space's settings (space admins)"],
                ["Add events", "Set per calendar under **Who can add events**: **People who can edit this space** (the default), **Everyone who can see this space**, or **Only the people who look after this space** (space admins)"],
                ["Change, move or delete an event", "People who can edit pages in the space. On a calendar where everyone who reads the space may add events, someone who only reads it changes and deletes the events they added themselves"],
                ["Add leave for someone else", "Nobody in the calendar screens: **My leave** is always your own"],
                ["Put a calendar in your calendar, star it, show or hide it", "Anyone who can read its space. These are your own choices and nobody else sees them"],
                ["Make an address for another calendar app", "You, signed in in the browser. An API token can't make one"],
            ]),
            P("What you see follows what you may do: someone who only reads a calendar gets an event's details without **Edit**, **Move to** or **Delete**, and no quick add. An archived space's calendars, and an archived calendar, are read-only. A [page lock](page-locks.html) doesn't affect calendars."),

            H("Limits"),
            TABLE(["What", "Limit"], [
                ["Calendars in a space", "20, archived ones included"],
                ["Events in a space", "5,000, across all its calendars"],
                ["Addresses for other calendar apps", "20 per person"],
                ["People invited to an event", "200. See [Invitations and reminders](calendar-invitations.html#limits)"],
                ["Title and description of an event", "200 and 2,000 characters"],
                ["Name and description of a calendar", "100 and 500 characters"],
                ["One event", "Up to a year when all day, up to 31 days with times"],
                ["Changed or cancelled days of one repeating event", "500"],
                ["What one view shows", "2,000 entries. When there are more, the calendar says so: hide some calendars or pick a shorter range"],
                ["Calendar blocks", "10 calendars per block, 20 blocks per page. See [Calendars on a page](calendar-blocks.html#limits)"],
            ]),

            H("Licence"),
            P("Calendars are part of the **Standard** licence: several calendars per space, My calendar, the calendar finder, invitations and reminders, and the addresses for other calendar apps. Kee and outside AI apps need the licence those features need (see [Licensing](licensing.html))."),

            H("Kee and outside AI apps"),
            P("[Ask Kee](ask-kee.html) and [outside AI apps](connect-ai-apps.html) can read and change calendars for you, with your access, through seven tools in the **Calendar** group:"),
            TABLE(["Tool", "What it does"], [
                ["`list_calendars`", "Lists the calendars you can see, with their space, colour, who may add events and whether they are in your calendar"],
                ["`list_events`", "Lists events, leave and page dates between two days (up to 100 days), by space, by calendar or from your own calendar, or as a short summary by day; or the invitations you haven't answered; or reads one event"],
                ["`save_event`", "Adds an event, or changes one: the whole series, one day of a repeating event, or that day and the later ones; sets its type and place, invites people and sets their reminders"],
                ["`delete_event`", "Deletes an event, one day of a repeating event, or that day and the later ones"],
                ["`answer_invitation`", "Answers an invitation of yours with yes, maybe or no, for every time or one day"],
                ["`save_calendar`", "Creates a calendar or changes its settings, including archiving it, for people who can change the space's settings"],
                ["`delete_calendar`", "Deletes a calendar with all its events; never a space's first calendar"],
            ]),
            UL([
                "In Ask Kee, the five tools that change something only propose: nothing is added, changed or deleted until you select **Apply**. Kee knows when you ask from a calendar screen.",
                "A proposed event is a card under Kee's answer, **Proposed event**, with the title, when it is, the calendar and the space. **Apply** adds it as you, **Ask for changes** lets you tell Kee what to change, and **Discard** drops it. Kee reads the calendars first, so it can also answer questions such as what is planned before a freeze.",
                "An outside AI app changes calendars at once, as you, only when it may change the Wiki (registered for it, and you agreed when signing in) and an administrator set the **Calendar** group to **Read and change**. Its sign-in screen says it may \"create and change pages, comments, labels and calendar events where you can, as you\".",
                "Every change goes through the same checks as in the calendar screens: the space, the calendar's **Who can add events**, the limits, the audit log and the events. Nothing of a space whose admins turned Kee off is ever read or changed.",
                "Deleting tools are marked destructive, so apps ask before they run them. An app that retries `save_event` with the same retry key adds the event once.",
                "Not reachable through any tool: addresses for other calendar apps, your choices (in my calendar, favourite, show or hide), the order of a space's calendars, changing several events at once, and **Download .ics**. Leave added through a tool is always your own.",
            ]),
            SHOT("kee-calendar-proposal.png", "Ask Kee beside a space's calendars: the events before the change freeze, and a Proposed event card for the Gateway 2.0 release with Apply, Ask for changes and Discard"),
            P("Kee isn't told your browser's time zone, so a time you give it may be read in another zone: check the time on the card before you apply it. See [What Kee can do](kee-tools.html#the-tools)."),

            H("Events, audit and API"),
            P("Creating, changing and deleting a calendar raises `calendar.create`, `calendar.update` and `calendar.delete`; events raise `calendar.event.create`, `calendar.event.update` and `calendar.event.delete`, which name the calendar and the event's type, and for one day of a repeating event the scope and the day. Inviting people raises `calendar.event.invite`. All of these are blocking, so [policies](policies.html) can refuse them. Answers raise `calendar.event.answer` and reminders `calendar.event.remind`. Each change is in the [audit log](logging-and-audit.html). Your own choices (in my calendar, favourite, show or hide) and the order of calendars raise no event. See [Events](events.html#calendar)."),
            TABLE(["Method", "Path", "Permission", "What it does"], [
                ["GET", "`/api/calendar`", "Signed in; read each space", "Entries between `from` and `to` (at most 100 days), for `space=`, `calendar=` (an id, or `pagedates:<space key>`) or `mine=1`; `tz` for the time zone; `type=` (repeatable, or `none`) for events of those types. Each entry has its `type`"],
                ["GET", "`/api/calendars`", "Signed in", "The calendar finder: calendars and page dates of the spaces you can read, `q` to search, `filter=starred` or `mine`, paged"],
                ["PUT", "`/api/calendars/{id}/prefs`", "Read the space", "Your choices for a calendar: `inMyCalendar`, `starred`, `hidden`"],
                ["GET", "`/api/spaces/{key}/calendars`", "Read the space", "The space's calendars and its page dates"],
                ["POST", "`/api/spaces/{key}/calendars`", "Change the space's settings", "Create a calendar (`name`, `color`, `icon`, `description`, `addPolicy`, `autoAdd`)"],
                ["PUT", "`/api/spaces/{key}/calendars/order`", "Change the space's settings", "Put the space's calendars in an order"],
                ["GET, PATCH", "`/api/spaces/{key}/calendars/{id}`", "Read the space; to change, change its settings", "One calendar; change it, or archive it (`archived`)"],
                ["DELETE", "`/api/spaces/{key}/calendars/{id}?events=n`", "Change the space's settings", "Delete the calendar and its events; `events` must be the number it holds now"],
                ["GET", "`/api/spaces/{key}/calendar/events/{id}`", "Read the space", "One event, with its repeat and its changed days"],
                ["POST", "`/api/spaces/{key}/calendar/events`", "The calendar's **Who can add events**", "Add an event or leave (`place`, `invitees` with `people`, `groups` and `emails`, `reminders`; `calendar` picks the calendar, `type` what it is: `meeting`, `release`, `deadline`, `milestone`, `holiday`, `training`, `maintenance`, `on_call`, `travel`, `birthday`, or none; `kind: leave` for leave, which takes no type)"],
                ["PUT, DELETE", "`/api/spaces/{key}/calendar/events/{id}`", "Edit pages, or the reader who added it", "Change or delete; for a repeating event `scope=this`, `following` or `all` with `occurrence=YYYY-MM-DD`. Leaving `type` out keeps it, `\"\"` clears it; an unknown type is refused (`invalid_type`). `invitees` replaces the list; `tell` holds the `message` for people invited, and `quiet` to not tell them of a new title or description. DELETE takes `message` in its body"],
                ["GET", "`/api/calendar/events/{id}`", "Read the space, or be invited", "One event with its place, the answers, who is invited (for those who may see people), your own answer and your reminders; `occurrence=` for one day"],
                ["PUT", "`/api/calendar/events/{id}/answer`", "Be invited", "Your answer: `answer` (`yes`, `maybe`, `no`), a `note`, and `occurrence` for one day only"],
                ["PUT", "`/api/calendar/events/{id}/reminders`", "See the event", "Your own reminders: up to 3, each `by` (`email`, `wiki`) and `minutes` before"],
                ["GET", "`/api/calendar/invitations`", "Signed in", "The invitations you haven't answered"],
                ["POST", "`/api/calendar/events/bulk`", "Signed in; each event as its own route", "Move up to 200 events by a number of days, to another calendar, or delete them"],
                ["GET", "`/api/calendar/events/{id}/ics`", "Read the space", "One event as an `.ics` file"],
                ["GET, POST", "`/api/calendar/feeds`", "A browser session", "Your addresses for other calendar apps; make one (the address is in the answer once)"],
                ["DELETE", "`/api/calendar/feeds/{id}`", "A browser session", "Stop one address"],
                ["GET", "`/api/calendar/ical?token=`", "The address's secret", "What a calendar app reads"],
            ]),
            P("Per person, the calendar allows 1,200 reads an hour, 240 changes, 60 changes of several events at once, and 20 addresses made or stopped; each address can be read 600 times an hour. The routes `/api/calendar/feed` (one address for everything) still answer for one release, and are deprecated."),
        ])),

    ("space-calendars", dict(
        label="Calendars of a space", title="Calendars of a space", icon="calendar",
        desc="A space's named calendars: create one with a colour and an icon, choose who adds events, archive or delete it, and the space's page dates",
        keywords=["space calendar", "calendars", "new calendar", "create calendar", "colour", "color", "icon", "who can add events",
                  "add policy", "archive calendar", "delete calendar", "page dates", "rota", "releases", "time off"],
        blocks=[
            H("Overview"),
            P("Open a space and select **Calendars** in its sidebar. The space's calendars are listed in the sidebar under **Calendars in this space**, each with a box to show or hide it, a star and its menu (**⋯**). The space's page dates are listed apart under **Automatic**, and archived calendars under **Archived**."),
            SHOT("space-calendars-month.png", "A space's Calendars: the calendar list in the space's sidebar with three calendars, Page dates under Automatic and New calendar, and the month view with each calendar's colour"),
            UL([
                "Every space has a first calendar, named after the space. It holds the events the space had before it had several calendars. It can be renamed and recoloured, but not archived or deleted.",
                "The **My other calendars** switch at the bottom of the list lays the rest of [your own calendar](my-calendar.html) over the space's.",
                "Unticking a calendar's box hides it on your screen only. See [Show and hide](my-calendar.html#show-hide-and-favourites).",
                "When the space's sidebar is folded, the list is beside the calendar; on a phone the calendars are chips above it.",
            ]),

            H("Create a calendar"),
            P("Space admins (people who can change the space's settings) see **New calendar** under the list."),
            STEPS([
                ("Open the space and select **Calendars** in its sidebar.", "space-rail.calendars"),
                ("Select **New calendar** under the space's calendars.", "space-calendars.new-calendar"),
                "Give it a **Name**, pick a **Colour** and an **Icon** (its events carry both), and say **What it is for** if you like.",
                "Choose **Who can add events**.",
                "Turn on **Add it to members' calendars** if every member of the space should see it in their own calendar.",
                "Select **Create calendar**.",
            ], howto="create-a-space-calendar", task="Create a new calendar in a space"),
            SHOT("space-calendars-new-calendar.png", "New calendar: name, the eight colours, the icons, what it is for, who can add events, Add it to members' calendars, and 3 of 20 calendars in this space"),
            TABLE(["Setting", "Choices"], [
                ["**Name**", "1 to 100 characters, not used by another calendar of the space (whatever the case)"],
                ["**Colour**", "Blue, Teal, Amber, Violet, Coral, Green, Slate or Pink"],
                ["**Icon**", "Calendar, Rocket, Siren, People, Plane, Palette, Party, Flag, Briefcase, Graduation cap, Wrench, Megaphone, Code, Heart, Star or Book"],
                ["**What it is for**", "Optional, up to 500 characters. Shown under the calendar's name and searched by the calendar finder"],
                ["**Who can add events**", "**People who can edit this space** (members with an editor role or higher; the default), **Everyone who can see this space** (good for time off and socials; people change only the events they added) or **Only the people who look after this space** (space admins; for release dates and holidays that must not change by accident)"],
                ["**Add it to members' calendars**", "Off by default. On: it shows in every member's own calendar until they take it out. Calendars made without it are in nobody's calendar until people add them"],
            ]),
            P("The dialog shows how many of the 20 calendars the space has. Archived calendars count too: delete one you no longer need to make room."),

            H("A calendar's menu"),
            P("**⋯** beside a calendar, or right-clicking it, opens its menu. Everyone sees three separate choices; space admins also see the calendar's settings, its place in the list, **Archive** and **Delete**. **Done** closes it."),
            SHOT("space-calendars-menu.png", "A calendar's menu as a space admin sees it: Show in my calendar, Favourite, Use in another calendar app with Make an address, and Calendar settings, Move up, Move down, Archive and Delete"),
            TABLE(["Choice", "What it does"], [
                ["**Show in my calendar**", "Puts the calendar in [My calendar](my-calendar.html), or takes it out"],
                ["**Favourite**", "Keeps it at the top of your lists and of the calendar finder"],
                ["**Use in another calendar app**", "**Make an address** gives an address that shows only this calendar. See [Use a calendar in another calendar app](my-calendar.html#use-a-calendar-in-another-calendar-app)"],
                ["**Calendar settings**", "Space admins: change the name, colour, icon, description, who can add events and **Add it to members' calendars**"],
                ["**Move up** / **Move down**", "Space admins: see [Put the calendars in order](#put-the-calendars-in-order)"],
                ["**Archive** / **Bring back**", "Space admins: see below. Not for the space's first calendar"],
                ["**Delete**", "Space admins: see below. Not for the space's first calendar"],
            ]),

            H("Put the calendars in order"),
            P("The space's calendars are listed in the same order for everyone. Space admins change it with **Move up** and **Move down** in a calendar's menu (the top one has no **Move up**, the bottom one no **Move down**), or by dragging a calendar up or down the list. The new order is saved at once. The first calendar can be moved like the others; page dates always stay under **Automatic**, and archived calendars under **Archived**. Changing the order raises no event."),

            H("Archive a calendar"),
            P("**Archive** hides a calendar and keeps its events: they no longer show in the space's calendar or in anyone's calendar, and nobody can add or change them. The calendar is listed under **Archived**; **Bring back** in its menu restores it. An archived calendar still counts toward the space's 20."),

            H("Delete a calendar"),
            P("**Delete** asks first and names how many events go with it (**Delete it and 12 events**). The events go for everyone in the space, and addresses other calendar apps use for this calendar stop. It can't be undone. If someone adds an event in the meantime, the Wiki asks again with the new count."),
            SHOT("space-calendars-delete.png", "Delete Team events?: its 4 events go with it, for everyone in the space, and Delete it and 4 events"),

            H("Page dates"),
            P("Each space's scheduled publishes, reviews due and review-by dates are its **Page dates**, under **Automatic**. They have no settings and can't be edited; their menu has **Show in my calendar** and **Favourite** only. See [What shows](calendar.html#what-shows)."),
        ])),

    ("calendar-events", dict(
        label="Events", title="Calendar events", icon="calendar",
        desc="Add events with a click, pick what an event is (meeting, release, leave…), select several days and right-click, open an event to edit, duplicate, move or delete it, and repeat events",
        keywords=["event", "add event", "new event", "quick add", "time off", "leave", "right-click", "context menu", "select days",
                  "keyboard", "shortcuts", "long press", "edit event", "duplicate", "move event", "delete event", "download ics",
                  "repeat", "recurring", "weekdays", "second wednesday", "last friday", "only this one", "this and later", "series",
                  "event type", "type", "icon", "meeting", "release", "deadline", "milestone", "holiday", "training", "maintenance", "on call", "travel", "birthday"],
        blocks=[
            H("Add an event"),
            P("Everything starts from the calendar itself, in a space's calendars and in My calendar alike. You see quick add only on calendars you may add events to."),
            STEPS([
                ("Open the space and select **Calendars** in its sidebar.", "space-rail.calendars"),
                ("Click the day the event is on, or select **New event**. In the **Week** view, click the hour it starts.", "space-calendars.new-event"),
                "Type a title. The calendar you used last is picked; pick another one if you need to.",
                "Pick what it is under **Type** (a meeting, a release, leave…), or leave it **Other**.",
                "Leave it **All day**, or choose **At a time** and set when it starts and ends. Pick a repeat if it repeats.",
                "Press Enter or select **Save**.",
            ], howto="add-an-event-to-the-calendar", task="Add an event to a space's calendar"),
            SHOT("calendar-events-quick-add.png", "Quick add on a day: the title, the type, the calendar, All day or At a time, the repeat, More options and Save"),
            P("**More options** opens the full form with what you typed: a description, the last day of a multi-day event and every repeat choice. **Add to the calendar** saves it there."),

            H("Event types"),
            P("An event's type says what it is at a glance: its icon shows on the event everywhere it appears, in every view, on pages and in Kee's proposals. The colour stays the calendar's, so you still see which calendar an event is in."),
            TABLE(["Type", "Icon", "Use it for"], [
                ["**Meeting**", "People", "Meetings, calls, workshops"],
                ["**Release**", "Rocket", "A release going out"],
                ["**Deadline**", "Alarm clock", "Something due on that day"],
                ["**Milestone**", "Signpost", "A point a project reaches"],
                ["**Holiday**", "Palm tree", "Public and company holidays"],
                ["**Leave**", "Plane", "Your own time off, always whole days (see below)"],
                ["**Training**", "Graduation cap", "Courses and training days"],
                ["**Maintenance**", "Wrench", "Maintenance windows"],
                ["**On call**", "Siren", "Who is on call"],
                ["**Travel**", "Suitcase", "Trips and travel days"],
                ["**Birthday**", "Cake", "Birthdays and anniversaries"],
                ["**Other**", "The calendar's own icon", "Anything else; events added before types existed are **Other**"],
            ]),
            SHOT("calendar-events-type-picker.png", "Quick add with the Type picker open: Meeting, Release, Deadline, Milestone, Holiday, Leave, Training, Maintenance, On call, Travel, Birthday and Other, each with its icon"),
            UL([
                "Select **Type** and pick one with a click, or with the arrow keys and Enter. Escape closes the list and keeps what was picked.",
                "**Leave** makes the event your own time off, in whole days, with your name on it. An event can't become leave later, or leave an event: add a new one instead.",
                "To change an event's type, open it and select its **Type**. A repeating event changes every time it repeats.",
                "Other calendar apps get the type as the event's category, and a downloaded page lists it before the time.",
            ]),

            STEPS([
                "Select **Calendar** in the left menu.",
                ("Click the day the event is on, or select **New event**.", "calendar.new-event"),
                "Type a title and pick the calendar it goes in. The list holds the calendars in your calendar that you may add events to.",
                "Press Enter or select **Save**.",
            ], howto="add-an-event-in-my-calendar", task="Add an event from My calendar to one of your calendars"),

            H("The full form"),
            SHOT("calendar-new-event.png", "New event: the title, What it is and the calendar, the days with All day and the repeat, Where, Invite people and the description"),
            TABLE(["Field", "What it does"], [
                ["**Title**", "What the calendar shows for the event (for leave, what to show, such as Holiday)"],
                ["**What it is**", "The event's type (see [Event types](#event-types)); **Leave** is your own time off, always whole days. The types open in a grid over the form"],
                ["**Calendar**", "Which calendar of the space it goes in, shown with its icon and colour"],
                ["**Starts**, **Ends** / **Last day**", "When it begins and ends. Times are in your browser's time zone, and the event repeats on that clock"],
                ["**All day**", "A switch beside the dates: whole days, up to a year; off, a start and an end time, up to 31 days"],
                ["**Repeat**", "See [Repeating events](#repeating-events)"],
                ["**Where**", "A room, a meeting link or both; a link shows as **Join**. Up to 500 characters"],
                ["**Invite people**", "People and groups who get an invitation. See [Invitations and reminders](calendar-invitations.html)"],
                ["**Remind invited people**", "Up to three reminders, by email or in the Wiki"],
                ["**Description**", "Up to 2,000 characters"],
            ]),

            H("Select several days"),
            P("Drag across days, or click the first day and Shift+click the last. The days stay selected:"),
            UL([
                "Start typing, or press N, and quick add opens for the whole range, so a three-day event is one drag and a title.",
                "Right-click the selection for its menu.",
                "Escape clears the selection.",
            ]),
            SHOT("calendar-events-range-menu.png", "Three days selected in the month view with the right-click menu: New event on these days, New event in, Add time off, the events on these days, and Move these events to other days…, Move to another calendar and Delete these events…"),
            TABLE(["Menu choice", "What it does"], [
                ["**New event on these days** (or **this day**)", "Quick add for the selected days"],
                ["**New event in…**", "The same, in a calendar you pick from the list"],
                ["**Add time off**", "The full form as **Leave** for those days"],
                ["The events on these days", "Each one opens from here; page dates open their page"],
                ["**Move these events to other days…**", "Moves them all by the same number of days: pick the day the first selected day moves to"],
                ["**Move to another calendar**", "Moves them to another calendar of their space. Events from more than one space are moved one space at a time"],
                ["**Delete these events…**", "Asks once, naming how many. Repeating events go with every time they repeat. This can't be undone"],
            ]),
            P("The number beside the last three choices is how many of the events you may change; page dates are never among them. The changes act on whole events, and the message after says how many were left alone because you can't change them. Right-clicking one empty day gives the same menu for that day."),
            SHOT("calendar-events-shift.png", "Move 2 events: Move December 8 to, with a date picked, 7 days later, and Move"),

            H("Open an event"),
            P("Click an event and its details open beside it: its type, the calendar and space, when it is, the repeat, the description, the person on leave and the page of a page date. **Added by** says who added the event and when, and who changed it last (**Added by Priya Nair · changed 3 days ago by Marco**)."),
            SHOT("calendar-events-details.png", "An event's details beside it: the title and time, its type (Release), the repeat, the description, the calendar and space, Added by and when, Download .ics, and Edit, Duplicate, Move to and Delete"),
            TABLE(["Action", "What it does"], [
                ["Click the title or the time", "Rename it, or change when it is, right there"],
                ["Select the **Type**", "Pick another type, right there"],
                ["**Edit**", "Opens the full form"],
                ["**Duplicate**", "Opens the full form with a copy of the event, to save as a new one"],
                ["**Move to**", "Moves it to another calendar of the same space you may add events to"],
                ["**Delete**", "Asks first, then deletes it for everyone who sees the calendar. There is no undo"],
                ["**Download .ics**", "Saves the event as a file to open in another calendar app, with every time it repeats"],
            ]),
            P("Right-clicking an event gives the same actions as a menu, with **Open details** first. Without permission to change the event you see the details and **Download .ics** only. A page date opens its page instead."),

            H("Keyboard and touch"),
            TABLE(["Key", "What it does"], [
                ["Arrow keys", "Move between days; Home and End to the start and end of the week"],
                ["Shift+arrow", "Select days"],
                ["N or Enter", "Quick add on the day, or the selected days"],
                ["Delete", "Deletes the event you are on, or the events on the selected days (after asking)"],
                ["Menu key or Shift+F10", "Opens the menu of the day, the selection or the event"],
                ["Escape", "Clears the selection"],
                ["C", "Opens the calendar finder. See [Find and switch calendars](my-calendar.html#find-and-switch-calendars)"],
            ]),
            P("On a phone or tablet a long press does what a right-click does, and every action is also in the event's details, so nothing needs a mouse."),

            H("Repeating events"),
            P("Under **Repeat** in the full form an event repeats daily, weekly, monthly or yearly, **Every** 1 to 99 days, weeks, months or years. Quick add offers the simple repeats (every day, every week on that weekday, every month, every year)."),
            UL([
                "**Weekly**: under **On these days**, tick the weekdays (Monday, Wednesday and Friday). The event's own day is always included.",
                "**Monthly**: **On** the date (**On day 14**), or on its position in the month (**On the 2nd Wednesday**, **On the last Friday**). The last-weekday choice is offered when the first day is the last such weekday of its month. A monthly event on the 31st skips months without one.",
                "**Ends**: **Never ends**, **Until a date** (at most 20 years on) or **After a number of times** (1 to 500).",
            ]),
            SHOT("calendar-events-repeat.png", "The full form with a monthly repeat: Monthly, every 1 month, On the 2nd Wednesday, and After a number of times, 10"),
            H("Change or delete one day of a repeating event"),
            P("**Edit**, **Delete** and changing the title or time in the details ask which ones you mean:"),
            TABLE(["Choice", "Changing", "Deleting"], [
                ["**Only** and its day (**Only Wed, Dec 9**)", "Only that day gets the new title, description or time; it shows **(changed for this day)**. The others stay as they are", "Only that day is cancelled"],
                ["**This one and all later ones**", "The series ends the day before, and a new one starts on that day with the change. Earlier ones keep what they were", "The series ends the day before. Earlier ones stay in the calendar"],
                ["**Every one**", "Every time it repeats changes, past ones too. A new time or repeat drops the changes made to single days", "Every time it repeats goes from the calendar"],
            ]),
            SHOT("calendar-events-scope.png", "Delete this repeating event?: Only Wed, Dec 9, This one and all later ones, Every one, and Delete"),
            P("A cancelled day disappears from the calendar and from other calendar apps; a changed day shows its own title and time there too. One repeating event can have up to 500 changed or cancelled days."),
        ])),

    ("calendar-invitations", dict(
        label="Invitations and reminders", title="Invitations and reminders", icon="send",
        desc="Invite people to an event, see who is coming, answer from the wiki, an email or your own calendar app, and get reminded",
        keywords=["invite", "invitation", "attendees", "guests", "answer", "accept", "decline", "maybe", "rsvp", "remind", "reminder", "email",
                  "outlook", "google calendar", "apple calendar", "meeting link", "join", "room", "place", "waiting for your answer", "cancel", "without an account"],
        blocks=[
            H("Overview"),
            P("Invite people to an event of a [space calendar](space-calendars.html) and each of them gets an email they can add to Outlook, Google Calendar or Apple Calendar. They answer yes, maybe or no; everyone invited sees who is coming, and everyone is reminded before it starts. When the event moves or is cancelled, their own calendar follows."),
            P("The emails need [email](email.html) set up on the server. Without it, invitations and reminders still show in the Wiki."),

            H("Invite people"),
            STEPS([
                "Select **Calendar** in the left menu, or **Calendars** in a space's sidebar.",
                ("Select **New event** and then **More options**, or open an event and select **Edit**.", "calendar.new-event"),
                ("Under **Where**, type a room, a meeting link, or both.", "event-form.place"),
                ("Under **Invite people**, type a name and pick the person or the group.", "event-form.invite"),
                ("Check **Remind invited people**: a day before by email and 15 minutes before in the Wiki, unless you change it.", "event-form.reminders"),
                ("Select **Save and invite**.", "event-form.save"),
            ], howto="invite-people-to-an-event", task="Invite people to a calendar event"),
            SHOT("calendar-invitations-form.png", "The event form: where it is, the people invited, the search offering someone who can't open the space, the reminders and Save"),
            UL([
                "You can invite up to 200 people. A group is invited as the people in it now: someone who joins the group later isn't invited.",
                "Whoever may change the event may invite people. You also need to be allowed to see people's profiles.",
                "Someone marked **Can't open this space** can still be invited. They see that event and nothing else of the space, not even who else is invited.",
                "Time off can't have invited people.",
                "**Duplicate** copies the event without the people invited.",
                "The emails go out about a minute after you save, so a quick correction is part of the same email.",
            ]),

            H("People without an account"),
            P("When your administrators allow it, type an email address under **Invite people** to invite someone who has no account in the Wiki. They get the same email and answer from it. Only addresses at the domains your administrators listed can be invited. See [Calendar emails](calendar-emails.html#invite-people-without-an-account)."),

            H("Answer an invitation"),
            P("Invitations you haven't answered are listed under **Waiting for your answer** beside [My calendar](my-calendar.html), and the event is drawn with a dashed outline until you do. Your invitations are in your calendar even when you don't follow the calendar they are in; untick **Invitations** to hide them."),
            STEPS([
                "Select **Calendar** in the left menu.",
                ("Under **Waiting for your answer**, select **Yes**, **Maybe** or **No**. Select the event's title to read it first.", "calendar.waiting"),
                "For an event that repeats, open it and choose **Every time** or only that day. **Add a note** sends a few words with your answer.",
            ], howto="answer-an-invitation", task="Answer an invitation to a calendar event"),
            SHOT("calendar-invitations-waiting.png", "My calendar with an invitation under Waiting for your answer, and the event's details with who is coming and Yes, Maybe and No"),
            TABLE(["Where you answer", "How it works"], [
                ["In the Wiki", "Beside My calendar, in the event's details or from the alert. You can change your answer until the event is over"],
                ["In the email", "**Yes**, **Maybe** and **No** open a page with your answer marked. It counts when you select **Send answer**. You don't need to sign in"],
                ["In your calendar app", "Press Accept, Tentative or Decline in Outlook, Google Calendar or Apple Calendar, as for any invitation. The Wiki reads that answer when your administrators [gave it an address for answers](calendar-emails.html#answers-from-calendar-apps); if not, answer from the email"],
            ]),
            SHOT("calendar-invitations-email.png", "An invitation email: when, where, who is invited, the notes, and Yes, Maybe and No"),
            SHOT("calendar-invitations-answer-page.png", "The page an email's button opens: the event, the answer marked, Every time or only one day, a note and Send answer"),

            H("See who is coming"),
            P("Open the event: its details count the answers and list each person with theirs, their note, and whether it was for one day only or came from their calendar app. **Email not delivered** marks someone the email didn't reach. Whoever invited people is alerted of each answer in the Wiki, and can ask for one email a day about them (see [What you are told](#what-you-are-told))."),
            SHOT("calendar-invitations-answers.png", "An event's details: 9 invited, the count of yes, maybe, no and waiting, and each person's answer"),

            H("Change or cancel an event"),
            P("When you change an event people are invited to, the Wiki shows what they will be told before it saves. You can add a message."),
            UL([
                "A new time, repeat or place is always sent, and moves the event in people's own calendars.",
                "A new time asks everyone again if they can come.",
                "When only the title, the type or the description changes, **Save without telling** keeps it quiet.",
                "Changing or deleting one day of a repeating event tells people about that day only.",
                "Deleting an event, or taking someone off the list, sends a cancellation that removes it from their calendar. Deleting a whole space sends none.",
            ]),
            SHOT("calendar-invitations-tell.png", "Moving an event: the old and the new time, that everyone is asked again, a message and Save and tell 9 people"),

            H("Reminders"),
            P("The event's own reminders go to everyone invited who hasn't said no: up to three, by email or in the Wiki. For a whole-day event they come on a day before or on the day, at the hour you chose for all-day reminders."),
            P("Anyone who can see an event can add reminders of their own, invited or not: open it and select **Remind me** (or **Change**)."),

            H("What you are told"),
            P("Open your profile settings and select **Calendar and reviews** to choose, for each kind, whether it reaches you in the Wiki, by email or not at all."),
            SHOT("calendar-invitations-my-notifications.png", "Profile settings, Calendar and reviews: a switch in the Wiki and by email for each kind, the time zone, the hours and the calendar address choice"),
            TABLE(["Kind", "At first"], [
                ["**Invitations, changes and cancellations**", "In the Wiki and by email"],
                ["**Reminders before events**", "In the Wiki and by email, as the event says"],
                ["**Answers to events you made**", "In the Wiki. By email it is one a day, only when something changed"],
                ["**A review is asked of you**", "In the Wiki and by email, straight away"],
                ["**Reviews due and pages to keep up to date**", "In the Wiki and by email: one email in the morning, on days when something is due. See [Reviews](reviews.html#reminders)"],
            ]),
            UL([
                "**Your time zone** is taken from your browser until you pick one. Emails show times in it.",
                "**Morning email at** and **All-day reminders at** are hours of your day, 9:00 at first.",
                "**Leave events I was emailed out of my calendar address** stops an event from showing twice when Outlook or Google also reads [your calendar's address](my-calendar.html#use-a-calendar-in-another-calendar-app).",
            ]),

            H("Limits"),
            TABLE(["What", "Limit"], [
                ["People invited to an event", "200"],
                ["Reminders", "3 on an event, and 3 of your own"],
                ["Where", "500 characters"],
                ["A message about a change, a note with an answer", "1,000 and 500 characters"],
                ["Emails one person may cause in a day", "1,000, unless your administrators changed it"],
            ]),
            P("Invitations and reminders are part of the **Standard** licence."),
        ])),

    ("my-calendar", dict(
        label="My calendar", title="My calendar", icon="calendar",
        desc="Choose the calendars in your own calendar, show or hide them, keep favourites, find any calendar with C, and use calendars in Outlook, Google Calendar or Apple Calendar",
        keywords=["my calendar", "personal calendar", "add calendar", "show in my calendar", "favourite", "favorite", "star", "hide", "show",
                  "find a calendar", "switcher", "shortcut c", "subscribe", "ical", "ics", "outlook", "google calendar", "apple calendar",
                  "calendar address", "feed", "stop address"],
        blocks=[
            H("Overview"),
            P("**Calendar** in the left menu is **My calendar**: only the calendars you chose, from any space you can read. The list beside it shows your **Favourites** first, then **My calendars** with a group per space, then under **Automatic** the **Page dates in my spaces**, one row per space; the line above the calendar says how many are shown (**My calendar · 9 of 10 calendars shown**)."),
            P("So that nobody's calendar starts empty, these are in your calendar until you take them out: for every space you are a member of, its first calendar, the calendars made with **Add it to members' calendars**, and its page dates. Any other calendar is in it once you add it. Archived calendars never show."),

            H("Choose what is in it"),
            STEPS([
                "Select **Calendar** in the left menu.",
                ("Select **Find a calendar**, or press C.", "calendar.find"),
                "Type part of the calendar's name or description, its space, or the title of an event in it.",
                "Select **Add to my calendar** beside the calendar, or press S on it. Its events show in your calendar at once.",
            ], howto="put-a-calendar-in-my-calendar", task="Put a calendar of any space you can read in your own calendar"),
            STEPS([
                ("Open the space and select **Calendars** in its sidebar.", "space-rail.calendars"),
                ("Open the calendar's menu (**⋯** beside it).", "space-calendars.calendar-menu"),
                "Turn on **Show in my calendar**.",
            ], howto="put-a-space-calendar-in-my-calendar", task="Put a calendar of the space you are in in your own calendar"),
            P("To take a calendar out, turn off **Show in my calendar** in its menu, or select it again in the finder. Nothing changes for anyone else."),

            H("Show, hide and favourites"),
            UL([
                "The box beside a calendar only hides it on your screen; it stays in your calendar (and in an address for your whole calendar). Your boxes are remembered for you, on every device.",
                "The star, or **Favourite** in its menu, keeps a calendar at the top of your list and of the finder. A favourite doesn't have to be in your calendar: star a holidays calendar just to reach it quickly.",
            ]),

            H("Find and switch calendars"),
            P("Press C on a calendar screen, or select **Find a calendar** in My calendar. The finder searches every calendar of the spaces you can read: names, descriptions, space names and event titles (it then says which event matched)."),
            SHOT("my-calendar-find.png", "Find a calendar: a search for \"release\", the filters All, In my calendar and Favourites, and results with a star and In my calendar or Add to my calendar"),
            UL([
                "**Show**: **All**, **In my calendar**, **Favourites**, or **This space** when you opened it in a space.",
                "↑ and ↓ move, Enter opens the calendar in its space, S adds it to or takes it out of your calendar, F makes it a favourite.",
                "Calendars are also found by the Wiki's [search](search.html), under **Calendars**.",
            ]),

            H("Use a calendar in another calendar app"),
            P("An address lets an app such as Outlook, Google Calendar or Apple Calendar show your whole calendar, or one calendar, and keep it up to date."),
            STEPS([
                "Select **Calendar** in the left menu.",
                ("Select **Use in another calendar app** under your calendars.", "calendar.subscribe"),
                "Under **What the address shows**, pick **My whole calendar** or one calendar, then select **Make an address**.",
                "Copy the address now: it is shown only once.",
                "In your calendar app, add a calendar from the internet (a subscription) and paste the address. How often the app reads it is up to the app.",
            ], howto="use-a-calendar-in-another-calendar-app", task="Show a calendar, or your whole calendar, in Outlook, Google Calendar or Apple Calendar"),
            SHOT("calendar-subscribe.png", "Use in another calendar app: What the address shows with My whole calendar picked, Make an address, and Your addresses (2 of 20) with when each was made, whether it was read, and Stop"),
            UL([
                "**Subscribe** in a space's calendars opens the same dialog with that space's calendars; **Use in another calendar app** in a calendar's menu makes an address for that calendar alone.",
                "An address is read as you, with your access at that moment: a space you can no longer read empties from it.",
                "It covers 30 days back to a year ahead. A repeating event is sent as a repeating event, with its changed and cancelled days, so the app shows the same as the Wiki. Page dates are only in an address for your whole calendar.",
                "An event's type reaches the app as its category (`CATEGORIES`, in English: **Release**, **On call**, **Leave**…), which apps such as Outlook can colour or filter by. Events of type **Other** have none.",
                "You can have 20 addresses. The dialog lists them with when each was made and last read.",
            ]),
            WARN("Anyone who has an address can read what it shows, so keep it to yourself. Lost one or shared it by mistake? Select **Stop** beside it, then make a new one."),
            P("An address also stops when its calendar is deleted, when you sign out of your other sessions or change your password, and when an administrator ends your sessions; make a new one then. To add just one event to another app, use **Download .ics** in the event's details."),
        ])),

    ("calendar-blocks", dict(
        label="Calendars on a page", title="Calendars on a page", icon="calendar",
        desc="Put one or more calendars on a page as a month, a week or an upcoming list: what readers see, adding events from the page, and exports",
        keywords=["calendar block", "calendar macro", "team calendar", "calendar on a page", "insert calendar", "upcoming", "coming up",
                  "agenda", "events on a page", "add to my calendar", "open calendar", "export calendar", "pdf", "word"],
        blocks=[
            H("Overview"),
            P("A **Calendar** block shows events on a page: one or more [calendars](space-calendars.html) of any space you can see, as a month, a week or an upcoming list. It always shows the calendars as they are now, so the page never needs updating when an event changes. Each reader sees only the calendars they are allowed to."),
            SHOT("calendar-block-page.png", "A published page with a Calendar block: the month of December 2026 with the Releases and Team events calendars, Add to my calendar and Open calendar, and a narrow upcoming list further down"),

            H("Put a calendar on a page"),
            STEPS([
                ("Open the page and select **Edit**.", "page.edit"),
                "On an empty line type **/calendar** and press Enter, or choose **Insert** in the toolbar and then **Calendar**.",
                "Under **Calendars**, select **Add a calendar…** and pick one or more. Without a choice the block shows **All calendars of this space**, including calendars added later.",
                "Choose **Show as** (**Month**, **Week** or **Upcoming list**) and where it **Starts at**. Check the **Preview**: it shows the block as you see it.",
                "Select **Insert calendar**, then publish the page.",
            ], howto="put-a-calendar-on-a-page", task="Show one or more calendars on a page as a month, a week or an upcoming list"),
            SHOT("calendar-block-options.png", "The Calendar dialog: the Releases and Team events calendars chosen, Show as Month, Week or Upcoming list, Starts at Today, the switches for readers adding events, page dates and weekends, and the Preview"),
            TABLE(["Option", "What it does"], [
                ["**Calendars**", "Up to 10 calendars, from this space or any space you can see. None chosen: **All calendars of this space**, also ones added later"],
                ["**Show as**", "**Month**, **Week** or **Upcoming list**"],
                ["**Starts at**", "**Today, moving with the date** (the block always shows the current month, week or days), or **A fixed month** you pick, such as the month of a launch"],
                ["**List**", "For the upcoming list: the next 5, 10 or 20 events, or the next 7, 30 or 90 days"],
                ["**Readers can add events from the page**", "People who may add events to the chosen calendars get a **+** on each day"],
                ["**Show page dates of this space**", "Adds the space's scheduled publishes and review dates"],
                ["**Show weekends**", "Off: the month and week leave out Saturday and Sunday, and the list leaves out events only on those days"],
            ]),
            P("To change the block later, select it in the editor and choose **Calendar settings** (the gear) in the bar above it; the bin removes it. The dialog is the same, with **Save**."),

            H("What readers see"),
            UL([
                "Each calendar's events in its colour and icon, with the legend of the calendars shown at the top. Selecting an event opens its details, as in the calendar itself.",
                "Readers only see calendars of spaces they can read. When some are hidden from a reader, the block says so (**2 calendars are not shown to you.**) without naming them.",
                "When a chosen calendar was deleted, people who can edit the page see **This calendar was removed. Edit the block to choose another.**; readers just don't see it.",
                "On a public page, visitors who are not signed in see **Sign in to see this calendar.** instead of the events.",
                "**Add to my calendar** puts the block's calendars in the reader's [own calendar](my-calendar.html) in one go; it reads **In my calendar** once they are. **Open calendar** opens the calendar the block shows, or the space's calendars when it shows several.",
                "In a narrow place (a column, or a phone) a month shows as a small month with dots under the days, and a week as the upcoming list, **Coming up**. When the list has more than it shows, a link under it (**3 more events**) opens the calendar.",
            ]),
            SHOT("calendar-block-list.png", "An upcoming list in the editor: Coming up, with each event's day, title, time and calendar, and the + to add an event"),

            H("Add events from the page"),
            P("With **Readers can add events from the page** on, a reader who may add events to one of the chosen calendars (see **Who can add events** in [Calendars of a space](space-calendars.html#create-a-calendar)) gets a **+** on each day. It opens quick add, as on the calendar screen; the event goes in the chosen calendar and shows for everyone at once. Readers who may not add see no **+**."),

            H("Download as PDF or Word"),
            P("When the page is [downloaded](import-and-export.html) as PDF or Word, a Calendar block becomes a list of the next events the person downloading may see, from the day the file is made (or from the block's fixed month), as many as the block's list size. Times are in the time zone of the browser it was downloaded from."),

            H("Limits"),
            TABLE(["What", "Limit"], [
                ["Calendars in one block", "10"],
                ["Calendar blocks on one page", "20"],
                ["Events in the upcoming list", "5, 10 or 20, or the next 7, 30 or 90 days"],
            ]),
            P("A block raises no event of its own: it is part of the page, saved and published with it. Events added from the page raise the usual calendar events ([Calendars](calendar.html#events-audit-and-api))."),
        ])),

    ("analytics", dict(
        label="Analytics", title="Analytics", icon="activity",
        desc="How pages and spaces are read, who publishes, and which pages need looking after (Pro)",
        keywords=["analytics", "views", "readers", "statistics", "stats", "reading time", "popular pages", "content health",
                  "stale", "broken links", "search misses", "csv", "export", "pro", "clean up", "cleanup", "tidy", "tidy up", "archive pages", "old pages", "out of date"],
        blocks=[
            NOTE("Analytics needs a Pro or Enterprise licence. Without one, the Analytics entries don't show and no views are recorded. See [Licensing](licensing.html)."),
            H("Overview"),
            P("Analytics shows how the spaces you read are read and kept up. Numbers follow within a quarter of an hour. Pick the **Period**: 7 days, 30 days, 90 days or 12 months, each compared with the same length of time before it."),
            STEPS([
                "Choose **Analytics** in the left menu.",
                "Pick the **Period**: 7 days, 30 days, 90 days or 12 months.",
                "Read the totals, the chart and the most viewed pages and spaces; open **People** or **Posts** where shown.",
                "Choose **Export CSV** to download the numbers.",
            ], howto="see-analytics", task="See how the spaces you read are read and kept up"),
            SHOT("analytics-overview.png", "Analytics: views, readers, pages published and editors, the views by day chart and the most viewed spaces"),
            TABLE(["Where", "What it shows"], [
                ["**Analytics** in the left menu", "Every space you can read: views, readers, pages published, editors and average reading time, views or readers by day, the most viewed pages and spaces, who published, and content health"],
                ["The **Analytics** tab of a space's settings", "The same for one space, with **People** (who read and who published) for the space's admins"],
                ["**Analytics** under a page's title", "One published page: its views, readers, reading time and **Was this page helpful?** answers"],
            ]),
            STEPS([
                ("Open the space and choose **Space settings** in its left menu.", "space-rail.settings"),
                "Open the **Analytics** tab.",
                "Pick the **Period**, then read the totals, the chart and the most viewed pages.",
                "Space admins open **People** to see who read and who published, and **Posts** for the space's blog.",
            ], howto="see-a-spaces-analytics", task="See how one space is read and kept up"),

            H("Blog posts"),
            P("A space's Analytics tab has a **Posts** tab for its [blog](blogs.html): how many posts the space has and how many were published in the period, their views and readers, the most read posts (views, readers, reading time, likes and comments in the period) and the authors whose posts were read most. Posts aren't included in the lists of pages."),
            SHOT("analytics-posts.png", "A space's analytics, Posts: posts and new posts, views and readers, the most read posts and their authors"),

            H("What is counted"),
            UL([
                "A view is a published page opened in the browser. The same person opening the same page again within 10 minutes is one view.",
                "Readers who aren't signed in count as views (shown apart), not as readers.",
                "Reading time is the time the page was on screen with the tab visible.",
                "Pages read through API tokens aren't counted, and drafts never are.",
                "Each view is kept 90 days, and who read what each day 25 months. Daily counts per page and space are kept as long as the page or space.",
            ]),
            P("Who read what is shown only to a space's admins. Everyone else sees counts. Names of people who published follow the space's rule for seeing people."),
            SHOT("analytics-page.png", "A page's analytics: views, readers, reading time and the helpful answers"),

            H("Content health"),
            P("**Content health** lists pages that need looking after, ten of each with a total:"),
            TABLE(["List", "Pages"], [
                ["**Not updated in 180 days**", "Published pages nobody has published a new version of in that time"],
                ["**Drafts left open**", "Drafts and pages in review nobody has changed for 30 days (in a space's analytics, for people who edit pages there)"],
                ["**Broken links**", "Pages that link to or include pages that are gone. Checked every hour."],
                ["**Least helpful**", "Pages readers marked as not helpful most often"],
                ["**Searches with no results**", "What people in your organization searched for at least twice and didn't find (in Analytics in the left menu, for administrators)"],
                ["**Questions and answers**", "Questions asked in the period, answered and with an accepted answer, and all still open (in Analytics in the left menu)"],
            ]),
            SHOT("analytics-health.png", "Content health: stale pages, drafts left open, broken links and searches with no results"),

            H("Tidy a space"),
            P("Content health is where tidying a space starts. Archive pages that are no longer needed: an archived page leaves readers' view and the page tree's published pages, but stays in the space, and its editors can set it back to **Published** at any time. Nothing is deleted."),
            STEPS([
                ("Open the space and choose **Space settings** in its left menu.", "space-rail.settings"),
                ("Open the **Analytics** tab.", "space-tabs.analytics"),
                ("Under **Content health**, look through **Not updated in 180 days**, **Drafts left open** and **Broken links**, and open a page that needs looking after.", "space-analytics.health"),
                ("To put a page away, open it in the editor and set **Status** to **Archived** in the page details. Archive the pages under a published page first.", "page-edit.status"),
                ("To have Kee look for pages that seem out of date every week, open **Kee › Scheduled help** in the space's settings and tick **Look for pages that are out of date**.", "space-help.stale-pages"),
            ], howto="tidy-a-space", task="Tidy a space: find stale pages, old drafts and broken links, and archive what is no longer needed"),
            P("Or ask Kee **Help me clean up this space**. It reads the space's content health, says what needs looking after and can propose archiving the clearly stale pages, up to 25 at a time, for you to apply. Kee never deletes pages, and it fixes neither old drafts nor broken links: those need a person."),

            H("Export"),
            P("**Export CSV** downloads the most viewed published pages of the period (up to 10,000): space, page, title, views, views by readers not signed in, readers and average reading time, for the spaces in view."),
        ])),

    ("mobile", dict(
        label="On a phone", title="Using the Wiki on a Phone", icon="sun",
        desc="Reading, editing, whiteboards, Q&A and the calendar on a small screen",
        keywords=["mobile", "phone", "tablet", "small screen", "touch", "ios", "android", "responsive"],
        blocks=[
            H("Overview"),
            P("The Wiki works in the browser on a phone: nothing to install. Every screen fits the width of the phone, and buttons and links are large enough to tap."),
            SHOT("mobile-page.png", "A published page on a phone"),
            UL([
                "The left menu opens from the menu button in the header.",
                "Rows in lists and tables (spaces, analytics, content health) open wherever you tap them.",
                "Wide tables in a page scroll sideways inside the page.",
                "Videos play in the phone's own player.",
            ]),

            H("Editing"),
            P("People who edit a page can edit it on a phone, together with others, as on a computer. The formatting toolbar scrolls sideways, and **Page details** (status, reviews, plans, versions, comments) is under the page instead of beside it."),
            SHOT("mobile-editor.png", "The editor on a phone, with the toolbar above the page"),
            P("If the connection drops on the move, keep the tab open: your changes are saved when it returns. See [Editing together](editing-together.html)."),

            H("Calendar and Q&A"),
            P("On a phone the calendars become chips above the calendar, the month view marks each day's entries with dots, and the whole day is the button: tap it to see that day's entries under the calendar. **List** shows the next 30 days. A long press does what a right-click does on a computer, and every action on an event is in its details, which open as a sheet from the bottom. See [Calendar events](calendar-events.html#keyboard-and-touch). Q&A works in full: ask, answer, vote and comment."),
            SHOT("mobile-calendar.png", "My calendar on a phone: the calendars as chips, the month with dots, and the selected day's events listed below"),
            H("Whiteboards"),
            P("On a phone a [whiteboard](whiteboards.html) opens to read; while you edit it keeps seven tools at the bottom (select, hand, pen, sticky note, shape, text and undo), and comments, history and facilitation are in the ⋯ menu. Pinch to zoom, add and edit notes and draw with your finger. **Items on this whiteboard** opens as a sheet from the bottom."),
            SHOT("mobile-whiteboard.png", "A whiteboard being edited on a phone: Close at the top, the tools at the bottom and the zoom bar"),
            H("Galleries and task reports"),
            P("A [gallery](files-and-attachments.html#gallery) shows two columns on a phone; tap an image to see it full screen and swipe to the next one. A [task report](tasks.html#task-report) fits the phone's width too, each task with its due date, assignee and page."),
            SHOT("phone-gallery.png", "A gallery on a phone: two columns of images"),
            SHOT("phone-task-report.png", "A task report on a phone: each task with its due date, assignee and page under it"),
            NOTE("On tablets, controls use their compact desktop size. Plugin screens that need a large screen say so on a phone."),
        ])),
    ("mirror-spaces", dict(
        label="Mirror spaces", title="Mirror spaces", icon="file",
        desc="Show the docs of a git repository, or of archives a pipeline uploads, as read-only pages of a space: sources, schedules, webhooks, suggested edits and converting back",
        keywords=["mirror", "mirror space", "git", "github", "gitlab", "gitea", "forgejo", "bitbucket", "github pages", "gitlab pages", "docs as code", "markdown", "mkdocs", "docusaurus", "static site", "html", "zip", "upload", "pipeline", "ci", "sync", "schedule", "webhook", "read-only", "suggest an edit", "pull request", "merge request", "convert", "pro"],
        blocks=[
            H("Overview"),
            P("A **mirror space** shows documentation that lives somewhere else as pages of a wiki space: the Markdown or HTML files of a git repository, or archives a person or a build pipeline uploads. The pages follow the source. Each sync creates the pages of new files, updates the pages of changed files and moves the pages of removed files to the trash. Nobody edits a mirror space's pages in the Wiki; they are changed at the source."),
            P("Everything around the pages works as in any space: search, comments, reactions, labels, watching, analytics and exports."),
            SHOT("mirror-spaces-tab.png", "A space's Mirror tab: a git source with its last sync, and the sync history"),
            NOTE("Mirror spaces need a **Pro** licence ([Licensing](licensing.html)) and can be turned off by an administrator. A mirror reads the files of a repository, not a published site: it never crawls GitHub Pages or GitLab Pages, it reads the repository those sites are built from."),

            H("Creating a mirror space"),
            P("A space is a mirror space from the moment it is created. Choose **New space**, then **Mirror space** under **Kind of space**, and fill in the name, key and visibility as for any space. The choice is offered to people who may set mirrors up; a normal space can't become a mirror space later."),
            SHOT("mirror-spaces-new.png", "New space: choosing a mirror space instead of a normal one"),
            P("A mirror space has only what a mirror needs: **Overview** (its pages), **Mirror** (its sources), **Members** and **Settings**. It has no blog, trash, import or templates, since nothing is written in it. A normal space has no Mirror tab."),

            H("Setting a mirror up"),
            P("A new mirror space opens on its **Mirror** tab. A space admin chooses **Add a source** and fills in where the pages come from."),
            SHOT("mirror-spaces-setup.png", "Set up a mirror: the host, repository, branch, folder, schedule and access token"),
            TABLE(["Field", "What it means"], [
                ["**Name**", "What the source is called in the space, such as \"Product docs\""],
                ["**Where the pages come from**", "**Git repository** (read through its host) or **Uploaded archives** (a ZIP a person or a pipeline uploads)"],
                ["**Host**", "GitHub, GitLab, Gitea or Forgejo, or Bitbucket Cloud. **Host address** is for a host of your own (GitHub Enterprise, self-managed GitLab, Gitea, Forgejo)"],
                ["**Repository**, **Branch**, **Folder**", "`owner/name`, the branch to follow, and the folder whose files become pages (empty for the whole repository)"],
                ["**Files**", "**Automatic** reads the kind of file the folder mostly holds: Markdown, or HTML pages when it holds more HTML files than Markdown files (a generated site's repository usually keeps a README or two beside its pages); or choose one. For HTML pages, **Content selector** names the element that holds a page's content (`article.doc`, `.content`); empty tries `main` and `article`"],
                ["**Access token**", "Needed for a private repository and for suggested edits. Stored encrypted and never shown again. Give it read access to the repository; for suggested edits, also the right to push branches and open pull or merge requests"],
                ["**Schedule**", "How often the branch is checked for new commits: every hour, every 6 hours, every day, or only when asked"],
                ["**Published site**", "Optional: where the docs are published, for a **View on the site** link on each page"],
                ["**Let readers suggest edits**", "See [Suggesting an edit](#suggesting-an-edit). Markdown files on GitHub and GitLab"],
                ["**Put its pages under a page of their own**", "The source's pages go under one top-level page named after it. Useful when a space follows several sources"],
            ]),
            P("A space can follow up to 20 sources: choose **Add a source** for the next one."),
            STEPS([
                "Open the mirror space's **Mirror** tab.",
                "Choose **Add a source**.",
                "Fill in **Name** and **Where the pages come from**, then the host, **Repository**, **Branch** and **Folder** (or pick **Uploaded archives**).",
                "Add an **Access token** for a private repository or suggested edits, and pick the **Schedule**.",
                "Choose **Set up**. Copy the webhook's **Payload URL** and **Secret** now if you want syncs on every push: they are shown once.",
                "Choose **Sync now** for the first sync, or wait for the schedule.",
            ], howto="set-up-a-mirror-space", task="Set up a mirror space's source and run its first sync"),

            H("What becomes a page"),
            UL([
                "Each folder becomes a page holding its files' pages; a folder's `index.md`, `README.md` or `_index.md` is the folder page's text. Titles come from front matter (`title`), else the first heading, else the file's name. `tags` become labels, and images in the source become attachments.",
                "The order and titles of a MkDocs `nav` (`mkdocs.yml`) and of Docusaurus `_category_.json` files are followed when pages are first made.",
                "Notes and warnings written as `!!! note` (MkDocs), `:::tip` (Docusaurus) or `> [!NOTE]` (GitHub) become panels.",
                "HTML pages: the content element is converted to Wiki blocks; scripts, styles and the site's own navigation are left out.",
                "Links between files become links between pages.",
            ]),

            H("Syncs"),
            P("A git mirror syncs on its schedule, when someone chooses **Sync now**, and within seconds of a push when a webhook is set up. A sync only does work when the branch has a new commit. The Mirror tab shows the sync under way and the history: when, what started it, the commit, and how many pages were created, updated and removed. **Pause** stops a source's syncs until **Resume**."),
            H("Webhooks"),
            P("When a mirror is set up, the Wiki shows a **Payload URL** and a **Secret** once. Add a webhook for push events on the git host with both (content type JSON). The Wiki checks every call's signature with the secret, and a push to another branch does nothing. If the secret is lost, **New webhook secret** makes another; the old one stops working at once."),
            SHOT("mirror-spaces-webhook.png", "The webhook's payload URL and secret, shown once after setting a mirror up"),

            H("Uploading archives"),
            P("A source set to **Uploaded archives** takes a ZIP of the docs. Each upload makes the source's pages match the archive. Upload in the Mirror tab (large files are sent in parts and resume after a dropped connection), or from a pipeline with an [API token](api-tokens.html) of a space admin:"),
            CODE("curl -X PUT \\\n  -H \"Authorization: Bearer $WIKI_TOKEN\" \\\n  -H \"Content-Type: application/zip\" \\\n  --data-binary @site.zip \\\n  \"https://wiki.example.com/api/spaces/docs/mirrors/<mirror id>/archive?label=build-42\""),
            P("`label` is shown in the sync history. One request takes archives up to 32 MiB; larger ones go through the upload in parts, as the browser does. The mirror's id is in the API's list of the space's mirrors (`GET /api/spaces/{key}/mirrors`)."),

            H("When a sync would remove many pages"),
            P("A sync that would remove more than 5 pages and more than a fifth of the source's pages stops and waits: usually a folder was renamed, or the wrong branch or archive was sent. The Mirror tab lists the pages, and a space admin chooses **Remove … pages and go on** or **Cancel sync**. Removed pages go to the space's trash and can be restored from there until the trash is emptied. A pipeline that means it can add `allowRemovals=true` to its upload."),
            SHOT("mirror-spaces-removals.png", "A sync waiting for a yes before it removes pages, with the list of pages"),

            H("Reading a mirrored page"),
            P("A strip above each mirrored page says which source it comes from, when it was last synced and which file it is, with links to **Edit at source** on the git host and, when the mirror has a published site, **View on the site**."),
            SHOT("mirror-spaces-page.png", "A mirrored page: the strip with its source file, Edit at source and Suggest an edit"),

            H("Suggesting an edit"),
            P("Where a mirror lets readers suggest edits, people who may comment in the space see **Suggest an edit** on the strip. It opens the page's source text; change it, say what you changed, and the Wiki opens a **pull request** (GitHub) or **merge request** (GitLab) on the source that names you. The page changes in the Wiki once the request is merged and the mirror syncs."),
            SHOT("mirror-spaces-suggest.png", "Suggest an edit: the page's Markdown source and a line saying what changed"),
            UL([
                "The request is opened with the mirror's access token, so people don't need an account on the git host.",
                "If the file changed on the source while you were editing, the Wiki says so; start again from the new text.",
                "Each person can open 20 suggestions a day.",
            ]),

            H("Converting to a normal space"),
            P("**Convert** on the Mirror tab stops mirroring: the space's mirrors are removed, nothing syncs any more, and its pages, with their history, comments and attachments, can be edited in the Wiki like any others. A converted space can't become a mirror space again."),
            P("Removing a single source leaves its pages as they are; the space stays a mirror space until it is converted."),

            H("For administrators"),
            P("**Settings → Security → Mirrors** (`settings:write`):"),
            SHOT("mirror-spaces-settings.png", "Settings → Security → Mirrors: allow mirror spaces, who sets them up, the largest archive and internal git hosts"),
            TABLE(["Setting", "Default", "Effect"], [
                ["**Allow mirror spaces**", "On", "Turned off, mirror spaces stay as they are and nothing syncs. Sources can still be removed and spaces converted"],
                ["**Who sets mirrors up**", "Space admins", "Or site administrators only: setting a mirror up decides where the Wiki reads from and which token it holds. It also decides who may create a mirror space. Space admins then see their mirror space's sources without changing them"],
                ["**Largest archive (MiB)**", "512", "Between 1 and 10,240: the largest repository archive or upload a sync reads"],
                ["**Internal git hosts**", "None", "Hosts on private addresses that mirrors may reach, one per line (at most 50). Any other private address is refused"],
            ]),
            UL([
                "Syncs run in the background on any server, one step at a time; a sync that fails 5 steps in a row stops with its reason in the history.",
                "A mirror's syncs write pages as the person who set it up. If that person can no longer sign in, syncs stop until a space admin chooses **Take over** on the mirror.",
                "Setting up, changing and removing mirrors, syncs, suggestions and converting are in the [audit log](logging-and-audit.html) and raise [events](events.html): `mirror.create`, `mirror.update`, `mirror.delete`, `mirror.convert` (a [policy](policies.html) can refuse them, for example to allow only some hosts or repositories), `mirror.synced`, `mirror.failed`, `mirror.suggestion.create` and `mirror_settings.update`.",
                "Without a Pro licence nothing syncs; existing mirror spaces stay readable, and can be converted.",
            ]),

            H("What isn't there yet"),
            UL([
                "Git hosts other than GitHub, GitLab, Gitea, Forgejo and Bitbucket Cloud: upload archives from a pipeline instead.",
                "A file renamed in the source becomes a new page; the old page, with its comments, goes to the trash.",
                "Pages that already exist aren't moved or re-ordered by later syncs.",
                "**View on the site** guesses a Markdown file's address; sites with unusual permalinks may not match.",
                "Suggested edits change the source text of one Markdown file; there is no rich editor for them.",
            ]),
        ])),
]
