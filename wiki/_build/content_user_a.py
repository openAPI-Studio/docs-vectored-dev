"""Wiki doc pages (user_a): first steps, navigation, search, profile and
alerts, spaces, the page tree, the editor and blocks. See content.py.
Keep in step with apps/wiki and libs/platform-ui in the depotex repo."""
from engine import H, P, UL, OL, TABLE, NOTE, WARN, STEPS, CODE, SHOT

USER_A = [
    # ------------------------------------------------------------------
    ("getting-started", dict(
        label="Getting started", title="Getting started with the Wiki", icon="rocket",
        desc="Sign in, find your spaces, read a page and write your first one",
        keywords=["getting started", "sign in", "first steps", "spaces", "pages", "reader", "editor", "guest"],
        blocks=[
            H("What the Wiki is"),
            P("The Wiki holds your organization's pages: runbooks, handbooks, decisions, plans. Pages live in **spaces**, one per team or project, and each space decides who can read and who can write. Inside a space, pages form a tree: a page can have pages under it, as many levels deep as you need."),
            P("Several people can edit a page at the same time. Readers see the last **published** version; what editors change stays a draft until someone publishes it. See [Drafts and publishing](drafts-and-publishing.html)."),

            H("Sign in"),
            P("Open the address your administrator gave you and sign in with your email and password, or with your organization's single sign-on button when one is set up. **Forgot password?** sends you a link to choose a new one."),
            SHOT("getting-started-sign-in.png", "The sign-in page"),
            P("If your administrator turned on anonymous access, people without an account can read **public** spaces without signing in. They see the reading view only: no editing, watching, copying or answering \"Was this page helpful?\". See [Anonymous access](anonymous-access.html)."),

            H("Your first ten minutes"),
            STEPS([
                "**Find your spaces.** After signing in you land on **Spaces**: every space you can see. **Yours** lists only the spaces where you have a role. See [Spaces](spaces.html).",
                "**Read a page.** Open a space, then a page in its tree on the left. The page shows its last published version, who changed it and when.",
                "**Watch what matters.** **Watch** on a page sends you an alert each time a new version is published. See [Profile and notifications](profile-and-notifications.html).",
                "**Write a page.** If you are an editor of the space, **New page** in the page tree creates a draft. Write it, then **Publish**. See [Pages and the page tree](pages-and-the-page-tree.html) and [The editor](editor.html).",
                "**Find anything later.** Press **Ctrl+K** (**⌘K** on a Mac) or **/** to search spaces, pages, labels and questions. See [Search](search.html).",
            ]),

            H("What you can do depends on your role"),
            P("Each space gives its members one of four roles. Your role in a space shows at the top of the space (**Your role: Editor**) and in the **Your role** column of the space list."),
            TABLE(["Role", "Can"], [
                ["Viewer", "Read pages"],
                ["Commenter", "Read pages and comment on them"],
                ["Editor", "Read, create, edit, move and delete pages"],
                ["Admin", "Everything, including members, settings and deleting the space"],
            ]),
            P("Spaces that are **internal** or **public** can be read by more people than their members; only members can edit them. Creating a new space is for super admins by default."),

            H("Where to go next"),
            UL([
                "[Home and navigation](home-and-navigation.html): the sidebar, the header and the **Create** button.",
                "[The editor](editor.html) and [Blocks and macros](macros.html): writing and formatting pages.",
                "[Comments](comments.html), [Reviews](reviews.html) and [Editing together](editing-together.html): working on a page with others.",
                "[Q&A](qna.html), [Calendars](calendar.html) and [Analytics](analytics.html).",
            ]),
        ])),

    # ------------------------------------------------------------------
    ("home-and-navigation", dict(
        label="Home and navigation", title="Home and navigation", icon="grid",
        desc="The sidebar, the header, the Create button, and how links to spaces and pages work",
        keywords=["navigation", "sidebar", "menu", "header", "create", "home", "dashboard", "breadcrumbs", "help", "profile menu", "phone"],
        blocks=[
            H("Overview"),
            P("Every screen of the Wiki has the same frame: a sidebar on the left and a header across the top. The Wiki's home is the **Spaces** list: opening the Wiki's address without a path takes you there."),
            SHOT("home-and-navigation-shell.png", "A space's overview with the sidebar on the left and the header at the top"),

            H("The sidebar"),
            TABLE(["Entry", "What it opens"], [
                ["**Dashboard**", "What waits for you, what people did and the cards you chose. See [Your dashboard](dashboard.html)."],
                ["**Spaces**", "Every space you can see. See [Spaces](spaces.html)."],
                ["**Blogs**", "Posts from every space's blog you can read. See [Space blogs](blogs.html#the-company-blogs-page)."],
                ["**Q&A**", "Questions and answers for your organization, when you may read them. See [Q&A](qna.html)."],
                ["**Calendar**", "My calendar: the calendars you chose from every space, with scheduled publishes and review-by dates. Each space has its own under **Calendars** in its sidebar. See [Calendars](calendar.html)."],
                ["**Analytics**", "Who reads what. Shown only when your licence includes analytics. See [Analytics](analytics.html)."],
                ["**Planner**", "Your organization's Planner, in a new tab. Near the bottom, shown only while an administrator has linked one. See [Work items from Planner](agile-planner.html#open-planner)."],
                ["**Org settings** / **Settings**", "At the bottom, for people who manage the installation. See [Settings reference](settings-reference.html)."],
            ]),
            P("Pages that installed [plugins](plugins.html) add are listed under **Plugins** in the sidebar. The button at the top left folds the sidebar. On a phone the sidebar opens from the menu button instead."),

            H("The header"),
            P("On the left of the header are the Wiki's logo and name (as your administrator set them in **Appearance**). The search box, **Search the wiki**, sits in the middle, and the buttons on the right: **Create** and **Ask Kee**, then help, alerts and your profile. On a phone the search box is a magnifier button."),
            SHOT("home-and-navigation-header.png", "The header: the Wiki's name, Search the wiki in the middle, then Create, Ask Kee, help, alerts and the profile"),
            UL([
                "**Search** finds spaces, pages, labels and questions as you type, and **See all results** opens the results page with filters. **/** or **Ctrl+K** opens it from anywhere. See [Search](search.html).",
                "**Create** starts something new: a **Space** (if you may create spaces) or a **Question** (if you may ask). Each item shows only with its permission.",
                "The **?** button opens help.",
                "The bell shows your alerts, with the number of unread ones. See [Alerts](alerts.html).",
                "Your picture or initials open the profile menu: **Edit Profile**, theme, language and sign out. See [Profile and notifications](profile-and-notifications.html).",
            ]),
            SHOT("home-and-navigation-create.png", "The Create menu: a new space or a new question"),

            H("Inside a space"),
            P("A space has tabs across the top: **Overview** (its description and pages), **Members**, and for the right roles **Analytics**, **Settings**, **Trash** and **Import**. The page tree on the left lists the space's pages. On a page, the breadcrumbs above the title show where it sits in the tree; each part is a link."),

            H("Links"),
            P("Every space and page has its own address, so you can bookmark it or paste it in a chat. A space's address uses its key (`/spaces/eng`); a page's address uses a fixed id, so it keeps working when the page is renamed or moved within the space. People who can't see the space get a message that the page doesn't exist or can't be seen; nothing about it is shown."),
        ])),

    # ------------------------------------------------------------------
    ("search", dict(
        label="Search", title="Search", icon="search",
        desc="Find pages, blog posts, comments, files, whiteboards, events and questions, narrow them with filters, share a search by its link, and get Kee's answer above the results",
        keywords=["search", "find", "palette", "ctrl+k", "cmd+k", "shortcut", "spaces", "pages", "posts", "blog posts", "comments", "attachments", "files", "whiteboards", "calendar events", "questions",
                  "filters", "filter", "type", "space", "archived", "label", "labels", "people", "worked on", "created", "groups", "date", "updated", "sort", "newest", "oldest", "relevance",
                  "copy link", "share search", "phone", "kee", "answer", "get an answer", "api"],
        blocks=[
            H("Overview"),
            P("The search box at the top of every screen, **Search the wiki**, finds what you can open across the Wiki. Open it by clicking the box, with **Ctrl+K** (**⌘K** on a Mac), or with **/** when you aren't typing in a field. On a phone, tap the search button in the header; the search fills the screen."),
            P("As you type, the box shows quick matches: spaces, pages, labels and questions, and for administrators settings, people and groups. **Enter** on **See all results** opens the **search results page**, which searches every kind of content and lets you narrow the results with filters."),
            SHOT("search-palette.png", "Search: spaces, pages and labels matching what was typed"),
            P("Inside a space, the box offers **See all results for “…” in** followed by the space's name: the results page then opens already filtered to that space. Remove the space filter to search everywhere."),

            H("The search results page"),
            P("The results page (`/search`) lists everything that matches, best matches first, 20 at a time with **Load more**. Each result shows what it is (a page, a comment, a file…), the space and page it is in, a passage with the words you searched for marked, who made it and when. Type in the search field at the top of the page to change the words; the results follow as you type."),
            SHOT("search-results.png", "The search results page: the filters on the left with counts, the applied filters as chips above the results, and results of two types"),
            TABLE(["Type", "What is found"], [
                ["**Pages**", "Title and text of the newest published version"],
                ["**Blog posts**", "Title and text of published posts, in spaces whose blog is on"],
                ["**Comments**", "The text of page comments; opens the page at the comment. A resolved thread is marked **Resolved**"],
                ["**Attachments**", "Files attached to pages, by their file name (not the text inside them)"],
                ["**Databases** and **Database entries**", "A [database's](databases.html) title and description; an entry's title, text and notes, without the fields you can't see"],
                ["**Whiteboards**", "A whiteboard's title and the text on it (needs a licence with whiteboards)"],
                ["**Calendar events**", "An event's title and description, in the calendars you can see"],
                ["**Calendars**", "A calendar's name and description"],
                ["**Questions**", "Title and text of a question in [Q&A](qna.html) and of its answers, when you may read Q&A. Each question is listed once: found by an answer, it shows that answer's passage and opens at it. Marked **Answered** when it has an accepted answer"],
            ]),
            P("Only what you could open yourself is found: nothing of a space you can't see, no page under a lock you aren't on (nor its comments, files or whiteboards), no drafts, and nothing in the trash. Results from a mirror space are marked **Mirror**, and from an archived space **Archived**."),

            H("Filters"),
            P("On a wide screen the filters are a column beside the results; on a narrower one they are a row of buttons above them; on a phone they open from **Filters** (below). Each filter you apply shows as a chip above the results: the **×** on a chip removes it, **Clear all** removes them all. **Sort** next to the result count orders the results by **Relevance**, **Newest** or **Oldest**."),
            TABLE(["Filter", "What it does"], [
                ["**Type**", "One or more of the types above. Each shows how many results it has"],
                ["**Space**", "One or more spaces, with counts. **More spaces** finds others by name. **Include archived spaces** adds results from archived spaces, which are left out otherwise"],
                ["**Label**", "Pages and posts with a label. With more than one label, **Has every label** finds only those that carry all of them; otherwise any of them is enough"],
                ["**People**", "**Worked on**: created or changed by the people you pick (a page's versions, a whiteboard's editors, the author of anything else). **Created**: created by them. **People or groups** opens a picker with a **People** and a **Groups** tab; a group finds results by anyone now in it. Needs permission to see people's profiles"],
                ["**Date**", "**Past week**, **Past 30 days**, **Past 90 days**, **Past year** or **Custom range…**, by when it was **Last changed** or **Created**"],
            ]),
            SHOT("search-filters-people.png", "The People filter: Worked on or Created, with two people picked in the People and groups picker"),
            P("Signed in, you can also browse without words: pick a filter and the results list everything that matches it, newest first. When nothing has every word you typed, results with some of them are shown, with a note saying so."),
            STEPS([
                ("Type what you're looking for in the search box at the top of the screen and press **Enter** on **See all results**. On the results page, change the words in the search field at any time.", "search.field"),
                ("Use the filters beside the results (on a phone, select **Filters**) to narrow them.", "search.filters"),
                ("Under **Type**, tick the kinds of content you want, such as **Pages** and **Comments**. The numbers show how many results each has.", "search.type"),
                "Pick spaces under **Space**, labels under **Label**, people or groups under **People** and a period under **Date**. Each filter shows as a chip above the results; select its **×** to remove it.",
                ("Choose **Relevance**, **Newest** or **Oldest** under **Sort**.", "search.sort"),
                "Select **Copy link** to share the search with its filters.",
            ], howto="find-with-filters", task="Find pages, comments, files and other content with search filters"),

            H("When nothing is found"),
            P("With filters applied, the page tries leaving each one out and offers up to two buttons, such as **Remove “Past 30 days”**, for those that would find something. Without filters it suggests checking the spelling or using fewer words. Searching for words alone also shows **Also found:** settings, people and groups that match, for people who may see them."),

            H("Share a search"),
            P("The words, the filters and the sort are part of the page's address, so **Copy link** (or the browser's address bar) shares the search exactly, **Back** undoes the last filter you applied, and a bookmark keeps the search. Whoever opens the link sees only what they may open: filters they can't use (a space they can't see, a person whose profile they may not see, a group they aren't in) are left out, and the page says **Some filters in this link don't apply to you and were left out.**, with **Clean up link** to drop them from the address."),

            H("On a phone"),
            P("On a phone the applied filters are a row of chips under the search field. **Filters**, with the number applied, opens a sheet from the bottom of the screen: each filter on its own line with what it is set to, **Sort**, and a **Show N results** button that counts the results as you change the filters. **Clear all** removes every filter."),
            SHOT("search-phone-filters.png", "On a phone: the Filters sheet with Type, Space, Label, People and Date, Sort, and Show 10 results"),

            H("Kee's answer on the results"),
            P("While [Kee](kee.html) is on and you may use Ask Kee, the results page offers **Ask Kee about these results** above them. **Get an answer** has Kee read the results you can see and answer your search in a few sentences, with numbered links to its sources; the results it cites are marked **Cited in the answer**. Kee reads only within the search's filters: the spaces, labels, people, dates and types you chose."),
            SHOT("search-kee-answer.png", "Kee's answer above the search results, with its three sources and Continue in Ask Kee; the cited result is marked below"),
            UL([
                "Nothing is sent to Kee until you select **Get an answer**, unless an administrator chose **Answer questions automatically**: then a search that reads as a question (such as `how do we rotate certificates`) is answered once you press Enter, never while you are typing. See [Search and search by meaning](kee-search.html#answers-on-the-search-results).",
                "**Continue in Ask Kee** opens the conversation in the Ask Kee panel to ask more; it then stays in your Ask Kee history. An answer you don't continue isn't kept in your history.",
                "Each answer counts against your daily Kee limit; once it is used up the card says so and when it starts again, and the results still work.",
                "Kee leaves out spaces where it is switched off: the card says which results it didn't read. When every space you filtered on has Kee off, no answer is offered.",
                "The arrow at the top right hides the card; it stays hidden in this browser until you show it again.",
                "Visitors who aren't signed in never get an answer.",
            ]),
            STEPS([
                ("Search for something and open the results page.", "search.field"),
                ("Above the results, select **Get an answer**.", "search.ask"),
                "Read the answer and its numbered sources; select **Continue in Ask Kee** to ask a follow-up question.",
            ], howto="get-an-answer-from-search", task="Get Kee's answer to a search, from the search results"),

            H("Visitors who aren't signed in"),
            P("While [anonymous access](anonymous-access.html) is on, visitors get the search box too, in the header beside **Sign in**. They find published pages and blog posts in public spaces, can filter by type (pages or posts), space and date and sort the results, and must type words to search. Archived spaces, labels, people, comments, files and questions aren't searched for them. A strip on the results page leads to sign-in, keeping the search. Visitors have a smaller search budget (30 a minute per address)."),

            H("How matching works"),
            P("Each word you type must start a word of the result: `fail run` finds **Payments failover runbook**, and so does `run`, but `book` doesn't. Dots, dashes, underscores and `@` separate words. Type at least two letters or digits, and at most 200 characters. Case and order don't matter. Pages and posts are found within about a minute of publishing; comments, files, events and whiteboards within about a minute of a change."),

            H("Using the keyboard"),
            UL([
                "In the search box, **↑** and **↓** move through the results, **Enter** opens the highlighted one, **Esc** closes the search.",
                "With the box empty, your last five searches are offered. They are kept in this browser only; **Clear** forgets them.",
                "**Ctrl+K** opens the search even while you are typing in a page.",
            ]),

            H("Searching through the API"),
            P("`GET /api/wiki/search` is the results page's search: `q` for the words, and `type`, `space`, `label` (with `labels=all`), `author`, `contributor`, `group`, `updated` (`7d`, `30d`, `90d`, `1y` or `YYYY-MM-DD..YYYY-MM-DD`) with `date=updated|created`, `sort=relevance|new|old` and `archived=1` as filters. It answers 20 results a page (`limit` up to 50) with counts per type and space; pass `pagination.nextCursor` back as `cursor` for the next page. It never finds more than the [API token](api-tokens.html)'s owner could, and `dropped` names filters that were left out for them."),
            CODE('curl -H "Authorization: Bearer $WIKI_TOKEN" "https://wiki.example.com/api/wiki/search?q=failover&type=page,comment&space=ops"'),
            P("`GET /api/search` still answers the search box's quick matches (`kind`: `spaces`, `pages`, `page-text`, `labels` or `questions`)."),
        ])),

    # ------------------------------------------------------------------
    ("profile-and-notifications", dict(
        label="Profile and notifications", title="Your profile and notifications", icon="users",
        desc="Your avatar, theme and language, watching pages, mentions, and which alerts you get",
        keywords=["profile", "avatar", "theme", "dark mode", "language", "notifications", "watch", "stop watching", "mention", "@", "preferences", "mute", "password", "sessions"],
        blocks=[
            H("Your profile settings"),
            P("Open your profile settings from the profile menu (your picture or initials, top right) with **Edit Profile**. The sections are in three groups: **Account** (Profile, Preferences, Notifications), **Sign-in** (Security, Active sessions) and **Access** (API tokens, Connected apps, **Calendar and reviews**, and sections that installed plugins add). On a phone the sections are a row of tabs above the content."),
            UL([
                "**Profile**: change your avatar (a preset picture, or upload JPEG, PNG or WebP up to 2 MB) and see your name, email and role. An administrator changes your name and email.",
                "**Preferences**: the theme and language (below).",
                "**Notifications**: which alerts you get (below).",
                "**Security**: change your password, and **Download my data**.",
                "**Active sessions**: where you are signed in; sign out one session or all the others.",
                "**Calendar and reviews**: which invitations, reminders and reviews reach you in the Wiki and by email, your time zone and hours. See [What you are told](calendar-invitations.html#what-you-are-told).",
                "**API tokens**: tokens for scripts and integrations. See [API tokens](api-tokens.html).",
                "**Connected apps**: applications you allowed to act for you. See [OAuth applications](oauth-applications.html).",
                "**Kee** (while Kee is on): how many Kee requests you have used today and when the count starts again. See [Kee](kee.html#your-daily-limit).",
            ]),

            H("Theme and language"),
            P("Under **Preferences**, pick **Light**, **Dark** or **High contrast**; each card previews that theme. **Language** sets the language of menus, messages, numbers and dates: English or German (Deutsch). Both are saved for your account and follow you to other devices. The profile menu has the same two choices as a shortcut."),
            SHOT("profile-and-notifications-theme.png", "Profile settings → Preferences: the three themes and the language"),

            H("Watching a page"),
            P("**Watch** (the eye in the bar above a page) sends you an alert each time a new version of it is published. The number beside the eye is how many people watch the page, and the eye is crossed out while you don't. Choose it and use **Watch this page** to start or stop. You watch a page automatically when you create it or publish a version of it; once you stop watching, the Wiki doesn't sign you up again."),
            SHOT("profile-and-notifications-watch.png", "The panel behind the eye: your own switch, who watches the page, and adding someone"),
            UL([
                "A version published as a **Minor change** doesn't alert watchers.",
                "You aren't alerted about your own publish.",
                "A new comment on a page you watch alerts you too. See [Comments](comments.html).",
                "You are only alerted while you can still read the page and your account is active.",
                "If a publish also mentions you, you get the mention alert for it, not the watchers' alert as well.",
            ]),
            H("Who watches a page"),
            P("The panel behind the eye also lists everyone who watches the page. People who may edit pages in the space, or manage its settings, can change the list for others:"),
            UL([
                "**Add someone** finds people of your organization by name. Only people who can read the page are offered, so someone a [page lock](page-locks.html) keeps out can't be added.",
                "The **✕** beside a name removes that person. Publishing the page later doesn't sign them up again, but they can watch it again themselves.",
                "Nobody is alerted that they were added or removed.",
            ]),
            P("Everyone else sees the list and changes only their own watching. The list and the number need permission to see the space's people (`profiles:view`); without it you see only your own switch. Databases have the same panel."),
            NOTE("Watching a whole space or a label isn't available yet: watch the pages you care about."),

            H("Mentions"),
            P("Editors can mention someone in a page by typing **@** and part of their name, then picking them from the list, which shows each person's profile picture (initials for people without one). When the page is next published, each person it mentions gets an alert, once per page: being mentioned again in a later version of the same page doesn't alert them again. Mentions in [comments](comments.html) alert the person when the comment is posted."),
            UL([
                "The list offers active people of the space's organization, matched on their name (never their email). In a private space, only the space's members and administrators who read every space can be mentioned: add someone to the space to mention them.",
                "Mentioning needs permission to see people's profiles; editors without it don't get the list.",
                "Readers who may not see people's profiles, and visitors who aren't signed in, see the name only.",
                "Someone mentioned on a page locked so they can't read it isn't alerted. Once they can read it again, the next publish that still mentions them alerts them.",
            ]),

            H("Choosing which alerts you get"),
            P("**Notifications** in your profile settings (also the settings icon in the bell panel, and **Preferences** on the notifications page) controls what reaches you:"),
            UL([
                "**Opt out of non-critical alerts** stops everything but critical alerts and the categories your administrator forces on everyone.",
                "Muted categories stop one kind of alert. Forced categories can't be muted and show a lock icon.",
                "A summary below says what you'll receive. Changes wait in a bar at the bottom until you **Save preferences** or **Discard** them.",
            ]),
            SHOT("profile-and-notifications-preferences.png", "Profile settings → Notifications: opt-out, muted and forced categories"),
            NOTE("The Wiki's alerts arrive in the bell and on the notifications page. Invitations, reminders and reviews also come by email (choose which under **Calendar and reviews**); email delivery of other page alerts isn't available yet. To stop alerts about one page, choose the eye above it and turn **Watch this page** off."),
        ])),

    # ------------------------------------------------------------------
    ("alerts", dict(
        label="Alerts", title="Alerts and the notifications page", icon="bell",
        desc="The bell, what the Wiki alerts you about, and the notifications page",
        keywords=["alerts", "notifications", "bell", "unread", "mark read", "clear", "mention", "review", "comment", "watch"],
        blocks=[
            H("The bell"),
            P("The bell at the top right shows how many unread alerts you have (**99+** past 99). Click it to open the panel; on a phone it fills the screen. New alerts arrive while you work, with no need to reload."),
            SHOT("alerts-bell.png", "The bell's panel: unread alerts, newest first"),
            UL([
                "**Unread** and **All** tabs. Alerts are grouped by **Today**, **Yesterday** and **Earlier**.",
                "Click an alert, or the dot beside it, to mark it read; click the dot again to mark it unread.",
                "**Open the page** (or **Open the question**) goes to what the alert is about.",
                "**Mark all read** marks every alert read. The settings icon opens your [notification preferences](profile-and-notifications.html).",
                "**View all notifications** opens the notifications page.",
            ]),

            H("What the Wiki alerts you about"),
            TABLE(["Alert", "When"], [
                ["**<page> was updated**", "A new version of a page you watch was published (not for a minor change)"],
                ["**You were mentioned in <page>**", "A published version mentions you for the first time"],
                ["**New comment on <page>**", "Someone commented on a page you watch, or in a thread you took part in"],
                ["**You were mentioned in a comment on <page>**", "A comment mentions you"],
                ["**Review requested: <page>**", "Someone asked you to review a page. See [Reviews](reviews.html)"],
                ["**<page> was approved** / **Changes requested on <page>**", "A reviewer answered your request"],
                ["**A review of <page> is overdue**", "The date for a review you were asked for has passed"],
                ["**<page> is due for review**", "The review-by date of a page you keep up to date is today, or has passed. See [Reviews](reviews.html#review-by-dates)"],
                ["Invitations to events", "You are invited, an event you are invited to changes or is cancelled, or someone answers yours. See [Invitations and reminders](calendar-invitations.html)"],
                ["Event reminders", "Before an event, as the event or your own reminder says"],
                ["**A scheduled publish of <page> didn't happen**", "A publish you scheduled couldn't be made, or the draft changed after you scheduled it"],
                ["**New feedback on <page>**", "A reader answered \"Was this page helpful?\" with No and left a note. See [Labels and feedback](labels-and-feedback.html)"],
                ["Q&A alerts", "Answers, comments, accepted answers, mentions and new questions with a tag you follow. See [Q&A](qna.html)"],
            ]),
            P("Each alert is for you alone and names nobody else it went to. A newer alert about the same page and the same thing replaces the older one, so a busy page doesn't fill your bell."),

            H("The notifications page"),
            P("**View all notifications** (or the address `/alerts`) lists every alert you have. It opens on **Unread**."),
            SHOT("alerts-page.png", "Notifications: the views, what happened and Warnings only on the left, and every notification with its actions"),
            UL([
                "**Inbox**: Unread, All or Cleared, with how many each holds.",
                "**What happened** has one line for each kind of alert you have, with how many; **Everything** shows them all. The filters stay in place while the list scrolls, and are a row above the list on a phone.",
                "**Warnings only** keeps warnings and critical alerts. The Wiki's own alerts are **info**.",
                "**Select several** to **Mark read** or **Clear** them together; on Cleared, **Restore** brings them back.",
                "Clearing only hides the alert for you. A cleared alert shows **Undo** for a moment.",
                "**Preferences** opens your notification preferences; **Load more** shows older alerts.",
            ]),
            NOTE("**What happened** lists kinds of alert by name (Watched pages, Comments, Mentions in pages, Review requests, Answers…), each covering every page or question of that kind. To stop alerts about one page, choose the eye above the page and turn **Watch this page** off."),
        ])),

    # ------------------------------------------------------------------
    ("spaces", dict(
        label="Spaces", title="Spaces", icon="book",
        desc="What a space is, who can see it, roles and members, icons, labels, categories, archiving, stars, space settings, and creating one",
        keywords=["space", "spaces", "visibility", "private", "internal", "public", "members", "roles", "viewer", "commenter", "editor", "admin", "groups", "service accounts", "settings", "delete space", "templates", "key", "icon", "image", "labels", "category", "categories", "archive", "archived", "restore", "star", "starred", "favourite"],
        blocks=[
            H("What a space is"),
            P("A space holds a team's or a project's pages, and has its own members. Every page belongs to one space, and the space decides who can read it and who can write. Pages have no access rules of their own: everyone who can read the space can read all of its published pages."),

            H("The space list"),
            P("**Spaces** in the sidebar lists every space you can see, with its icon, visibility, category, labels, when it last changed and your role. **All** shows them all, **Yours** only those where you have a role. Filter by name with **Search spaces**, by visibility, or by category with the chips above the list (each shows how many spaces it holds)."),
            UL([
                "**Starred** spaces show as cards at the top. Select the star next to a space, on the list or on its overview, to star or unstar it. Stars are yours alone: nobody else sees them.",
                "Select a label on a space to list only the spaces with that label; select it again, or the cross on the filter, to see them all.",
                "Archived spaces are left out. Turn on **Show archived** to list them too.",
            ]),
            SHOT("spaces-list.png", "Spaces: starred spaces as cards, category chips, and each space's icon, labels and role"),

            P("Besides its pages, each space has a **Blog** tab for dated posts: updates, announcements and stories. See [Space blogs](blogs.html)."),

            H("Who can see a space"),
            TABLE(["Visibility", "Who can read", "Who can edit"], [
                ["**Private**", "Only members of the space", "Members with the Editor or Admin role"],
                ["**Internal**", "Everyone in your organization who can sign in", "Members with the Editor or Admin role"],
                ["**Public**", "Anyone, even without signing in", "Members with the Editor or Admin role"],
            ]),
            P("A space can only be made **public** while anonymous access is on, which a super admin turns on in Settings → Security. If anonymous access is turned off later, public spaces stay readable by signed-in people only until it is back on. See [Anonymous access](anonymous-access.html)."),

            H("Roles"),
            P("Each member of a space has one role. A person can be a member directly or through a group; everyone in a group gets the group's role, and the highest role a person has counts."),
            TABLE(["Can", "Viewer", "Commenter", "Editor", "Admin"], [
                ["Read pages", "Yes", "Yes", "Yes", "Yes"],
                ["Comment on pages", "No", "Yes", "Yes", "Yes"],
                ["Create, edit, move and delete pages", "No", "No", "Yes", "Yes"],
                ["Write blog posts and edit your own", "No", "If the space allows", "Yes", "Yes"],
                ["Edit anyone's blog post, manage the blog", "No", "No", "No", "Yes"],
                ["Manage members", "No", "No", "No", "Yes"],
                ["Change name, description and visibility", "No", "No", "No", "Yes"],
                ["Delete the space", "No", "No", "No", "Yes"],
            ]),

            H("Add people from the Spaces menu"),
            P("The quickest way to add someone to a space, whether a user, several people or a group, and give them a role. You don't have to open the space or its settings: every space in the **Spaces** menu on the left has a **⋯** menu, and its admins find **Add people** there. You also need to be allowed to view profiles, as on the Members page."),
            SHOT("spaces-add-people.png", "Add people, opened from a space's ⋯ menu: two people and a group chosen, with the role they get"),
            STEPS([
                ("Point at **Spaces** on the left, then at the space, and select its **⋯**. On a phone, open the menu first and tap **⋯** beside the space.", "spaces-menu.actions"),
                ("Select **Add people**. It opens in the middle of the page, or at the bottom of a phone's screen.", "spaces-menu.add-people"),
                ("Type a name, an email address or a group's name, and pick from the list. **Enter** takes the marked one. Repeat for everyone who gets the same role.", "spaces-menu.people"),
                ("Choose the role: **Viewer**, **Commenter**, **Editor** or **Admin**. The line under it says what the role can do.", "spaces-menu.role"),
                ("Select **Add**. It takes effect at once.", "spaces-menu.add"),
            ], howto="add-people-from-the-spaces-menu", task="Add a person, a user, a member, several people or a group to a space with a role: the quickest way, from any screen"),
            P("Someone who already has a role shows as **Already Viewer** (or their role) and can't be picked, so nobody's role is changed by mistake. Change or remove roles under **All members**, which opens the Members page. If someone couldn't be added, they stay in the field and **Try again** repeats only them. People aren't told that they were added."),

            H("Members"),
            P("The **Members** tab lists the people, service accounts and groups with a role in the space. **Compare roles** shows the table above. Filter by kind (People, Groups, Service accounts) or by name. Change roles and remove members here. To add someone, [Add people](#add-people-from-the-spaces-menu) in the Spaces menu is quicker."),
            SHOT("spaces-members.png", "Members: each member's kind and role, with the role comparison open"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Members** under **People & access** in the settings list.", "space-tabs.members"),
                ("To add someone from here, search under **Add member** for a person, service account or group and pick it from the list.", "space-members.search"),
                ("Pick a **Role** and select **Add**. It takes effect at once.", "space-members.add"),
                "To change a role, pick another one next to the member. To take a member out, **Remove** and confirm. Roles they have through a group stay.",
            ], howto="add-a-space-member", task="Change the role of a member of a space, remove a member, or add one on the space's Members settings page"),
            P("Only the space's admins can add members or change roles. Only the space's members, and people allowed to view profiles, can see who has a role in it."),

            H("Who can open a space"),
            P("Who can open a space comes from two things: its **visibility** and its **members**. A private space is open to its members only. An internal space is also open, for reading, to everyone signed in from its organization, and a public space to everyone signed in (and to visitors while anonymous access is on). Wiki administrators can open every space."),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar. **Details** shows its visibility.", "space-rail.settings"),
                ("Select **Members** in the settings list to see each person, service account and group with a role, and the role.", "space-tabs.members"),
                "A group's role covers everyone in it. Open the group under **Settings → Groups** to see who that is.",
            ], howto="see-who-can-open-a-space", task="See who can open or edit a space: its visibility, its members and their roles"),
            P("You can also ask Kee **Who has access to this space?**: it answers with the visibility, the members by role and how many people each group holds, as far as you may see them."),

            H("Check why someone can see a page"),
            P("**Check access** on the **Members** tab answers why a person can or can't read, comment on or edit the space, or one page of it. The answer is the Wiki's own check, run as that person, with the steps it comes from: the space's visibility, their role and whether it is theirs directly or through a group (the highest one marked), a role that covers every space, an archived or mirror space, each page lock above the page, blog authorship and whether the page is a draft."),
            SHOT("spaces-members-check-access.png", "Check access: a viewer through the Support group can't read a page under a view lock"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Members** under **People & access** in the settings list.", "space-tabs.members"),
                ("Under **Check access**, pick the **Person**, and paste a page's link or id under **Page** to ask about a page rather than the whole space.", "space-members.check-access"),
                ("Select **Check**.", "space-members.check"),
                ("Read the answer: whether they can read, comment and edit, and the steps that decide it.", "space-members.check-result"),
            ], howto="check-why-someone-can-see", task="Check why a person can or can't see or edit a space or a page"),
            UL([
                "Anyone can check their own access. Asking about someone else is for the space's admins, who can pick anyone with a role in the space; it is recorded in the audit log.",
                "A page you can't see yourself can't be checked, whoever you ask about. A lock on a page you can't see is shown without its page's name.",
                "Someone in another organization, or without a role here, can't be looked up: the answer is the same as for someone who doesn't exist.",
                "You can also ask Kee **Why can't Robin see this page?** on the page, or about the space.",
            ]),

            H("Creating a space"),
            P("**Create → Space** in the header, or **New space** on the space list, opens the form. By default only super admins may create spaces. Creating a space gives nobody a role in it: add members, and an admin, right after."),
            SHOT("spaces-new.png", "New space: name, key, description and visibility"),
            STEPS([
                ("Open **Spaces** in the sidebar and select **New space**.", "spaces.new-space"),
                ("Enter the **Name**. The **Key** is filled in from it; change it now if you want another, because it can't be changed later.", "space-new.name"),
                "Add a **Description** and pick the **Visibility**.",
                ("Select **Create space**. The space opens, still without members.", "space-new.create"),
                "Add members, and at least one admin, in **Space settings → People & access → Members**.",
            ], howto="create-a-space", task="Create a space"),
            TABLE(["Field", "What to enter"], [
                ["**Name**", "What people call the space, such as **Engineering handbook**."],
                ["**Key**", "Used in links (`/spaces/eng`). 2–40 lowercase letters and digits, optionally separated by single hyphens. It can't be changed later."],
                ["**Description**", "What the space is for, shown on its overview."],
                ["**Visibility**", "Private, internal or public (above)."],
            ]),

            H("Icon, labels and category"),
            P("Each space has an icon, which shows next to its name on the space list, its overview and the space switcher. Until an admin picks one, the space shows the first letters of its name. Space admins change it in **Space settings → Details** with **Change icon…**:"),
            TABLE(["Kind", "What it is"], [
                ["**Gallery**", "One of 24 built-in abstract images, grouped by style (gradients, rings, stripes, waves, shapes, dots). **Surprise me** picks one at random."],
                ["**Initials**", "Up to 8 characters, such as two letters or an emoji, on one of six theme colours. Left empty, the letters come from the space's name."],
                ["**Upload**", "Your own image: PNG, JPEG or WebP, up to 2 MB. It is cropped to a square from the middle."],
            ]),
            P("The preview shows the icon as it will appear. **Use this icon** saves it at once."),
            SHOT("spaces-icon.png", "Space icon: the gallery with its style filters, and the preview"),
            UL([
                "**Labels**: up to 10 per space. They are the same labels pages carry; the space list can be filtered by one. See [Labels and feedback](labels-and-feedback.html).",
                "**Category**: one per space, or none. Categories group the space list; the list of categories is kept by administrators in **Settings → Space categories** (below).",
            ]),

            H("Archiving a space"),
            P("A space that is no longer worked on can be archived instead of deleted. Space admins select **Archive space** in **Space settings → Archive or delete** and confirm."),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Archive or delete** under **Danger zone** in the settings list.", "space-tabs.danger"),
                "Select **Archive space** and confirm. To bring it back, select **Make active again** on the same page.",
            ], howto="archive-a-space", task="Archive a space, or make an archived space active again"),
            UL([
                "Its pages stay readable by the same people, but nobody can create, edit, move or delete pages, write blog posts, comment or import into it, admins included.",
                "It is left out of the space list (unless **Show archived** is on) and of the space switcher. Links and search still find its pages.",
                "Its overview says it is archived and since when.",
                "To restore it, select **Make active again** in **Space settings → Archive or delete**, or **Restore** in the notice on its overview. Members, roles and settings are kept while it is archived.",
            ]),

            H("Space categories"),
            P("**Settings → Space categories** holds the categories spaces can be in, such as Teams, Projects or Knowledge base: add, rename, reorder or remove them, then **Save**. Up to 50 categories, each up to 50 characters. Removing a category leaves its spaces in none. It needs the `settings:write` permission, which super admins have."),
            SHOT("spaces-categories.png", "Settings → Space categories: the list in the order the space list shows it"),
            STEPS([
                "Open **Settings** and select **Space categories**.",
                "Select **Add a category** and type its name, or change a name in place. The arrows move a category up or down; the cross removes it.",
                "Select **Save**. **Discard** drops your changes. Spaces in a removed category are left in none.",
                "To put a space in a category, its admins choose it in the space's **Space settings → Details**.",
            ], howto="change-space-categories", task="Add, rename, reorder or remove space categories"),

            H("Space settings"),
            P("The space's admins see **Space settings** at the bottom of the space's sidebar. On a wide screen the settings list sits on the left, grouped, with the page you picked beside it; on a phone the list fills the screen and each page has a back link to it. Each person sees only the pages their role allows."),
            TABLE(["Group", "Pages"], [
                ["**General**", "**Details**: name, description, visibility, icon, labels and category. **Look & feel**: the cover, **Covers on new pages**, and a link to customise the overview"],
                ["**People & access**", "**Members**, **Access requests**, **Page locks**"],
                ["**Content**", "**Page hierarchy** (everyone who can edit pages; see [Rearrange many pages at once](pages-and-the-page-tree.html#rearrange-many-pages-at-once)), **Blog**, **Templates**, **Mirror** (mirror spaces), **Trash**"],
                ["**Kee** (while Kee is on for the Wiki)", "**Assistant**: whether Kee works in this space, the notice for readers, the style guide. **Scheduled help**: the stale page finder, question suggestions, the weekly digest and its findings. See [Kee in a space](kee-data.html#kee-in-a-space)"],
                ["**Automation**", "**Automations** and their **Runs**"],
                ["**Data**", "**Analytics**, **Import**"],
                ["**Danger zone**", "**Archive or delete**: archive the space or make it active again, convert a mirror space, delete the space"],
            ]),
            SHOT("spaces-settings.png", "Space settings: the grouped settings list with Find a setting, and Details open beside it"),
            H("Find a setting"),
            P("**Find a setting** at the top of the list searches every setting by its name and what it does, such as **cover**, **digest** or **archive**. Pick a result with the arrow keys and Enter, or select it: its page opens and the setting is outlined for a moment."),
            SHOT("spaces-settings-find.png", "Find a setting: results for “cover”, each naming its group and page"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Type what you are looking for in **Find a setting**.", "space-tabs.find"),
                "Select a result. Its page opens with the setting outlined.",
            ], howto="find-a-space-setting", task="Find a space setting by name"),
            H("Details"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                "On **Details**, change the name, description, visibility, icon, labels or category.",
                ("Select **Save**. **Discard** puts back what is saved. The key is fixed.", "space-settings.save"),
            ], howto="change-space-settings", task="Change a space's name, description, visibility or other settings"),
            H("Look & feel"),
            P("**Look & feel** shows the overview's cover, with a link to change it on the overview, and **Covers on new pages**: while it is on, new pages and blog posts get a pattern that stands apart from the space icon. It is saved at once. **Customise overview** opens the overview ready to arrange, and **Customise sidebar** opens the space's sidebar ready to arrange (see [Customise a space's sidebar](space-sidebar.html))."),
            SHOT("spaces-settings-appearance.png", "Space settings → Look & feel: the cover, Covers on new pages, and Customise overview"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Look & feel** under **General** in the settings list.", "space-tabs.appearance"),
                "Turn **Covers on new pages** on or off, or select **Customise overview**.",
            ], howto="change-space-look-and-feel", task="Change a space's cover and overview"),
            H("Archive or delete"),
            P("**Archive or delete** holds the changes that are hard to take back. **Archive space** makes the space read-only ([Archiving a space](#archiving-a-space)); a mirror space can be converted to a normal space here; **Delete space** removes the space, its pages and its members' roles for good, once you type the space's key. Deleting needs the space delete permission."),
            SHOT("spaces-settings-danger.png", "Space settings → Archive or delete: Archive space and Delete space"),
            WARN("Deleting a space can't be undone. Its pages don't go to the trash."),

            H("Events and API for space properties"),
            P("Changing a space's icon, category or status raises `space.update`; archiving and restoring also raise `space.archive` and `space.restore`, changing its labels raises `space.label.update`, and saving the category list raises `space_categories.update`. [Policies](policies.html) can refuse them, for example to keep certain spaces from being archived, and [automation](automation.html) can react. Stars raise no event: they are personal, like watching a page. Every change except a star is in the [audit log](logging-and-audit.html)."),
            TABLE(["Method", "Path", "Permission", "What it does"], [
                ["PATCH", "`/api/spaces/{key}`", "Space admin", "Also sets `icon` (initials or gallery), `categoryId` (0 for none) and `status` (`active` or `archived`)"],
                ["PUT", "`/api/spaces/{key}/icon`", "Space admin", "Upload an image as the icon (the raw PNG, JPEG or WebP as the body)"],
                ["GET", "`/api/spaces/{key}/icon`", "Read the space", "The uploaded icon"],
                ["PUT", "`/api/spaces/{key}/labels`", "Space admin", "Replace the space's labels"],
                ["PUT, DELETE", "`/api/spaces/{key}/star`", "Read the space, signed in", "Star or unstar the space for yourself"],
                ["GET", "`/api/spaces`", "Signed in or anonymous", "Also filters by `status`, `category`, `label` and `starred=true`"],
                ["GET", "`/api/wiki/space-categories`", "Anyone who may list spaces", "The categories"],
                ["PUT", "`/api/wiki/space-categories`", "`settings:write`", "Save the category list whole"],
            ]),

            H("Other tabs"),
            UL([
                "**Locked pages**: the space's page locks, with who locked each page and **Unlock**, for the space's admins. See [Page locks](page-locks.html#locked-pages-in-space-settings).",
                "**Access requests**: people asking to join the space or to edit its pages, with **Approve** and **Deny**, and the switch **Let people ask for access**, for the space's admins. See [Access requests](access-requests.html#the-access-requests-tab).",
                "**Planner**: the Planner spaces this space works with, live ticket keys and the Work page, while a Planner is linked. See [Choose a space's Planner spaces](agile-planner.html#choose-a-space-s-planner-spaces).",
                "**Trash**: pages deleted in the space, for people who can edit pages. See [Pages and the page tree](pages-and-the-page-tree.html#deleting-and-the-trash).",
                "**Import**: bring in a Confluence space export or Markdown files (space admins, when imports are allowed). See [Import and export](import-and-export.html).",
                "**Analytics**: how the space's pages are read, when your licence includes analytics. See [Analytics](analytics.html).",
            ]),
        ])),

    # ------------------------------------------------------------------
    ("covers", dict(
        label="Covers and the overview", title="Covers and the space overview", icon="grid",
        desc="Cover images on space overviews and pages, patterns, brand images and uploads, repositioning, featured pages and customising the overview",
        keywords=["cover", "covers", "banner", "header image", "pattern", "shuffle", "reposition", "brand images", "upload", "featured", "featured pages", "customise overview", "overview layout", "cards", "start here", "cover images"],
        blocks=[
            H("What a cover is"),
            P("A cover is the image across the top of a space's overview or of a page. It can be one of the built-in **patterns** (drawn in your theme's colours, so it looks right in light and dark mode), one of your organization's **brand images**, or an image you **upload**. Every cover keeps a point in view when the frame crops it, which you set with **Reposition**."),
            SHOT("covers-space-overview.png", "A space overview with a pattern cover, the space icon overlapping it and Featured pages as cards"),

            H("Change a space's cover"),
            P("Space admins see the cover's buttons when they point at it (on a phone they are always shown). Every change to a space's cover applies at once; there is nothing to save."),
            STEPS([
                "Open the space's **Overview** and point at the cover.",
                "Choose **Change cover**. **Patterns** offers a colour, **Soft** or **Vivid**, and a pattern; **Brand images** offers your organization's images; **Upload** takes a PNG, JPEG or WebP of up to 10 MB.",
                "**Shuffle** picks a pattern in a colour that stands apart from the space icon. **Remove cover** takes the cover away.",
                "To change which part of the picture shows, choose **Reposition**, drag the picture (or use the arrow keys, Shift for bigger steps), then **Save position**.",
            ]),
            SHOT("covers-picker.png", "The cover picker: colours, Soft or Vivid, and the patterns"),
            P("The pencil on the space icon opens the icon's settings. A space without a cover shows **Add cover** to its admins."),
            P("You can also ask Kee: \"give this page a teal waves banner\" or \"shuffle the space's cover\". Kee proposes the cover and nothing changes until you apply it; on a published page, readers then see it at the next publish. Outside AI apps can set covers too. See [Tools](kee-tools.html). Uploading your own image is done in the wiki, not through Kee."),

            H("Page covers"),
            P("Anyone who may edit a page can give it a cover in the editor: **Add cover** above the title, then **Change cover**, **Width**, **Reposition**, **Shuffle** or the bin to remove it. The published page only shows the cover."),
            P("A cover is part of the page's draft: readers keep seeing the published one until you select **Publish**. Changing nothing but the cover is enough to publish a new version, and every version keeps the cover it was published with. See [Page history & versions](page-history-and-versions.html)."),
            STEPS([
                ("Open the page or blog post and choose **Edit**. The cover can't be changed on the published page.", "page.edit"),
                ("Above the title, choose **Add cover**, or point at the cover and choose **Change cover** for another pattern, a brand image or an upload.", "page-edit.cover"),
                ("Choose **Reposition** to drag the picture into place and **Save position**, **Shuffle** for another pattern, or the bin to remove the cover.", "page-edit.cover"),
                ("Choose **Width** to make the cover narrower, wider or edge to edge.", "page-edit.cover-width"),
                ("Select **Publish**. Readers see the new cover from then on.", "page-edit.publish"),
            ], howto="change-a-page-cover", task="Add or change the cover of a page or blog post"),
            SHOT("covers-page.png", "A page cover in the editor, above the title"),
            SHOT("covers-reposition.png", "Repositioning a page cover: drag the image, then Save position"),

            H("Cover width"),
            P("A cover is as wide as its page until you choose a width of its own: point at the cover in the editor and choose **Width**."),
            TABLE(["Width", "What it looks like"], [
                ["**Narrow**", "As wide as the text of a narrow page, with rounded corners."],
                ["**Medium**", "As wide as a medium page, with rounded corners."],
                ["**Full width**", "The whole page area inside its margins, with rounded corners."],
                ["**Edge to edge**", "From the side menu to the edge of the window, touching the bar above, with square corners."],
                ["**Match page width**", "Follows the page: when the page's width changes, so does the cover. This is how every cover starts."],
            ]),
            SHOT("covers-width-menu.png", "The Width menu on a page cover: Narrow, Medium, Full width, Edge to edge and Match page width"),
            SHOT("covers-edge-to-edge.png", "A published page with an edge-to-edge cover above a narrow column of text"),
            P("The editor and **Preview** show the cover as readers will see it. On a phone every cover runs edge to edge. Blog posts have the same widths. A space overview's cover always fills the overview."),
            P("Blog posts have covers the same way: in the post editor, above the title. The cover shows at the top of the post and on its card in the blog, the company Blogs page and the dashboard."),
            P("New pages and new blog posts get a pattern automatically, in a colour picked to stand apart from the space icon. Existing pages keep what they have. A space admin can turn this off for the space in **Space settings → Look & feel → Covers on new pages**."),

            H("Customise the overview"),
            P("Space admins choose what the overview shows. **Customise overview** (beside **Change cover**) opens the overview in place with a bar at the top; nothing changes for others until you choose **Save**, and **Cancel** throws your changes away."),
            STEPS([
                "Choose **Customise overview** on the cover.",
                "Under **Featured**, choose **Add a page** to find a page by its title (up to 12). Use the arrows on a card to move it and **✕** to remove it.",
                "In **Overview layout**, switch each section of the main and side columns on or off, and move it with the arrows.",
                "Under **Featured cards**, choose **Cover** (the page's cover on top), **Compact** (a small picture beside the title) or **List**. **Covers on Start here cards** adds covers to the cards of the top of the page tree.",
                "Choose **Save**.",
            ]),
            SHOT("covers-customise.png", "Customising the overview: Featured cards with move and remove buttons, and the Overview layout panel"),
            P("A featured page without a cover shows a pattern picked for it. Readers only see featured pages they can read. Saving featured pages raises `space_featured.update`, and a change of cover or layout raises `space.update`; see [Events](events.html)."),

            H("Brand images and cover settings"),
            P("With an Enterprise licence, administrators with the settings permission manage covers for the whole wiki in **Settings → Cover images**."),
            SHOT("covers-settings.png", "Settings → Cover images: brand images and what people can use"),
            UL([
                "**Brand images** are offered first in every cover picker. Upload one or more (PNG, JPEG or WebP, up to 10 MB each, at most 50), rename them, change their order, and pick one with **Use for new spaces**. **Retire** takes an image out of the pickers while covers that use it keep it; **Delete** removes it, and the covers that used it go back to none.",
                "**Built-in patterns** and **Their own images** (people's uploads) can be turned off. Covers already in use stay until someone changes them.",
                "**A cover on every new page** turns the automatic cover off for every space, and **Pick from** takes it from your brand images instead of the patterns.",
            ]),
            NOTE("Without an Enterprise licence, everyone can use the built-in patterns and their own images, and the settings above aren't available. Changes here raise `cover_images.change`."),
        ],
    )),
    # ------------------------------------------------------------------
    ("space-sidebar", dict(
        label="The space sidebar", title="Customise a space's sidebar", icon="list",
        desc="Choose the shortcuts a space's sidebar shows, pin pages, outside links and Kee agents for everyone, keep your own pins, and turn subpage counts and lock marks on or off",
        keywords=["sidebar", "left nav", "navigation", "rail", "shortcuts", "pin", "pinned", "my pins", "links", "external link", "subpage count", "lock mark", "customise sidebar", "kee agent", "agent", "pin agent"],
        blocks=[
            H("What the sidebar shows"),
            P("Every space has a sidebar beside its pages. From the top: the space's name and icon, the space's **shortcuts** (Overview first), pages, links and Kee agents **Pinned** for everyone, **My pins** (pages you pinned for yourself), and the page tree. **Space settings** is at the bottom, for the people who can open it. A space that never changed it shows Overview, Blog and Calendars, with subpage counts and lock marks in the tree."),
            P("Shortcuts never open more than you could reach anyway: a shortcut to a screen you can't use (Automations for someone who isn't a space admin, say) isn't shown to you, and a pinned page you can't open isn't shown either."),
            P("**Work** joins the shortcuts by itself once the space has a [Planner space](agile-planner.html#a-space-s-work-page). Space admins can move or hide it."),
            SHOT("space-sidebar.png", "A space's sidebar with extra shortcuts, Pinned pages and links, My pins and the page tree"),

            P("To find a page in a long tree, choose the search button next to **Pages** (or press **F**) and type part of its title: the matches replace the tree, each with where it is. **Esc** clears what you typed, and once more closes the field."),

            H("Hide and show the sidebar"),
            P("Point at the sidebar and choose **«** next to the space's name to hide it, so the page takes the whole width. While it is hidden, **» Pages** at the start of the bar above the page brings it back. **[** hides and shows it from the keyboard, and **F** opens it with the cursor in **Filter pages**. On a phone the sidebar isn't beside the page: **»** opens it over the page, and the button in its corner closes it. The Wiki remembers in this browser whether you hid it."),
            SHOT("space-sidebar-hide.png", "The « button next to the space's name, shown while pointing at the sidebar"),
            SHOT("space-sidebar-hidden.png", "A page with the sidebar hidden, and » Pages at the start of the bar to bring it back"),

            H("Customise the sidebar"),
            P("Space admins arrange the sidebar for everyone in the sidebar itself. Nothing changes for others until you choose **Save**; **Cancel** throws your changes away."),
            STEPS([
                ("In the space's sidebar, choose the **Customise sidebar** button at the bottom, next to Space settings (or **Space settings → Look & feel → Sidebar**).", "space-rail.customise"),
                ("Under **Shortcuts**, move a shortcut with the arrows, hide it with the eye, or remove it with **✕**. Overview and Space settings always show.", "space-rail.customising"),
                ("Choose **Add shortcut** for Members, Automations, Run log, Analytics, Templates, Locked pages, Access requests, Trash or Import. Each says who can open it.", "space-rail.add-shortcut"),
                ("Under **Page tree**, turn **Subpage counts** and **Lock marks** on or off. The tree below shows the change at once.", "space-rail.customising"),
                ("Choose **Save**.", "space-rail.save"),
            ], howto="customise-the-space-sidebar", task="Choose which shortcuts a space's sidebar shows and turn subpage counts and lock marks on or off"),
            SHOT("space-sidebar-customise.png", "The sidebar in Customise mode: shortcuts with move, hide and remove buttons, Pinned items and the page tree switches"),
            P("**Reset to default** puts back the sidebar every space starts with. Saving or resetting raises `space_sidebar.update`; see [Events](events.html)."),

            H("Pin pages and links for everyone"),
            P("Space admins can pin up to 12 pages of the space and outside links. Pinned pages show under their title or a shorter name you give them; links show their name and icon, and open in a new tab unless you turn **Open in a new tab** off. A link must be a full web address (`https://…`) or an email link (`mailto:…`)."),
            STEPS([
                ("Choose **Customise sidebar**, then **Pin a page or link** (**Pin a page, link or agent** while Kee is on in the space).", "space-rail.add-pin"),
                "Choose **Page** and find the page by its title, or choose **Link** and give it a name, an address and an icon.",
                "Choose **Add**, move the item with the arrows if you like, then choose **Save**.",
            ], howto="pin-to-the-space-sidebar", task="Pin a page or an outside link to a space's sidebar for everyone"),
            P("You can also pin the page you are reading: open the page's **⋯** menu and choose **Pin to space sidebar** (space admins). It is saved at once."),
            SHOT("space-sidebar-pin.png", "Pin to the sidebar: a page found by its title, or a link with its name, address and icon"),

            H("Pin a Kee agent"),
            P("While [Kee](kee.html) and its studio are on, and Kee is on in the space, space admins can also pin a Kee agent from [Kee studio](kee-studio.html). Choosing it opens **Ask Kee** with that agent picked, ready for a question."),
            P("A pinned agent shows only to signed-in people the agent is shared with (its owner, the people and groups it is shared with, readers of a space it is shared with, or everyone, if it is shared with everyone). Everyone else doesn't see it at all. It also hides while the agent is paused, and for everyone while Kee is off in the space. The agent runs with each person's own access, as it does from Ask Kee."),
            STEPS([
                ("Choose **Customise sidebar**, then **Pin a page, link or agent**.", "space-rail.add-pin"),
                "Choose **Kee agent** and pick the agent. Only agents you can use yourself are listed. Give it a shorter name if you like.",
                "Choose **Add**, move it with the arrows if you like, then choose **Save**.",
            ], howto="pin-a-kee-agent-to-the-space-sidebar", task="Pin a Kee agent to a space's sidebar so the people it is shared with can open it in Ask Kee"),
            SHOT("space-sidebar-agent.png", "A Kee agent pinned in a space's sidebar, and Ask Kee opened with it picked"),
            NOTE("A space admin who can't use a pinned agent (it isn't shared with them, or it is paused) sees it in Customise mode as **An agent you can't use here**, so saving keeps it. To change who sees it, change who the agent is shared with in Kee studio."),

            H("My pins"),
            P("Anyone signed in can keep up to 10 pages of a space in **My pins**, which only they see. Open a page's **⋯** menu and choose **Pin to my sidebar**; point at a pin and choose **✕**, or choose **Unpin from my sidebar** in the menu, to take it away."),
            STEPS([
                ("Open the page and its **⋯** menu.", "page.more"),
                "Choose **Pin to my sidebar**. The page shows under **My pins** in the space's sidebar.",
            ], howto="pin-a-page-for-yourself", task="Pin a page to your own sidebar in a space"),
            NOTE("Pins are kept by the server, so they follow you to every browser. A page that is deleted or that you can no longer open drops out of your pins."),
        ])),

    # ------------------------------------------------------------------
    ("pages-and-the-page-tree", dict(
        label="Pages and the page tree", title="Pages and the page tree", icon="file",
        desc="Reading a page, creating pages, page status, rearranging pages in the side panel or in Space settings, and the trash",
        keywords=["page", "pages", "tree", "new page", "child page", "move", "reorder", "rearrange", "drag", "hierarchy", "page hierarchy", "undo", "delete", "trash", "restore", "status", "draft", "published", "archived", "breadcrumbs"],
        blocks=[
            H("Reading a page"),
            P("Open a page from the space's page tree, a link or [search](search.html). Readers see the page's last published version: its title, the byline under it, the content, and at the bottom \"Was this page helpful?\", links to the **Previous** and **Next** page and [comments](comments.html)."),
            P("The byline shows the picture and name of the person who changed the page last, and under them when it last changed, how long it takes to read and its version (a link to [Page history](page-history-and-versions.html) once it has more than one). Its [labels](labels-and-feedback.html) follow as chips; choose one to see every page with it. **Summarise with Kee** sits at the right of the byline while [Kee](kee.html) is on for you, and on its own row on a phone. A page that isn't published shows editors its status (Draft, In review…)."),
            SHOT("pages-reading-view.png", "A published page as a reader sees it: the byline with picture, name, when it changed, read time, version and labels"),
            P("The bar above the page shows where it is (a long path folds its middle into **…**, which shows the rest), then the page's tools as small buttons. Editors see its status when it isn't published, and a page under a lock shows a lock: point at it for who locked it, choose it for who may read or edit. The eye is **Watch**: it shows how many people watch the page, who they are, and lets you get alerts when it changes ([Profile and notifications](profile-and-notifications.html)). **⋯** holds the rest (**Download** as a Word document or PDF, see [Import and export](import-and-export.html), **Copy**, **Page history**, **Show in tree** and more) and **Edit** (or **E**) opens the editor."),
            SHOT("pages-reading-bar.png", "The bar above a page: the path, the eye with the number of watchers, ⋯ and Edit"),
            P("The page's text sits in a column centred on the screen. **On this page** lists the page's sections once it has two or more headings and marks the one you are reading. It is a menu in the bar above the page, closed until you open it. On Narrow and Medium pages, while the screen has room beside the text, the open menu has a pin (**Pin beside the page**): the list then stays in view in the right margin, with **Comments** and **Back to top** under it, on every page you open. Select the pin again (**Unpin from the page**) to put it back in the menu. Your browser remembers the choice in a cookie; another browser or device starts with the menu. Where there is no room for a pinned list, it waits in the menu. On a phone the list folds under the byline. Jumping to a section stops just below the bar, so the heading is never hidden."),
            SHOT("pages-reading-outline-menu.png", "On this page open in the bar above the page, with the pin at its top right"),
            SHOT("pages-reading-outline.png", "On this page pinned beside the page, with the button that unpins it"),

            P("**Previous** and **Next** under the page go through the space's pages in the order of the page tree, from top to bottom, so you can read a guide from start to end. Only pages you may open are offered; a page at the start or end of the tree has one link."),
            SHOT("pages-reading-end.png", "The end of a page: Was this page helpful?, the Previous and Next links and a comment"),

            H("The page tree"),
            P("The left side of a space lists its pages as a tree. The arrow next to a page shows or hides the pages under it. Readers see published pages only; editors see every page, with a badge for drafts and pages in review."),
            UL([
                "A page can be at most 100 levels deep.",
                "Titles are unique within a space: two pages can't share a title (case is ignored).",
                "Editors rearrange pages right in the tree. See [Rearrange pages in the side panel](#rearrange-pages-in-the-side-panel).",
            ]),

            H("Creating a page"),
            STEPS([
                ("In the space, choose **+** above the tree and **New page** (a top-level page), or **Add a page** on a page (a page under it).", "space-rail.new-page"),
                ("Enter the **Title**. Under **Start from**, keep **Empty page** or pick a template: one of the space's or one from the library. A template can create a whole tree of pages. See [Copies and templates](copies-and-templates.html).", "new-page.fields"),
                ("**Create page** (or **Create 6 pages** for a template with pages). The page opens in the [editor](editor.html).", "new-page.create"),
                ("Write the page, then select **Publish** so readers can see it.", "page-edit.publish"),
            ], howto="create-a-page", task="Create a page in a space"),
            P("A new page starts as a draft: only people who can edit pages in the space see it until it is published. See [Drafts and publishing](drafts-and-publishing.html)."),

            H("Page status"),
            TABLE(["Status", "Who sees it"], [
                ["**Draft**", "Editors of the space only"],
                ["**In review**", "Editors of the space only; see [Reviews](reviews.html)"],
                ["**Published**", "Everyone who can read the space"],
                ["**Archived**", "Editors of the space only"],
            ]),
            P("Editors change it with **Status** in the page's side panel. So that readers never meet a page whose parent they can't see, a page can only be published under published pages, and a page with published pages under it can't be taken back to draft until they are."),

            H("Moving a page"),
            STEPS([
                "Open the page as an editor and choose **Move**.",
                "Pick the page to put it under, or **Top level of the space**.",
                "Under **Place it**, choose **First** or **Last** among its new neighbours, then **Move page**.",
            ]),
            SHOT("pages-move.png", "Move: choose the page to put it under and where among its neighbours"),
            P("The pages under it move with it. A page can't go under itself or one of its own pages, and a published page can only go under a published page. Its address stays the same."),

            H("Rearrange pages in the side panel"),
            P("Everyone who can edit pages in a space can rearrange them in its page tree. A move is saved at once, for everyone, and the message that confirms it has **Undo**. People who only read the space don't see the dots or the moves."),
            STEPS([
                ("Open the space and rest the pointer on a page in the tree. After a moment six dots show beside it.", "space-rail.pages"),
                ("Drag the page. A line shows where it lands between two pages; move the pointer left to take it out a level.", "space-rail.pages"),
                ("To put it under a page, drop it on the middle of that page, which lights up. Hold it over a closed page to open it.", "space-rail.pages"),
                "Let go to move it, or press **Escape** to leave it where it was. **Undo** in the message puts it back.",
            ], howto="rearrange-pages-in-the-side-panel", task="Change the order of a space's pages, or put a page under another one, by dragging it in the side panel"),
            SHOT("pages-hierarchy-drag.png", "Dragging a page in the side panel: a line shows where it lands, and a label names the page it goes under"),
            P("Without dragging, open **⋯** next to the page, also on a phone:"),
            TABLE(["In the ⋯ menu", "Keys, with the page's link focused", "What it does"], [
                ["**Move up**, **Move down**", "Alt+Shift+↑, Alt+Shift+↓", "Trades places with the page above or below"],
                ["**Move under “…”**", "Alt+Shift+→", "Puts it under the page above it"],
                ["**Move out one level**", "Alt+Shift+←", "Puts it right after the page it was under"],
                ["**Move to…**", "", "Picks any page of the space, or the top level"],
            ]),
            SHOT("pages-hierarchy-menu.png", "A page's ⋯ menu in the side panel with the moves and their keys"),
            UL([
                "While you drag, a page that can't take the one you hold turns red and says why: a published page can't go under a draft, nothing goes under a whiteboard, and a page can't go under itself.",
                "A page moved under a [locked page](page-locks.html) gets that lock, so fewer people may see or edit it. The Wiki asks before it moves the page.",
                "Pages locked so that you can't edit them stay where they are.",
                "A [mirror space](mirror-spaces.html) follows its source, so its pages can't be rearranged.",
            ]),

            H("Rearrange many pages at once"),
            P("**Space settings → Page hierarchy** shows the space's whole tree on one page, for everyone who can edit its pages. Nothing changes for others until you save, and all moves are saved together or not at all."),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Page hierarchy** under **Content** in the settings list.", "space-tabs.hierarchy"),
                ("Drag pages by their six dots, or use **⋯** next to a page. Tick several pages to move them together with **Move to…**.", "space-hierarchy.tree"),
                ("For a page far down the tree, type part of its title in **Find a page** and use its **⋯** menu.", "space-hierarchy.find"),
                ("Choose **Review** to see each page's old and new place, then **Save hierarchy**. **Discard** throws the moves away.", "space-hierarchy.save"),
            ], howto="rearrange-many-pages-at-once", task="Rearrange a space's whole page tree in Space settings and save all the moves together"),
            SHOT("pages-hierarchy-settings.png", "Space settings → Page hierarchy with two moved pages, marked Moved, and the bar with Review, Discard and Save hierarchy"),
            SHOT("pages-hierarchy-review.png", "Review the new hierarchy: each moved page with its old and new place, and a note where it gets a lock"),
            UL([
                "Moved pages are marked **Moved** with where they were.",
                "One save holds up to 200 moved pages. Save, then go on.",
                "If someone else moved pages meanwhile, nothing is saved: the page loads the new order and puts your moves on it where they still fit, for you to check and save again.",
            ]),
            TABLE(["Method", "Path", "Permission", "What it does"], [
                ["GET", "`/api/spaces/{key}/hierarchy`", "Edit pages", "The space's live pages you may see, without their text, in pages of up to 1,000 (`limit`, `cursor`)"],
                ["POST", "`/api/spaces/{key}/hierarchy`", "Edit pages", "Up to 200 `moves` of `{id, parentId, afterId or last, fromParentId}`, applied in order, all or none. A `parentId` of `null` is the top level. An error names the page it is about; `page_changed` when a page is no longer under `fromParentId`"],
            ]),
            P("Each page that gets a new parent raises `page.move`, which [policies](policies.html) can refuse; a new order alone raises nothing. See [Events](events.html#pages)."),

            H("Deleting and the trash"),
            P("**Delete** on a page moves it, and every page under it, to the space's trash. Deleted blog posts and whiteboards go there too. The **Trash** tab of the space's settings lists them, with how many pages each holds, when they were deleted and when they will be removed for good. Search it by title (a page deleted together with its parent is found too) and show only pages, blog posts or whiteboards."),
            SHOT("pages-trash.png", "Trash: deleted pages with Restore and Delete for good"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Open the **Trash** tab.", "space-tabs.trash"),
                ("Type part of the title in **Search the trash**, or pick what to show.", "space-trash.search"),
                ("Select **Restore** next to it. It goes back with the pages that were deleted with it.", "space-trash.restore"),
                "To remove a page at once instead, select **Delete for good** and confirm. This can't be undone.",
            ], howto="restore-a-page-from-the-trash", task="Restore a deleted page from a space's trash, or delete it for good"),
            UL([
                "Pages stay in the trash for 30 days, then they are removed for good.",
                "**Restore** puts a page back under its old parent, or at the top level if that parent is gone or no longer published. It fails if another page took its title meanwhile: rename that page first.",
                "**Delete for good** removes it at once. It needs the space's Admin role and can't be undone.",
                "Only people who can edit pages in the space see its trash.",
                "Comments, attachments, calendar events and whole spaces don't go to the trash: deleted on their own, they are gone for good. A page's comments and attachments come back when the page is restored.",
                "Ask Kee **Find the page I deleted about the roadmap**: it searches the trash of every space you can edit and offers to restore what it finds, for you to apply.",
            ]),
        ])),

    # ------------------------------------------------------------------
    ("page-locks", dict(
        label="Page locks", title="Page locks", icon="lock",
        desc="Keep a page and the pages under it to some people, or let only some people edit them, and manage the space's locked pages",
        keywords=["lock", "locked", "page lock", "restrict", "restricted", "private page", "hide page", "permissions", "can view", "can edit",
                  "unlock", "locked pages", "confidential", "salaries", "hr"],
        blocks=[
            H("Overview"),
            P("A **lock** on a page limits who sees it, or who changes it, without changing anyone's role in the space. "
              "It covers the page and every page under it, including pages added under it later. There are two kinds:"),
            TABLE(["Lock", "Who sees the pages", "Who edits them"], [
                ["**Only these people can see it**", "Only the people and groups on the lock", "Those on the lock as **Can edit**"],
                ["**Everyone can view, only these people can edit**", "Everyone who can read the space", "Those on the lock as **Can edit**"],
            ]),
            P("A lock only ever narrows what the space allows: someone on a lock as **Can edit** who is a viewer of the space still only reads. "
              "Nobody gets around a lock, super admins included: a super admin can remove a lock from the space's settings, but doesn't see the pages while it is there. "
              "Page locks are part of every licence."),

            H("Locking a page"),
            STEPS([
                ("Open the page as someone who may edit it and choose **⋯ → Lock page…**.", "page.more"),
                "Pick **Only these people can see it** or **Everyone can view, only these people can edit**.",
                "Search for people and groups by name, pick **Can view** or **Can edit**, and choose them from the list. You stay on the lock as **Can edit** yourself, so you can't lock yourself out.",
                "**Save lock**.",
            ], howto="lock-a-page", task="Restrict who can see or edit a page (lock a page)"),
            SHOT("page-locks-dialog.png", "Lock: who can see the page, and the people and groups on the lock"),
            UL([
                "People and groups of the space's organization can be put on a lock, up to 200 in all. Searching needs the right to see people's names.",
                "A group on a lock counts its members as they are now: someone who joins the group sees the pages at once.",
                "To change a lock, choose **Change lock** on the page's **Locked** badge (or **⋯ → Lock page…** again). **Remove lock** in the same dialog takes it off.",
            ]),

            H("What a locked page looks like"),
            P("A locked page carries a **Locked** badge in the bar at the top; a page under a locked page says **Locked by** and the page that carries the lock. "
              "Choose the badge to see what the lock does and whether you can edit; on the page that carries the lock it also lists who is on it. In the page tree, a lock icon marks the page that carries a lock."),
            SHOT("page-locks-badge.png", "A page under a lock: the Locked by badge, and lock marks in the page tree"),
            P("For someone not on an **Only these people can see it** lock, the pages aren't there at all: not in the page tree, search, labels, the calendar, analytics, alerts, page tree and recently updated blocks, includes, templates or exports. "
              "A link to one shows **You don't have access to this page**, as for a page that doesn't exist, where a signed-in person can ask for access: the people on the lock as **Can edit** answer. See [Access requests](access-requests.html)."),

            H("Locks inside locks"),
            P("A page under a locked page can have a lock of its own. Then a person needs both: they see the inner pages only if they see the outer ones and the inner lock lets them, and edit them only if they are **Can edit** on both. "
              "So a lock inside another can only narrow it further."),

            H("Moving and deleting locked pages"),
            UL([
                "A page moved under a locked page comes under its lock; a page moved out leaves it. A locked page keeps its own lock wherever it goes.",
                "Deleting a page needs edit rights under every lock in the pages that go with it. Restoring from the trash and deleting for good work the same way.",
                "Someone who doesn't see a locked page can't give another page its title: titles stay unique in a space.",
            ]),

            H("Locked pages in space settings"),
            P("**Space settings → Locked pages** lists the space's locks for its admins (and super admins): each locked page, its kind of lock, how many pages it covers and how many people and groups are on it, who locked it and when."),
            SHOT("page-locks-settings.png", "Space settings → Locked pages: the locks with who locked each page and Unlock"),
            UL([
                "Only locks on pages you see are listed by title. A lock nobody may edit any more (everyone on it as **Can edit** left) is listed as **A page you can't see** with **No editor left**, so an admin can still remove it.",
                "Other locks in the space are only counted under the list.",
                "**Unlock** removes a lock, with an optional note for the audit log. It never shows the admin the locked pages.",
            ]),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                "Open the **Locked pages** tab. Each lock shows its kind, how many pages it covers, how many are on it, and who locked it when.",
                "To remove a lock, select **Unlock** beside it, add a note for the audit log if you like, and confirm. The pages go back to what the space's roles allow.",
            ], howto="see-and-remove-locks-in-a-space", task="See a space's locked pages and remove a lock as a space admin"),

            H("Events, audit and API"),
            P("Locking raises `page.lock.create`, changing a lock `page.lock.update` and removing one `page.lock.delete` (with `from_settings` and the note when it was removed from the space's settings). "
              "They are blocking: [policies](policies.html) can refuse them, for example to keep certain spaces from having locked pages, and [automation](automation.html) can react to them. "
              "Each change is in the [audit log](logging-and-audit.html) (`wiki_pages:lock`, `wiki_pages:lock_update`, `wiki_pages:unlock`)."),
            TABLE(["Method", "Path", "Permission", "What it does"], [
                ["GET", "`/api/spaces/{key}/pages/{id}/lock`", "Read the page", "The page's own lock with who is on it, and the lock above it"],
                ["PUT", "`/api/spaces/{key}/pages/{id}/lock`", "Edit the page", "Lock the page, or change its lock (`mode` `view` or `edit`, `members`)"],
                ["DELETE", "`/api/spaces/{key}/pages/{id}/lock`", "Edit the page", "Remove the page's lock"],
                ["GET", "`/api/spaces/{key}/pages/{id}/lock/candidates`", "Edit the page, see people", "People and groups to put on the lock, by name (`q`)"],
                ["GET", "`/api/spaces/{key}/locks`", "`wiki_spaces:locks:manage` (space admins)", "The space's locked pages"],
                ["POST", "`/api/spaces/{key}/locks/{lock}/unlock`", "`wiki_spaces:locks:manage` (space admins)", "Remove a lock from the space's settings, with a `note`"],
            ]),
            NOTE("During an upgrade from a release without page locks, servers still on the previous release don't know about locks. Upgrade every server before locking pages."),
        ])),

    # ------------------------------------------------------------------
    ("access-requests", dict(
        label="Access requests", title="Access requests", icon="send",
        desc="Ask for access to a space or page you can't open, ask to edit one you can only read, and answer requests as a space admin or a lock's editor",
        keywords=["access request", "request access", "ask for access", "ask to edit", "no access", "you don't have access", "restricted page", "private space",
                  "join space", "approve", "deny", "withdraw", "permission", "let people ask for access", "access requests tab", "lock", "can view", "can edit"],
        blocks=[
            H("Overview"),
            P("When you open a link to a space or a page you can't see, the Wiki lets you ask for access instead of stopping you. "
              "When you can read a page but not change it, **Ask to edit** does the same for editing. "
              "The people who can give what you need are told, in the Wiki and by email, and the first of them to answer decides."),
            TABLE(["What stands in the way", "Who answers", "What approving gives"], [
                ["You can't read the space, or your role doesn't let you edit its pages", "The space's admins", "A role in the space (Viewer to read, Editor to edit; the admin may pick another)"],
                ["A [page lock](page-locks.html) keeps the page to some people", "The people on the lock as **Can edit** who can still edit the space", "A place on the lock as **Can view** or **Can edit**"],
                ["Both", "Both, each for their own part", "The page opens once every part is approved"],
            ]),
            P("Approving never lowers what someone has: if the person already has a higher role or level, it stays. "
              "Access requests are part of every licence (Standard) and need you to be signed in: visitors who aren't signed in see the usual page."),

            H("Ask for access to a page or a space"),
            P("A link to a page or space you can't open shows **You don't have access to this page** (or **this space**). "
              "The Wiki shows the same screen whether the page is restricted, has been deleted or never existed, so the screen itself tells nobody what is there."),
            SHOT("access-requests-request.png", "You don't have access to this page: View or View and edit, a message, and Request access"),
            STEPS([
                "Open the link to the page or space.",
                "Under **What do you need?**, pick **View** to read the page and the pages under it, or **View and edit** to change it too. For a whole space the choices are **Read** (see the space and read its pages) and **Read and edit** (also write and change pages).",
                "Under **Message**, say why you need it, if you like (up to 500 characters). The people who answer see it.",
                "Select **Request access**.",
            ], howto="request-access-to-a-page", task="Ask for access to a page or a space you can't open"),
            P("The screen then shows **Request sent**, with when you asked and your message. It stays that way each time you come back to the link, until someone answers."),
            SHOT("access-requests-sent.png", "Request sent: when you asked, the message, and Change message and Withdraw request"),
            UL([
                "**Change message** updates the message the approvers see. Asking again at the other level (view instead of edit, or the other way round) replaces your request with a new one.",
                "**Withdraw request** takes it back. Nobody is told.",
                "When someone answers, you get a notification and an email (see below), and the link opens the page.",
            ]),
            NOTE("If the page doesn't exist, or nobody could give it to you, the request looks sent all the same, and nobody is told. It closes by itself after 30 days."),

            H("Ask to edit"),
            P("On a page you can read but not edit, the **Edit** button in the bar at the top is **Ask to edit**. It opens a short form that says what editing needs and who is asked:"),
            UL([
                "**Editor role in** the space, when your role there only lets you read. The space's admins are asked; it says your role today.",
                "**Can edit on the page's lock**, when the page is locked. It names the people on the lock who are asked (up to five, then how many more).",
            ]),
            SHOT("access-requests-ask-to-edit.png", "Ask to edit: what editing needs, who is asked, a message and Send request"),
            STEPS([
                "Open the page and select **Ask to edit** in the bar at the top.",
                "Check what is needed and who is asked, and add a message if you like.",
                "Select **Send request**. The button then says **Edit access requested**; open it to see when you asked or to withdraw the request.",
            ], howto="ask-to-edit-a-page", task="Ask for permission to edit a page you can only read"),
            P("Blog posts are changed by their authors, so you can ask to read a post but not to edit it. Pages of [mirror spaces](mirror-spaces.html) and of archived spaces can't be edited in the Wiki, so there is no edit request for them either."),

            H("Limits"),
            TABLE(["Limit", "What happens"], [
                ["One open request per page or space", "Asking again changes the message of the open request (or replaces it, at the other level)."],
                ["20 new requests a day per person", "The 21st within 24 hours is refused: **You've made 20 access requests today. Try again tomorrow.**"],
                ["A day after a denial", "You can ask for the same page or space again 24 hours after your request for it was denied. Until then the screen says how many hours are left."],
                ["30 days without an answer", "The request closes by itself. You can ask again."],
                ["90 days after an answer", "Answered, withdrawn and closed requests are deleted."],
            ]),

            H("Who is asked"),
            UL([
                "**The space's admins**, for a role in the space: everyone with the space's Admin role, directly or through a group. If the space has no admin, the Wiki's super admins are asked.",
                "**The people on the lock as Can edit**, for a locked page: people and members of groups on the lock who can still edit pages in the space and aren't kept out by another lock above it. If nobody on the lock qualifies, super admins are asked instead.",
                "When both stand in the way, both are asked, each for their part. Each sees only their own part.",
                "You are never asked about your own request.",
            ]),
            P("A locked page's title goes only to people the lock lets see the page. Space admins and super admins who answer for a locked page see **a restricted page** instead of its title, in the notification, the email and the request."),

            H("Answer a request"),
            P("The notification **Access request** has **Review**, which opens the request; the email links to the same screen (it has no approve button of its own). The request shows who asked and when, their message, what they asked for, and the part you answer:"),
            UL([
                "For a role in the space: **Give … a role in …**, with the role they have today and a role to give. The role they asked for is picked; you can choose another.",
                "For a lock: **Add … to the lock as** **Can view** or **Can edit**, with what the lock covers.",
                "**Also needs** names the other parts, if any: the page opens once every part is approved.",
                "Under it, who else can answer. **The first answer counts**: once someone answers, the others see the answer instead of the buttons.",
            ]),
            SHOT("access-requests-review.png", "Access request: who asked and why, the page, Can view or Can edit, who else can answer, Deny and Approve"),
            STEPS([
                "Open the notification and select **Review**, or follow the link in the email.",
                "Check who asked, their message and what they asked for. Pick the role or the lock level to give.",
                ("Select **Approve**. Or select **Deny…**, add a reason if you like (the person sees it), and confirm.", "access-request.approve"),
            ], howto="answer-an-access-request", task="Approve or deny an access request from its notification or email"),
            UL([
                "Approving changes the role or the lock as if you had done it yourself in **Members** or the lock's dialog, with the same audit log entries and events.",
                "If the person already has what you are giving (someone else gave it, or they joined a group), approving changes nothing.",
                "Denying one part closes the whole request: the other parts are closed too, and the person is told.",
            ]),

            H("The Access requests tab"),
            P("Space admins also find the open requests for their space in **Space settings → Access requests**; the tab shows how many are waiting. Each row says who asked and when, whether they want to join the space or to edit its pages, the role they have today, their message, and the link they came from (**a restricted page** for a locked one), with a role to give, **Deny** and **Approve**."),
            SHOT("access-requests-settings.png", "Space settings → Access requests: the switch, and each open request with the role to give, Deny and Approve"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Access requests** under **People & access** in the settings list.", "space-tabs.access-requests"),
                ("Pick the role to give beside the request and select **Approve**. Or select **Deny** and add a reason if you like.", "space-access-requests.approve"),
            ], howto="answer-access-requests-in-space-settings", task="See and answer the open access requests of a space as a space admin"),
            UL([
                "The tab lists only the requests for a role in the space. A request that only waits on a page lock goes to the people on that lock, not here.",
                "The tab is there for people who manage the space's members (its admins).",
            ]),

            H("Let people ask for access"),
            P("The switch **Let people ask for access** at the top of the tab is on in every space unless an admin turns it off. Turning it on or off needs the right to change the space's settings."),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Access requests** under **People & access** in the settings list.", "space-tabs.access-requests"),
                "Turn **Let people ask for access** on or off. It applies at once.",
            ], howto="turn-access-requests-on-or-off", task="Let people ask for access to a space, or stop them"),
            UL([
                "Off, people who can read the space (an internal space, for example) see **This space doesn't take access requests** instead of the form, on its locked pages and in **Ask to edit**.",
                "Off, people who can't read the space still see the request form, so that it doesn't show the space exists; nobody is told and nothing can be given.",
                "Requests already open stay open and can still be answered.",
            ]),

            H("Notifications and emails"),
            TABLE(["When", "Who", "What they get"], [
                ["Someone asks", "Everyone who can answer a part", "A notification **Access request** with **Review** (and **Open the page** for those who may see it), and an email to the first 50 people for each part"],
                ["Every part is approved", "The person who asked", "**Access granted**: who gave them access, with **Open**"],
                ["A part is denied", "The person who asked", "**Access request denied**, with the reason if one was given and **Ask again**. It doesn't say who denied it"],
            ]),
            SHOT("access-requests-notification.png", "The requester's notifications: Access request denied with the reason and Ask again, and Access granted with Open"),
            UL([
                "Emails need email set up for the Wiki (see [Email](email.html)). Without it, everyone gets the notifications only.",
                "In the notifications page they are under the categories **Access requests to answer** and **Answers to your access requests**.",
                "Nothing is sent when a request is withdrawn or closes after 30 days.",
            ]),

            H("When a lock is removed"),
            P("Removing a page's lock settles the requests that waited on it: a request that waited only on that lock is granted, and the person is told; one that still needs a role in the space stays open for the space's admins. "
              "When a locked page is deleted for good, its lock goes with it: within a day, a request that waited only on that lock is granted if the page it asked for is still there (the person is told they can open it now), and closed otherwise."),

            H("Events, audit and API"),
            P("Asking raises `wiki.access_request.create` and each answer `wiki.access_request.decide`, with what was given and the request's status after it. "
              "[Policies](policies.html) can refuse an answer before it is applied, and [automation](automation.html) can react to both. "
              "The role or lock change an approval makes raises its own `access.grant` or `page.lock.update`, as when done by hand. "
              "A request for something that doesn't exist raises nothing. "
              "Answers are in the [audit log](logging-and-audit.html) (`wiki_access_requests:approve`, `wiki_access_requests:deny`), and turning the switch on or off is part of `space.update`."),
            TABLE(["Method", "Path", "Permission", "What it does"], [
                ["POST", "`/api/wiki/access-requests`", "Signed in", "Ask (`space`, optional `page`, `level` `view` or `edit`, `message`); answers `sent`, or `granted` when you already have it"],
                ["GET", "`/api/wiki/access-requests/mine`", "Signed in", "Your open request for a space and page (`space`, `page`)"],
                ["PATCH", "`/api/wiki/access-requests/{id}`", "The person who asked", "Change the message"],
                ["DELETE", "`/api/wiki/access-requests/{id}`", "The person who asked", "Withdraw the request"],
                ["GET", "`/api/wiki/access-requests/{id}`", "Answers a part", "The request, with the parts you answer"],
                ["POST", "`/api/wiki/access-requests/{id}/parts/{part}/approve`", "Answers the part", "Approve, with `role` (a space part) or `level` (a lock part)"],
                ["POST", "`/api/wiki/access-requests/{id}/parts/{part}/deny`", "Answers the part", "Deny, with an optional `reason`"],
                ["GET", "`/api/wiki/spaces/{key}/access-requests`", "`wiki_spaces:members:write` (space admins)", "The space's open requests for a role, newest first"],
                ["GET", "`/api/wiki/spaces/{key}/pages/{id}/edit-access`", "Read the page", "What an edit request for the page would need and who is asked"],
                ["PATCH", "`/api/spaces/{key}`", "`wiki_spaces:settings:write`", "Also sets `allowAccessRequests`"],
            ]),
            P("An [API token](api-tokens.html) answers only with the permissions it carries: it needs `wiki_spaces:members:write` for a space part and `wiki_spaces:pages:write` for a lock part. Access requests aren't offered to Kee or to outside AI apps."),
            NOTE("During an upgrade, upgrade every server before people start asking: a server still on the previous release shows the old \"not found\" screen."),
        ])),

    # ------------------------------------------------------------------
    ("automate-a-space", dict(
        label="Automate a space", title="Automate a space", icon="zap",
        desc="Build automations for your space on a canvas: what starts one, its steps and conditions, the run log, failed runs, versions, export and import",
        keywords=["automation", "automations", "automate", "builder", "canvas", "trigger", "when this happens", "if", "branches", "for each", "plugin steps", "from plugins",
                  "kee steps", "proofread", "classify", "summarise", "suggest labels", "style guide", "written with kee", "carry on without kee", "daily budget",
                  "smart values", "{{page.title}}", "template", "templates", "ready-made", "run from a page", "run on this page", "run log", "failed run", "retry", "run again", "history", "versions", "restore",
                  "export", "import", "csv", "loop", "webhook", "incoming request", "schedule", "run now"],
        blocks=[
            P("A space's admins can make the space do things on its own: *when a page is published under Policies, ask the policy owners to review it*, *every Monday, list the pages nobody changed in a year*, *when another system calls in, write a page*. "
              "Each automation is a trigger and the steps that follow it, built on a canvas in **Space settings → Automations**. Every run is kept in the **Run log**, with what each step did."),
            NOTE("Space automations need a **Pro** licence and must be on in **Settings → Space automations** (see [Space automations](space-automations.html)). The tabs are there for the space's admins, and not in mirror spaces."),

            H("The Automations tab"),
            P("The tab lists the space's automations: the switch that turns each on or off, its name, one sentence saying what it does (*When a page is published, request a review and add a comment.*), how its last run went and whose name it acts in. "
              "A row is marked **Paused**, **Last run failed**, **Plugin off** or **Kee is off** when it needs a look; point at the mark to see why. "
              "Filter by **All**, **On** or **Needs attention** (paused, or the last run failed), or search by name. The **⋯** of a row offers **Edit**, **Run now** (for an automation run by hand), **Runs**, **History**, **Duplicate**, **Export** and **Delete**."),
            SHOT("space-automations-list.png", "Space settings → Automations: each automation with its switch, the sentence saying what it does, last run and owner"),
            P("**New automation** opens a short menu: **Start blank**, four templates, and **Browse all templates**. The **⋯** beside it holds **Import** and **Export all**. A space with no automations yet shows **Start blank** and **Import** with the templates below them."),
            UL([
                "An automation acts as the person who saved it last. Saving someone else's automation makes it act as you.",
                "An automation stopped by the runaway brake (too many runs in an hour) shows why; check its trigger, then turn it on again.",
            ]),

            H("Build an automation"),
            P("**New automation** → **Start blank** opens the builder, which takes the whole width of the page: a canvas with the **When** card (the trigger) at the top, the steps below and **End** after the last, and the settings of the part you selected in a panel on the right, with **×** to close it (a sheet that slides up on a phone). "
              "Each step card says in a line what it does, such as *Asks Sam Okafor · due in 7 days*; an **If** shows its **Then** and **Else** steps side by side, one above the other on a narrow screen. The header holds the name, the **Build** and **History** tabs, the **Run log**, and **⋯** with **Settings** and **Run now**."),
            SHOT("automation-builder.png", "The builder: the When card, an If with Then and Else side by side, and the selected step's settings in the panel"),
            P("The **+** menu lists every step by kind, with a search box at the top: type part of a step's name to find it. An **If** checks values with **All checks pass** or **Any check passes**; **Switch to an expression** writes the condition as an expression instead, and **Switch to checks** goes back."),
            SHOT("automation-add-step.png", "The + menu with a search: typing label lists Add labels, Remove labels and Suggest labels"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Automations** under **Automation** in the settings list.", "space-tabs.automations"),
                ("Select **New automation**, then **Start blank**.", "space-automations.new"),
                ("Give it a name at the top.", "automation.name"),
                ("Select the trigger card, then pick what starts it under **When**, and narrow it under **Only when** if you like.", "automation.trigger-pick"),
                ("Select **+** under the trigger and pick a step, or a condition or loop. Fill in the step in the side panel.", "automation.add-step"),
                ("Turn it **On** if it should run once saved.", "automation.switch"),
                ("Select **Save**.", "automation.save"),
            ], howto="create-a-space-automation", task="Create an automation for a space (when something happens, do something)"),

            H("Start from a template"),
            P("**New automation** offers four templates at once; **Browse all templates** opens a gallery of ready-made automations, filtered by kind. Picking one opens the builder with everything filled in; the choices left to you (a page, a parent, an address) are outlined. Nothing runs until you save it and turn it on."),
            SHOT("automation-templates.png", "Space settings → Automations → Start from a template: the templates as cards, filtered by kind"),
            TABLE(["Template", "What it does"], [
                ["**Welcome new members**", "When someone joins the space, sends them a notification and an email with a link to the space"],
                ["**Weekly meeting notes**", "Every Monday at 9:00, creates a dated meeting notes page under the parent you pick and tells the space"],
                ["**Review-by reminders**", "When a page reaches its review-by date, tells its author and adds a comment"],
                ["**Flag stale pages**", "Every Sunday, labels pages nobody changed in a year *stale* and tells their authors"],
                ["**Policy sign-off**", "When a page labelled *policy* is published, asks the reviewers you pick to review it within 7 days"],
                ["**Share new blog posts**", "When a blog post is published, sends it to another system's address"],
                ["**Incident page from alerts**", "When an alerting system calls in with severity P1 or P2, creates an incident page and tells the people you pick"],
                ["**New runbook announced**", "When a page is created under the page you pick, tells the space's editors and admins"],
                ["**Access request nudge**", "When someone asks for access, emails the space's admins with a link to the requests"],
                ["**Release event → blog draft**", "When a *Release* event is added to a calendar, starts a draft blog post for it"],
                ["**Kee: proofread new pages**", "When someone publishes a page, Kee proofreads it and lists what it found in one comment"],
                ["**Kee: summary for watchers**", "When someone publishes a page, Kee summarises it and emails the summary to the page's watchers"],
                ["**Kee: suggest labels**", "When someone publishes a page, Kee suggests labels from the space's own in a comment"],
                ["**Kee: route feedback**", "When a form calls in, Kee sorts the message into bug, idea or question and creates a page under the parent you pick for each"],
            ]),
            P("Plugins can add templates of their own, shown among the others with the plugin's name on the card: with [Workbench](workbench-automations.html#templates) active there are eight more, from **Check required sections** to **Bulk relabel**."),
            UL([
                "Templates with Kee steps are offered with an **Enterprise** licence while Kee steps can run; on Pro they aren't listed.",
                "Super admins can hide templates for every space in **Settings → Space automations** (see [Space automations](space-automations.html#templates)).",
                "A template is only a start: change its trigger and steps like any automation before you save it.",
            ]),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Automations** under **Automation** in the settings list.", "space-tabs.automations"),
                ("Select **New automation**.", "space-automations.new"),
                ("Select **Browse all templates**.", "space-automations.templates"),
                ("Pick a template.", "automation-templates.card"),
                "Fill in the steps outlined on the canvas: select each and make the choice in the side panel.",
                ("Turn it **On** if it should run once saved.", "automation.switch"),
                ("Select **Save**.", "automation.save"),
            ], howto="start-an-automation-from-a-template", task="Start an automation from a ready-made template"),

            H("Run an automation on a page"),
            P("An automation that starts **when someone runs it** can be run on the page you are reading: the page's **⋯** menu has **Automations**, which lists the space's automations you may run. Pick one and it starts with that page; the run log shows how it went."),
            SHOT("page-run-automation.png", "A page's ⋯ menu with Automations open: the automations you may run on this page"),
            UL([
                "Only automations that are on and started by hand are listed, and only those the trigger's **Who can run it** lets you run (admins, editors or everyone who can see the space).",
                "Admins of the space also get **Manage automations**, which opens the Automations tab.",
            ]),
            STEPS([
                ("Open the page and select **⋯** in its top bar.", "page.more"),
                ("Select **Automations**, then the automation to run.", "page.automations"),
            ], howto="run-an-automation-on-a-page", task="Run an automation on the page I am reading"),
            H("Steps, conditions and loops"),
            TABLE(["Part", "What it does"], [
                ["**Step**", "One action: create, copy, move, archive a page, labels, reviews, a comment, a blog post, a calendar event, watchers, a notification or email, find pages, a web request, a line in the run log. See [what an automation can do](space-automations.html#what-an-automation-can-do)."],
                ["**If / else**", "Checks a value (*is*, *contains*, *is more than*, *is empty*…), all checks or any of them, or an expression; runs **Then** or **Else**."],
                ["**Branches**", "Up to several conditions in order; the first that passes runs its steps, **Otherwise** runs when none does."],
                ["**For each**", "Runs its steps once per item of a list, such as the pages **Find pages** found, up to 100."],
            ]),
            P("Text fields take **values** that are filled in when the step runs: type `{{` or select the braces beside a field, and pick one: the page's title, address or author, the space, who caused the event, what an earlier step returned (`{{steps.s1.count}}`), the item of a **For each**, the time. "
              "Up to 60 parts per automation, nested 4 deep."),
            UL([
                "A step's own changes never start the same automation again. When a step causes the event that starts it, a note above the canvas says so.",
                "**Run on changes other automations make** (in **Settings** of the builder) is off by default; when it is on, a chain stops after 5 automations.",
                "An automation started by an **incoming web request** gets its address and secret when you save it. The secret is shown once; **New secret** makes another.",
                "**Save** checks the automation first: a step that needs fixing is outlined on the canvas with what is wrong.",
            ]),
            P("To see where an automation fires, add steps one at a time and keep it off until it does what you want; **Run now** runs one that is started by hand."),

            H("Steps from plugins"),
            P("[Plugins](plugins.html#automation-steps) an administrator installed can add their own triggers, conditions and actions. Conditions and actions are listed under **From plugins** in the **+** menu, each with its plugin's icon, and a plugin's triggers are in the trigger list with the plugin's name beside them. A plugin's condition is a whole **If**: it can't be combined with other checks."),
            SHOT("automate-a-space-plugin-steps.png", "A plugin's action in the builder: its settings, the plugin's limits and the values later steps can use"),
            UL([
                "The panel shows which plugin a step comes from, the plugin's own description, and its limits: how long a call may take, how many calls a minute and a day it may make. Over a limit, the step fails with **plugin limit reached**.",
                "The settings are the ones the plugin declares; text fields take values like any other step. What a step returns is listed under the step, such as `{{steps.s2.id}}`; a plugin trigger's values are `{{payload.input.…}}`.",
                "An action that can raise one of its plugin's triggers says so. A trigger a step raises never starts the automation that ran it.",
                "While the plugin is off, automations that use its steps don't run, and the list says **Plugin … is off**. They start again when the plugin is back.",
            ]),

            H("Kee steps"),
            P("With an **Enterprise** licence, the **+** menu has a **Kee** group: steps that ask Kee to read a page or some text and act on what it finds. Kee reads only what the automation's owner can read, writes comments and labels directly, and never changes a page's text."),
            TABLE(["Step", "What it does", "Later steps can use"], [
                ["**Proofread page**", "Finds clear spelling, grammar and punctuation mistakes and posts them as comments: one per finding, or one listing them all", "`count`, `id`, `url`"],
                ["**Refine text**", "Applies an instruction (*make it shorter and friendlier*) to a text, usually a value from an earlier step", "`text`"],
                ["**Write a comment with Kee**", "Writes a comment from your prompt, using the page and up to four more pages of the space, citing them by number with links", "`id`, `url`, `text`"],
                ["**Summarise page**", "The page's summary in a language you choose; a summary already made for that version is reused", "`summary`"],
                ["**Suggest labels**", "Picks up to five of the labels the space carries that fit the page, and adds them or lists them in a comment", "`labels`"],
                ["**Check against the style guide**", "Checks the page against the [space's style guide](kee-writing-helpers.html) and posts the findings as comments", "`count`, `id`, `url`"],
                ["**Classify**", "Picks one of your categories for a text or a page, or none when nothing fits; follow it with an **If** or **Branches** on `{{steps.s1.category}}`", "`category`"],
            ]),
            UL([
                "Comments Kee writes are posted in the owner's name and marked **Written with Kee**.",
                "Each step needs **Kee steps of automations** on in **Settings → Kee → Features** (off until an administrator turns it on), Kee on in the space, and an owner who may use Kee. **Summarise page** and **Suggest labels** also need **Page summaries** and **Title and label suggestions** on.",
                "Each space has a **daily budget** of Kee requests for its automations, 50 by default, set in the space's **Space settings → Kee → Assistant**. A summary reused from earlier doesn't count, and neither does a request the model didn't answer.",
                "When Kee can't run (turned off, budget used up, no model), the builder and the list say why, and the step fails the run without retrying. Tick **Carry on without Kee** on a step to skip it instead: the run goes on, and the step returns `skipped` with the reason.",
                "On a Pro licence the Kee group isn't listed, and an automation with Kee steps can't be saved.",
            ]),
            SHOT("automate-a-space-kee-steps.png", "The builder with Proofread page selected: where the findings go, Carry on without Kee, and today's Kee requests"),
            STEPS([
                ("Select **Automations** in the settings list and open the automation.", "space-tabs.automations"),
                ("Select **+** where the step goes and pick a step under **Kee**.", "automation.add-step"),
                "Fill in the step in the side panel; tick **Carry on without Kee** if the run should go on when Kee can't run.",
                ("Select **Save**.", "automation.save"),
            ], howto="add-a-kee-step-to-an-automation", task="Let an automation proofread, summarise, classify or comment with Kee"),

            H("Find out what went wrong"),
            P("The **Run log** lists every run of the space's automations, newest first and grouped by day (**Today**, **Yesterday**, then the date), skipped runs too, with why: a step's error, a chain of automations stopped, an automation started by its own change. "
              "Each run says what started it: a schedule, an incoming web request, the person whose change caused it, or the automation itself. "
              "Filter by automation, result and dates, and **Clear filters** to see everything again; **Download CSV** gives the same list as a file. Select a run to see each step's outcome, and **Edit the automation** to open it in the builder."),
            SHOT("space-automation-runs.png", "Space settings → Run log: runs with their result and reason, one opened to its steps"),
            P("**Open on the canvas** shows the run on the automation as it was saved then: each step marked done, failed or not run. Select a step to see what went wrong, what it read and what it returned, item by item inside a **For each**."),
            SHOT("automation-run-failed.png", "A failed run on the canvas: the failed step outlined, what went wrong, Retry and Export run"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                ("Select **Run log** under **Automation** in the settings list.", "space-tabs.automation-runs"),
                ("Pick the automation, and **Failed** under the results.", "space-automation-runs.filters"),
                ("Select the run, then **Open on the canvas**.", "space-automation-runs.open"),
                "Select the step outlined in red to see what went wrong, and fix the cause: the step, or what it acts on.",
                ("Select **Retry from the failed step**, or **Run again with the same event**.", "automation-run.retry"),
            ], howto="check-a-failed-automation-run", task="Find out why an automation failed and run it again"),
            UL([
                "A step that keeps failing is tried again a few times on its own; after the last try the run is marked failed. **Retry** carries on from the step that failed; steps that were done aren't done twice. **Run again** starts a new run with the same event.",
                "**Export run** downloads the run (its steps, inputs and outputs) as a file, to share with whoever looks after the other system. Secrets are left out.",
                "Runs are kept for 90 days by default; super admins choose 30 to 365 days in **Settings → Space automations**.",
            ]),
            STEPS([
                ("Open the run on the canvas.", "space-automation-runs.open"),
                ("Select **Export run**.", "automation-run.export"),
            ], howto="export-an-automation-run", task="Download one automation run with its steps as a file"),

            H("Versions"),
            P("Each save keeps a version. The builder's **History** tab lists them with who saved each and when; select one to see it on the canvas, and **Restore** to save it again as the newest version. Restoring doesn't turn the automation on or off."),
            SHOT("automation-history.png", "History: saved versions, one shown on the canvas with Restore"),
            STEPS([
                ("Select **Automations** in the settings list and open the automation.", "space-tabs.automations"),
                ("Open the **History** tab in the header and select the version.", "automation.history"),
                "Select **Restore** and confirm.",
            ], howto="restore-an-automation-version", task="Go back to an earlier version of an automation"),
            P("Secrets and web request header values aren't kept in versions: a restored step keeps the values it has now, and a header that was removed since needs its value again."),

            H("Export and import"),
            P("**Export** in a row's **⋯** downloads one automation as a JSON file; **Export all**, in the **⋯** beside **New automation**, downloads every automation of the space. **Import** adds an automation from such a file, switched off, acting as you; a name the space already uses gets a number, like *Review new policies (2)*. "
              "Pages are matched by their place in the space: a page that isn't found is named so you can pick it again. An incoming request gets a new address and secret, and header values need entering again."),
            STEPS([
                ("Select **Automations** in the space's settings list.", "space-tabs.automations"),
                ("Select **⋯** beside **New automation**.", "space-automations.more"),
                ("Select **Import** and choose the file.", "space-automations.import"),
                "Open the imported automation, check its steps, and turn it on.",
            ], howto="import-a-space-automation", task="Copy an automation from a file into a space"),

            H("API"),
            TABLE(["Method", "Path", "What it does"], [
                ["GET", "`/api/spaces/{key}/automations/catalog`", "The triggers and steps on offer"],
                ["GET", "`/api/spaces/{key}/automations/runnable`", "The automations you may run by hand on a page of the space"],
                ["POST", "`/api/spaces/{key}/automations/{id}/run`", "Runs an automation started by hand, on a page (`{\"pageId\": …}`)"],
                ["GET", "`/api/spaces/{key}/automations/{id}/versions`", "Saved versions, newest first; `…/versions/{v}` one; `POST …/versions/{v}/restore` restores it"],
                ["GET", "`/api/spaces/{key}/automations/export`, `…/{id}/export`", "Every automation, or one, as a file"],
                ["POST", "`/api/spaces/{key}/automations/import`", "Adds an automation from a file, switched off"],
                ["GET", "`/api/spaces/{key}/automation-runs`", "Runs, newest first (`automation`, `status`, `from`, `to`, `cursor`); `.csv` as a file"],
                ["GET", "`/api/spaces/{key}/automation-runs/{run}`", "One run with each step's outcome"],
                ["POST", "`/api/spaces/{key}/automation-runs/{run}/retry`", "Retry from the failed step, or `{\"fresh\": true}` to run again"],
            ]),
            P("Every route needs `wiki_automations:manage` in the space. See [Space automations](space-automations.html) for the rest."),
        ])),

    ("editor", dict(
        label="The editor", title="The editor", icon="terminal",
        desc="Formatting, text colour and highlight, sections you can move, columns, copy and paste between pages, headings and heading numbers, lists, tables, images, the \"/\" menu, keyboard shortcuts and full screen",
        keywords=["editor", "edit", "format", "copy", "paste", "copy between pages", "cut", "bold", "heading", "numbered headings", "list", "checklist", "table", "image", "video", "link", "slash", "/", "shortcut", "keyboard", "full screen", "table of contents", "mention", "figure", "section", "move", "move up", "move down", "select section", "columns", "layout", "three columns", "colour", "color", "highlight", "date", "//", "due date"],
        blocks=[
            H("Overview"),
            P("Editors of a space open a page straight into the editor. Your changes are saved as you type (**All changes saved** at the top), and everyone editing the page sees them at once; see [Editing together](editing-together.html). Readers keep seeing the published version until someone chooses **Publish**; see [Drafts and publishing](drafts-and-publishing.html)."),
            SHOT("editor-workspace.png", "The editor: the toolbar, the page, and the side panel with status, reviews, plans and comments"),
            UL([
                "The top bar holds the breadcrumbs, the save state, who else is here, **Preview** (the draft as readers will see it) and **Publish**.",
                "The side panel holds the page's **Status**, [reviews](reviews.html), plans ([scheduled publishing and review-by dates](calendar.html)), versions, heading and figure numbers, comments, labels, the pages under this one, **Move** and **Delete**.",
                "If the connection drops, the editor says **Offline. Reconnecting…** and keeps your changes in the tab until it is back.",
            ]),

            H("The toolbar"),
            SHOT("editor-toolbar.png", "The formatting toolbar"),
            TABLE(["Group", "Tools"], [
                ["Text style", "**Text**, **Heading 1**, **Heading 2**, **Heading 3**, **Code block**"],
                ["History", "**Undo**, **Redo** (your own changes only, not other people's)"],
                ["Marks", "**Bold**, **Italic**, **Underline**, **Strikethrough**, **Code**, **Text colour**, **Highlight**"],
                ["Alignment", "**Align left**, **Center**, **Align right**, **Justify**"],
                ["Lists", "**Bulleted list**, **Numbered list**, **Checklist**, **Outdent**, **Indent**"],
                ["Blocks", "**Quote**, **Divider**"],
                ["Insert", "**Link**, **Insert image**, **Insert video**, **Insert table of contents**, **Insert table**, **Insert file**, **Insert attachments list**, **Insert gallery**, **Date**"],
                ["Layout", "**One column**, **Two columns**, **Three columns**, **Wide left**, **Wide right** for the section the cursor is in"],
                ["Other", "**Comment on selection**, **Full screen**"],
            ]),
            P("When a table, image, video or block is selected, its own settings appear in the toolbar (**Table**, **Image settings**, **Video settings**, **Block settings**). On a phone, the toolbar scrolls sideways."),

            H("The \"/\" menu"),
            P("Type **/** at the start of a line or after a space to insert any block. Keep typing to narrow the list, use **↑** and **↓** to move, **Enter** to insert and **Esc** to close it."),
            SHOT("editor-slash-menu.png", "The \"/\" menu, listing the blocks you can insert"),
            P("It lists text styles and lists, **Quote**, **Code block**, **Divider**, **Columns**, **Table**, **Spreadsheet table**, **Image**, **Video**, **Table of contents**, **Date**, and the blocks described in [Blocks and macros](macros.html): Mermaid diagrams, HTML blocks (when turned on), panels, expand, decision, status, anchor, excerpt, page properties, child pages, page tree, recently updated, include page, include excerpt, page properties report, a [whiteboard](whiteboards.html) (Enterprise), blocks from plugins, and the newer ones: **File**, **Attachments list** and **Gallery** ([Files and attachments](files-and-attachments.html)), **Slides** ([Slides](slides.html)), **Pages by label**, **Blog posts**, **Contributors** and **Change history** ([Lists of pages](lists-of-pages.html)), **Task report** ([Tasks](tasks.html)), **Link card** ([Link cards](link-cards.html)) and **Calendar** ([Calendars on a page](calendar-blocks.html))."),
            SHOT("editor-slash-new-blocks.png", "The \"/\" menu showing File, Attachments list, Gallery, Pages by label, Task report and Link card"),
            NOTE("While the Wiki is being upgraded, blocks that came with the new version appear in the menu only once every server runs it. See [Upgrades](upgrades.html#new-blocks-during-an-upgrade)."),

            H("Sections"),
            P("The editor treats a page as a stack of sections, so a whole piece can be moved or formatted at once. You don't make sections; the editor works them out from what you write, and nothing extra is saved with the page."),
            UL([
                "Each **heading** is a section.",
                "**Text that runs together** (paragraphs, lists and quotes with no empty line between them) is one section. An **empty line** splits it into two.",
                "Every other block is a section of its own: a panel or other macro, a table, an image, a video, a code block, a divider, a plugin's block, and a row of [columns](#columns).",
            ]),
            P("Rest the pointer on a section for a moment: it is tinted slightly and a handle appears at its right edge. Nothing shows while you type. The handle opens the section's menu."),
            SHOT("editor-section-menu.png", "A section's handle and its menu: Move up, Move down and Select section"),
            TABLE(["Action", "Does"], [
                ["**Move up**, **Move down**", "Trades places with the section above or below. Empty lines between sections stay where they are, and an empty line is added where two pieces of text would otherwise run together. **Alt+↑** and **Alt+↓** do the same for the section the cursor is in."],
                ["**Select section**", "Selects everything in the section, so the toolbar's formatting (bold, underline, text colour, highlight, alignment) applies to all of it. **Esc** lets go."],
            ]),
            P("A heading moves on its own; the text under it is a separate section. On a phone or tablet the handle shows for the section the cursor is in."),
            P("When Kee, the Wiki's AI, is on, the menu of a text or heading section also has Kee's actions: improve, shorten, lengthen, fix spelling and grammar, more with Kee, and write a section below. See [Writing with Kee](kee-editor.html)."),

            H("Text colour and highlight"),
            P("Select some text, or a whole section with **Select section**, and choose **Text colour** or **Highlight** in the toolbar. Each offers six colours that follow the reader's theme (light, dark or high contrast), so coloured text stays readable for everyone. **Remove text colour** and **Remove highlight** take it off again."),
            SHOT("editor-text-colour.png", "A selected section with the text colour choices open"),

            H("Columns"),
            P("**Layout** in the toolbar puts the section the cursor is in into a row of columns: **Two columns** or **Three columns** of equal width, **Wide left** (two thirds and one third) or **Wide right** (one third and two thirds). What you had written goes into the first column. **/columns** inserts a three-column row too."),
            SHOT("editor-layout-menu.png", "The Layout menu, and a three-column row holding text, a panel and a decision"),
            UL([
                "A column holds anything a page does: text, lists, images, tables, panels and other macros. A block stays inside the column it is in and is never wider than it.",
                "Switching between the layouts keeps what you wrote: going from three columns to two adds the third column's content to the second. **One column** turns the row back into ordinary blocks.",
                "The whole row is one section: its handle moves all the columns together.",
                "The dashed outlines around the columns show only while the pointer or the cursor is in the row. Readers never see them.",
                "On a phone, and on any screen narrower than a tablet, columns stack one under the other, first column first.",
                "Pages [imported from Confluence](import-and-export.html#import-from-confluence) keep their page layouts as rows of columns.",
            ]),
            SHOT("editor-columns-reading.png", "The same page as readers see it: three columns, and a highlighted paragraph"),
            NOTE("A row of columns can't be put inside another row, a table or a panel. Word and PDF exports print the columns one after the other."),

            H("Copy and paste between pages"),
            P("Copy a selection in one page's editor and paste it into another page's editor, in the same tab or in a second tab, and it comes across as it was: headings, text and its colours, rows of [columns](#columns), tables, panels and other macros, plugin blocks, images, videos, files, galleries and slide decks. Select some text, a whole section with **Select section**, or the whole page with **Ctrl+A** (**⌘A** on a Mac), copy or cut it, then paste in the other editor."),
            UL([
                "**Files come too.** Images, videos with their poster and subtitles, file cards, gallery images and slide decks are copied to the page you paste into, so they belong to that page from then on: deleting or replacing the original doesn't change them. They show at once and are copied in a moment; pasting the same content again in the same editor reuses the copies.",
                "**Between spaces.** You can paste into a page of any space where you can edit pages. Blocks that show other pages (child pages, includes, page lists, calendars, whiteboards) keep pointing at what they showed, so readers see them only if they can see that content.",
                "**What you can see.** Files are copied only if you can see them on the page you copied from. If you can only read that page, you get each file as its latest published version shows it, and a file that is only in its unpublished draft is left out. You can't paste into a page whose [lock](page-locks.html) doesn't let you edit it.",
                "**What you may add.** A slide deck is pasted only where you may add decks, and an [HTML block](macros.html) from another space only where you may add HTML blocks (it is saved again as a block of this space). Anything left out is counted in a message; a block whose file couldn't be copied is left out too.",
                "**Limits.** At most 100 files and 256 MB of them are copied in one paste, and the page's own limits apply (500 files and 1 GB).",
            ]),
            P("Pasting into the page you copied from copies nothing. **Undo** takes the whole paste back. Each copied file counts as an upload: it raises `page.attachment.create`, so a policy that refuses uploads in a space refuses these too, and it takes from your upload allowance."),
            NOTE("Content copied from a page you are reading (not editing), from another browser or from another application pastes as text and formatting, and the other page's images show as missing: open the page in the editor and copy from there."),

            H("Page width"),
            P("A page is as wide as its editors choose. The width menu at the end of the toolbar, beside **Figures**, offers **Narrow** (the width for reading text, and what every page has until you change it), **Medium** (room for tables and rows of columns, with a margin on both sides) and **Full width** (the whole screen, for wide tables, diagrams and dashboards)."),
            SHOT("editor-page-width.png", "The page width menu at the end of the editor toolbar"),
            UL([
                "The editor changes at once, so you write at the width people read.",
                "The width belongs to the page, like heading numbers: readers see the new width as soon as you pick it, without publishing, and they have no control of their own. Everyone who edits the page can change it.",
                "Narrow is a 680 px column and Medium up to 960 px; Full width uses the whole screen. The column is always centred.",
                "At Medium and Full width, running text, headings, lists and callouts stay about 760 px wide in the middle of the column so lines stay easy to read. Tables, pictures, code, expand panels and slides use the whole width.",
                "On a phone, and on any screen narrower than the chosen width, the page fills the screen whatever is chosen.",
                "A copy of a page starts narrow. Word and PDF exports use the paper's width.",
            ]),
            SHOT("page-width-full.png", "A published page at full width on a large screen"),

            H("Headings and heading numbers"),
            P("Use **Heading 1** to **Heading 3** to structure a page. Each heading gets an anchor from its words, so you can link to it with `#section-…` after the page's address, and a table of contents lists it."),
            P("**Heading numbers** in the side panel numbers a page's headings: **None**, **1, 1.1, 1.1.1** or **1., 1.1., a.**. Numbers are added when the page is shown; the text stays as you write it, so moving a section renumbers everything after it."),
            SHOT("editor-heading-numbers.png", "A page with numbered headings and a numbered table of contents"),
            P("**Insert table of contents** lists the page's headings where you put it. Its settings choose the **Headings to list** (top level only, two levels or three levels) and whether to **Number the entries**; when the page numbers its headings, the same numbers are used."),

            H("Lists and checklists"),
            P("**Bulleted list**, **Numbered list** and **Checklist** start a list; **Indent** and **Outdent** (or **Tab** and **Shift+Tab**) nest an item. Readers see checklist boxes as you left them. A checklist item is a task: **@** someone to assign it and **//** to give it a due date; see [Tasks and task reports](tasks.html)."),

            H("Dates"),
            P("Type **//** at the start of a line or after a space, or choose **/date**, **/time** or **Insert → Date and time**, to pick a date, a time or both from a calendar. Each reader sees it in their own language and time zone. Click a date to change it. In an open task, a date that has passed is shown as overdue. See [Dates and times](links-and-dates.html#dates-and-times)."),

            H("Links and mentions"),
            P("Paste the address of a page or a Planner item, or type **[[** and part of its title: the link shows the current title. See [Live links](links-and-dates.html). To link words of your own, select them and choose **Link**, then search for a page or give a web address (`https://…`), an email (`mailto:…`) or a path in the Wiki (`/spaces/…`). Type **@** and part of a name to mention someone; see [Profile and notifications](profile-and-notifications.html#mentions)."),

            H("Tables"),
            P("**Insert table** adds a table with a header row. With the cursor in it, the **Table** tools add a row below or a column after, delete rows, columns or the table, turn the header row on or off, and merge or split cells. For sums and other calculations use a **Spreadsheet table**; see [Blocks and macros](macros.html#spreadsheet-tables)."),
            P("A table fits the width of the page, on **Narrow** pages too. Long text wraps, a [live link](links-and-dates.html) or Planner item keeps its box and wraps its title inside it, and code wraps."),
            P("**Table width** in the Table tools says what happens to columns you drag. **Fit to page** (the default) keeps each column's share of the page's width. **Keep my column widths** draws them exactly as dragged, and a table wider than the page scrolls sideways. A spreadsheet table always keeps its widths."),
            SHOT("editor-table-width.png", "The Table width menu: Fit to page and Keep my column widths"),
            P("From eight columns, the text is a little smaller, except on **Full width** pages. When the columns still don't fit, the table scrolls sideways with its first column in place, and readers can choose **Open wide** to see it over the whole window."),
            SHOT("editor-table-wide.png", "A table with many columns: Open wide above it, the first column stays in place"),
            P("**Blocks in a cell** take the width of their column. Lists of Planner items and reports stack under one another, a database shows its first entries as a list, a calendar shows what is coming up, a form shows a button that opens it, and a dashboard shows its first figures. Diagrams are drawn smaller; **Open large** shows a diagram, dashboard, HTML block or plugin block over the whole window."),
            SHOT("editor-table-blocks.png", "A database, a calendar and a diagram in the cells of a table on a Narrow page"),
            P("On a phone, a table with four or more columns and a header row is drawn as one card for each row: the first cell is the card's title, and each other value stands beside its column's name. A table with merged cells or without a header row scrolls sideways instead."),
            SHOT("editor-table-phone.png", "A six-column table on a phone, a card for each row"),
            SHOT("editor-table-fits.png", "A table on a Narrow page: the titles of Planner items wrap inside their boxes"),

            H("Images and videos"),
            P("**Insert image**, or paste or drop an image onto the page. **Image settings** sets the **Alternative text** (describe the image for people who can't see it), a **Caption**, the **Width** (a quarter, half, three quarters or full width) and the **Position**. With **Figure numbers** turned on in the side panel, captioned images are numbered Figure 1, Figure 2… in reading order."),
            P("Images can be PNG, JPEG, GIF or WebP up to 20 MB. For videos and limits see [Images and videos](attachments-and-media.html) and [Blocks and macros](macros.html#video). Dropping a PDF or any other file that isn't an image adds a File block; see [Files and attachments](files-and-attachments.html)."),

            H("Full screen"),
            P("**Full screen** at the right end of the toolbar hides the sidebar and header so only the page and toolbar remain. **Leave full screen**, or **Esc**, brings them back."),

            H("Keyboard shortcuts"),
            P("Use **Ctrl** on Windows and Linux, **⌘** on a Mac."),
            TABLE(["Shortcut", "Does"], [
                ["Ctrl+B / Ctrl+I / Ctrl+U", "Bold / italic / underline"],
                ["Ctrl+Shift+S", "Strikethrough"],
                ["Ctrl+E", "Code"],
                ["Ctrl+K, with text selected", "Add or change a [link](selected-text.html#add-or-change-a-link)"],
                ["Ctrl+Alt+1, 2, 3", "Heading 1, 2, 3"],
                ["Ctrl+Alt+0", "Text"],
                ["Ctrl+Shift+8 / Ctrl+Shift+7 / Ctrl+Shift+9", "Bulleted list / numbered list / checklist"],
                ["Ctrl+Shift+B", "Quote"],
                ["Ctrl+Z / Ctrl+Shift+Z or Ctrl+Y", "Undo / redo your own changes"],
                ["Alt+↑ / Alt+↓", "Move the section the cursor is in up / down"],
                ["Shift+Enter", "Line break inside a paragraph"],
                ["/", "The \"/\" menu"],
                ["//", "Insert a date or time"],
                ["[[", "Find a page or work item to link to"],
                ["@", "Mention someone"],
                ["Ctrl+K, with nothing selected", "Search"],
                ["Esc", "Close a menu, let go of a selected section, leave full screen"],
            ]),
            P("Markdown-style typing works too: `# ` to `### ` at the start of a line make headings, `- ` or `* ` a bulleted list, `1. ` a numbered list, `[ ] ` a checklist item, `> ` a quote, three backticks a code block (three backticks and a language, such as ```` ```js ````, a code block in that language) and `---` a divider. `**bold**`, `*italic*` and `` `code` `` format the text as you type."),
        ])),

    # ------------------------------------------------------------------
    ("macros", dict(
        label="Blocks and macros", title="Blocks and macros", icon="sliders",
        desc="Panels, expands, decisions, status, anchors, excerpts and includes, page properties, child pages, page trees, recently updated, video, spreadsheet tables, Mermaid diagrams, HTML blocks, plugin blocks, and where to find files, lists of pages, tasks and link cards",
        keywords=["macro", "macros", "block", "panel", "info", "warning", "tip", "expand", "decision", "excerpt", "include", "page properties", "properties report", "status", "lozenge", "anchor", "child pages", "page tree", "recently updated", "video", "spreadsheet", "formula", "sum", "mermaid", "diagram", "flowchart", "sequence diagram", "html", "html block", "iframe", "embed", "plugin block", "file", "gallery", "attachments", "pages by label", "task report", "link card"],
        blocks=[
            H("Overview"),
            P("Besides text, a page can hold blocks: boxes that stand out, blocks that show other pages, videos, spreadsheet tables and blocks from plugins. Insert any of them from the **\"/\"** menu in the [editor](editor.html). To change one later, select it and choose **Block settings** in the toolbar. Pages imported from Confluence get these blocks for the macros they used; see [Import and export](import-and-export.html)."),
            P("Some blocks have pages of their own:"),
            TABLE(["Blocks", "Page"], [
                ["**File**, **Attachments list**, **Gallery**", "[Files and attachments](files-and-attachments.html)"],
                ["**Slides**", "[Slides](slides.html)"],
                ["**Pages by label**, **Blog posts**, **Contributors**, **Change history**", "[Lists of pages and page information](lists-of-pages.html)"],
                ["**Task report**, and dates in tasks", "[Tasks and task reports](tasks.html)"],
                ["**Link card**", "[Link cards and link previews](link-cards.html)"],
                ["**Calendar**", "[Calendars on a page](calendar-blocks.html)"],
                ["**Database**, **Value from a database**", "[A database on a page](databases.html#show-a-database-on-a-page)"],
            ]),

            H("Boxes: panels, expand, decision"),
            SHOT("macros-boxes.png", "An info panel, a note panel, a code block, a closed expand, a decision, an open question and a tip"),
            TABLE(["Block", "What it does", "Example"], [
                ["**Info panel** / **Warning panel**", "A coloured box around text. Its **Type** can be **Info**, **Note**, **Warning**, **Tip** or **Success**, with an optional **Title**.", "A **Before you start** info panel at the top of a runbook."],
                ["**Expand**", "A section readers click to open. Its title defaults to **Show more**; **Open by default** shows it open.", "**What the verify step checks**, with details most readers skip."],
                ["**Decision**", "Records a **Decision** or an **Open question**, each with its own colour.", "**Decision**: we fail over to the standby region rather than restoring from backup."],
            ]),
            P("**Remove box, keep content** in a box's settings takes the box away and leaves its text on the page."),

            H("Status"),
            P("A small coloured label inside a line of text. Enter its **Text** and pick a **Colour**: grey, blue, green, yellow, red or purple. Example: `APPROVED` in green next to **Current state**."),

            H("Anchor"),
            P("An invisible mark you can link to. Give it a **Name** (letters, digits, - and _, up to 64); link to it by adding `#` and the name to the page's address. Headings have anchors of their own already."),

            H("Code block"),
            P("Code in a fixed-width font, coloured by its language as you type and for readers: keywords, strings, numbers, comments, names and punctuation each in their own colour, in every theme. Its header names the file, the language and whether lines are numbered; its settings (**Block settings** in the toolbar) add a **File name** and **Line numbers**. Example: `failover.sh` with four numbered lines."),
            UL([
                "**Language**: select the language in the block's header to change it. **Detect automatically** (the default) colours the code as the language it looks like; or pick one of about 40 (Bash, C, C#, C++, CSS, Go, HTML / XML, Java, JavaScript, JSON, Kotlin, Markdown, PHP, Python, Ruby, Rust, SQL, Swift, TypeScript, YAML and more). The block's caption names the language when it has no file name.",
                "Typing three backticks and a language name starts a code block in that language, for example ```` ```python ````.",
                "Very long code (over 200,000 characters) is shown without colours. A block in a language that isn't in the list, for example from an import, keeps it and shows its code uncoloured.",
                "Word, PDF and Markdown downloads show code without colours.",
            ]),
            SHOT("macros-code-highlight.png", "A Python code block coloured by its language, with numbered lines: keywords, strings, numbers and names each in their own colour, the language named in its caption"),
            SHOT("editor-code-language.png", "The same block in the editor: its header shows the language as a picker, Python, next to Line numbers"),

            H("Excerpt and Include excerpt"),
            P("An **Excerpt** marks part of a page so other pages can show it. Give it an optional **Name** when a page has more than one. **Hide on this page** shows it only where it is included."),
            P("**Include excerpt** shows another page's excerpt: paste the page's **Page link** from the address bar and, if needed, the **Excerpt name**. It shows **Excerpt from <page>** and always shows the current published text. Example: the overview of a team's area quotes the first lines of its failover runbook."),
            NOTE("A hidden excerpt isn't private: it still shows where other pages include it, and in search and page history."),

            H("Include page"),
            P("Shows the whole published content of another page, by its **Page link**. A page can't include itself, and blocks that show other pages aren't shown inside an included page."),

            H("Page properties and Page properties report"),
            P("**Page properties** holds a two-column table of facts about the page (owner, tier, on-call). Give it an optional **Name** when a page has more than one."),
            P("**Page properties report** gathers those tables into one: for each published page in the space with a given **Label**, one row, with a column per property. Example: a **Services** report on the team's overview lists every page labelled `service` with its **Owner**, **Tier** and **On call**. A report shows up to 12 columns."),

            H("Child pages, Page tree, Recently updated"),
            SHOT("macros-other-pages.png", "Child pages two levels deep, an included excerpt, a page properties report and a recently updated list"),
            TABLE(["Block", "Shows", "Settings"], [
                ["**Child pages**", "The pages under this one", "**Levels**: 1 to 3 (default 1)"],
                ["**Page tree**", "The space's page tree", "**Levels** (default 2)"],
                ["**Recently updated**", "The space's most recently changed pages, with when", "**Pages to list**: 5, 10 or 20 (default 10)"],
            ]),
            P("These blocks show each reader only the pages they can see: what you see in the editor may be more than a reader sees. **Preview** the page to check it. **Not every page is listed** appears when a list is cut short."),

            H("Video"),
            P("**Video** adds a video from a file or a video site."),
            UL([
                "**Upload a file**: MP4 or WebM, up to 200 MB. A poster frame is taken from it. Add **Subtitles** as a WebVTT (.vtt) file up to 512 KB, with its **Language** (such as `en` or `pt-BR`).",
                "**Link from a video site**: paste the link. Only sites your administrator allows can be used (YouTube and Vimeo, or your organization's own video platform), set in Settings → Security → Video sites. If a site is taken off the list later, its videos stop playing.",
                "Both take a **Caption** and a **Start at** time (m:ss).",
            ]),
            SHOT("macros-video.png", "An uploaded video with its poster frame and caption"),

            H("Spreadsheet tables"),
            P("A **Spreadsheet table** is a table whose cells can hold formulas. Select a cell and type a value, or a formula starting with `=`, such as `=SUM(B2:B4)`, in the bar above the table. The bar also sets the cell's **Number format** (as typed, number, currency, percent or date), its **Decimal places** and, for currencies, the **Currency code**."),
            SHOT("macros-spreadsheet.png", "A spreadsheet table: amounts in euros with a total worked out by a formula"),
            UL([
                "References are A1-style within the same table: A1 is the first row's first cell. Another table can't be referenced.",
                "Values are worked out in the editor as you type and saved with the page, so readers see them at once. Hover over a cell to see its formula.",
                "Readers can sort a column and **Filter rows** for themselves, when the first row is headers and there are no merged cells.",
                "Numbers and dates show in each reader's language.",
                "Errors show in the cell: `#DIV/0!`, `#VALUE!`, `#REF!`, `#NAME?` (a function that isn't available), `#CIRCULAR!` (a formula that reads itself) or `#CALC!` (too slow to work out).",
            ]),
            P("Functions you can use:"),
            TABLE(["Kind", "Functions"], [
                ["Sums and counts", "SUM, AVERAGE, COUNT, COUNTA, COUNTBLANK, MIN, MAX, MEDIAN, PRODUCT, SUMIF, COUNTIF, AVERAGEIF"],
                ["Numbers", "ROUND, ROUNDUP, ROUNDDOWN, ABS, INT, MOD, POWER, SQRT, CEILING, FLOOR"],
                ["Logic", "IF, IFERROR, AND, OR, NOT, TRUE, FALSE, ISBLANK, ISNUMBER, ISTEXT, ISERROR"],
                ["Lookup", "VLOOKUP, HLOOKUP, INDEX"],
                ["Text", "CONCAT, CONCATENATE, LEN, LEFT, RIGHT, MID, UPPER, LOWER, TRIM, TEXT, T"],
                ["Dates", "TODAY, DATE, DATEDIF, YEAR, MONTH, DAY, DAYS"],
            ]),
            NOTE("A table holds at most 2,000 formulas."),

            H("Mermaid diagrams"),
            P("**Mermaid diagram** draws a diagram from text written in [Mermaid](https://mermaid.js.org/) syntax: flowcharts, sequence diagrams, class and state diagrams, Gantt charts, pie charts and more. Anyone who edits the page can add one from the \"/\" menu (type `diagram`, `flowchart` or `sequence`). It starts with a small flowchart to change."),
            SHOT("macros-mermaid-editor.png", "A Mermaid diagram in the editor: its text above, the drawing below"),
            UL([
                "Write the diagram's text in the block; the drawing under it follows as you type. Everyone editing the page edits the same text, as in a code block.",
                "If the text has a mistake, the block says which line when it can, and keeps showing the last drawing that worked until it is fixed.",
                "Add a **Caption** in the field at the top of the block; readers see it under the drawing.",
                "Diagrams are drawn in the reader's theme, light or dark, and redrawn when they switch. Lines that set colours (`style`, `classDef`, `linkStyle`) and `%%{init}%%` settings are ignored, so every diagram stays readable in every theme.",
                "A diagram wider than the page scrolls sideways rather than shrinking its labels until they can't be read.",
                "Word, PDF and Markdown downloads show the diagram's text as a code block.",
            ]),
            SHOT("macros-mermaid-error.png", "A mistake on line 11: the block names the line and dims the last drawing that worked"),
            P("A page holds up to 50 diagrams, each up to 20,000 characters."),

            H("HTML blocks"),
            P("An **HTML block** runs your own HTML, CSS and JavaScript on a page, such as a status widget that reads your build server. Each block runs in a sandbox: it can't read the Wiki, its cookies or the page around it, and it can reach only the sites your administrator lists."),
            SHOT("macros-html-block.png", "A page with a Mermaid diagram and an HTML block showing a live release train"),
            P("HTML blocks are off until an administrator turns them on:"),
            STEPS([
                "Open the setting|Go to **Settings → Security → HTML blocks and allowed sites** (needs `settings:write`).",
                "Turn them on|Tick **Allow HTML blocks**.",
                "Choose who adds them|**Space admins** (in the spaces they manage; recommended) or **Installation admins only** (space admins can then only move or remove blocks).",
                "List the sites|Under **Allowed sites**, add each host name blocks may load from or call, such as `status.example.com`, and leave **HTML blocks** ticked. HTTPS only; up to 50 sites in all; `*.example.com` allows any subdomain. Everything else is blocked, including the Wiki itself. A site ticked only for **Automations** is for [space automations](space-automations.html#sites-automations-may-call) and blocks can't reach it.",
                "Save|Use the page's **Save** bar.",
            ]),
            SHOT("settings-html-blocks.png", "Settings → Security → HTML blocks and allowed sites: on, space admins add them, sites ticked per use"),
            P("To add a block, type `/html` in the editor (the item shows only to people who may add blocks), paste the HTML, and press **Run preview**: the block runs exactly as readers will see it, and any call to a site that isn't allowed is listed under the preview. Set a **Height** in pixels (60 to 1,200), or leave it empty to fit the content. **Save block** puts it on the page."),
            SHOT("macros-html-dialog.png", "Adding an HTML block: the preview runs, and a call to a site that isn't allowed is listed as blocked"),
            UL([
                "Style the block with the theme's colours, such as `var(--dx-color-text)`, `var(--dx-color-border)` and `var(--dx-color-surface)`: they follow the reader's light or dark theme.",
                "Anyone who edits the page can move or remove a block; only people allowed to add blocks can change what it shows (the pencil on the block). Every save is a new block, so an older version of the page keeps showing the HTML it had.",
                "Readers see **HTML block · sandboxed** under it; people who edit the page also see the sites it may reach.",
                "Turning the setting off hides every HTML block at once, and taking a site off the list stops it in every block. Visitors who aren't signed in see blocks only on public spaces.",
                "A page holds up to 20 HTML blocks, each up to 64 KB. Word and PDF downloads show a note in their place: open the page in the Wiki to see it.",
                "Saving a block raises the `html_block.create` event and changing the setting `html_block_settings.update`, so a [policy](policies.html) can, for example, refuse HTML that loads scripts. See [Events](events.html).",
            ]),
            WARN("The sandbox protects the Wiki and its readers, but a block's JavaScript can still send anything it shows or a reader types to the sites you list. Only list sites you trust."),

            H("Write an HTML block with Kee"),
            P("While Kee is on in the editor, the HTML block dialog has a **Write with Kee** box: say what the block should show or do, and Kee writes the code into the box below. Once there is code, the box becomes **Change with Kee**: say what to change, and Kee rewrites the code you have. Nothing is saved until you press **Run preview** and **Save block** yourself, as for code you wrote."),
            SHOT("macros-html-kee.png", "The HTML block dialog with Write with Kee: the code it wrote, ready to preview"),
            STEPS([
                "Open the dialog|Type `/html` in the editor, or select the pencil on an HTML block.",
                ("Ask Kee|Under **Write with Kee**, say what the block should do, such as a countdown to the launch date, and select **Write code**.", "page-edit.html-kee"),
                "Check it|Read the code, then **Run preview** to see it as readers will.",
                "Save|Select **Save block**.",
            ], howto="write-an-html-block-with-kee", task="Write or change an HTML block's code with Kee"),
            UL([
                "Kee sees only what you type and the code in the box: not the page, other pages or the space.",
                "If the code calls a site that isn't allowed, a warning names it: the block can't reach it until an administrator adds it to the allowed sites.",
                "Only people who may add HTML blocks get the dialog. Kee can't add or change a block by itself, from Ask Kee or from any app.",
            ]),

            H("Plugin blocks"),
            P("[Plugins](plugins.html) can add their own blocks, such as a poll, a chart or a progress bar. While such a plugin is active, its blocks are listed in the **Insert** menu and the \"/\" menu, grouped under the plugin, each with a line on what it is for. The Wiki comes with one such plugin, the [Macro toolkit](macro-toolkit.html), with twelve blocks."),
            SHOT("macros-plugin-block.png", "A plugin block on a page: a progress bar from a sample plugin"),
            UL([
                "**Settings:** select **Settings** in the block's header to open its settings in the side panel's **Block** tab. The Wiki draws them from what the plugin declares: text, lists you can reorder, switches, choices, colours, dates and time zones, and files of the page. Changes show in the block at once and are undone with the rest of your edits.",
                "**Edit dialog:** a block can also have a larger editor of its own, such as a chart's data or a Markdown source, opened from its header (**Edit data**, **Edit source**). Its changes reach the block when you select **Save**; **Cancel** asks before dropping them.",
                "**Actions:** some blocks have buttons in their settings, such as **Download results** or **Clear all votes**; the Wiki asks before one that can't be undone.",
                "**Data of its own:** a block can keep what readers do with it, such as votes or laps. It belongs to the block on the published page: editing the page or moving it keeps it, while a copy of the page or a copied and pasted block starts empty. A block added in the editor takes part once the page is published.",
                "If the plugin is turned off or removed, the block is switched off by an administrator, or the licence is below Pro (plugins need Pro), readers see the block's short text description instead, and the block is kept on the page.",
                "Visitors who aren't signed in, and pages that include another page, see the text too.",
                "A page can hold up to 50 plugin blocks; the first 20 are drawn, the rest show their text.",
            ]),
            SHOT("editor-block-settings.png", "A Poll block selected in the editor, with its settings in the side panel's Block tab"),
            P("A macro from another wiki that an import couldn't convert shows as **Imported macro**, with **What it held**. You can leave it or replace it with a block."),
        ])),
]
