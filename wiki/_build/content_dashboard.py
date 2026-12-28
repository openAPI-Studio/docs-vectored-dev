"""User guide: the dashboard and the Reviews page."""
from engine import H, NOTE, P, SHOT, STEPS, TABLE, UL

DASHBOARD = [
    ("dashboard", dict(
        label="Your dashboard", title="Your Dashboard", icon="grid",
        desc="What waits for you, what people did, and the cards you can add, move and remove",
        keywords=["dashboard", "home", "activity", "activity feed", "news", "what changed", "waiting for my review", "my reviews", "my tasks",
                  "to do", "overdue", "cards", "widgets", "customise", "customize", "announcement", "popular", "recent", "last visit"],
        blocks=[
            H("Overview"),
            P("**Dashboard** in the sidebar gathers what waits for you and what happened in the spaces you can read. You start with a set of cards and can change it. Everyone sees only what they are allowed to open, so two people with the same cards see different things."),
            SHOT("dashboard-overview.png", "The dashboard: pages to pick up, the activity, reviews and tasks waiting, coming events and the most read pages"),
            P("The line under your name says how many reviews are overdue and how many things changed since you were last here. A visit ends when you have been away for 30 minutes."),

            H("What waits for you"),
            UL([
                "**Waiting for my review**: drafts people asked you to review and pages you check again by a date, the most overdue first. **See all reviews** opens [the full list](#all-your-reviews).",
                "**My tasks**: open [tasks](tasks.html) with your name, from every page, soonest due first. Tick one and it is ticked on its page: the page gets a new version. If the page has other changes that aren't published, your tick waits in its draft with them, and a message says so.",
                "**Pick up where you left off**: your drafts, pages with changes you haven't published, whiteboards you edited and pages you read, from the last 30 days.",
            ]),

            H("Activity"),
            P("**Activity** lists what people did in the last 90 days, newest first: pages published and changed, comments, questions, blog posts, files and new spaces. A blue line marks when you were last here."),
            STEPS([
                "Choose **Dashboard** in the left menu.",
                ("Choose whose activity to see: **Following**, **My spaces** or **Everyone**.", "dashboard.activity-scope"),
                "Choose **Pages**, **Comments**, **Questions**, **Blogs**, **Files** or **Spaces** to see one kind only.",
                "Choose **See what changed** on a changed page to compare it with the version before.",
            ], howto="see-what-people-did", task="See what people did in the wiki since your last visit"),
            TABLE(["Choice", "What it shows"], [
                ["**Following**", "Pages you watch, blogs and questions you follow, comment threads you took part in and spaces you starred. Your own changes are left out."],
                ["**My spaces**", "Spaces you are a member of or starred"],
                ["**Everyone**", "Every space you can read"],
            ]),
            P("Reply to a comment, or mark it as resolved, without leaving the dashboard. When three or more pages of a space change one after the other on a day, they are one line that names the pages. Versions marked as minor, imported pages and mirrored repositories are left out."),

            H("What changed, summed up"),
            P("After you have been away for at least 12 hours and five or more things changed, [Kee](kee.html) offers to sum it up. Choose **Sum it up** and Kee writes a few lines, each with links to the pages it is about. Only changes you can read are used, and nothing from spaces that turned Kee off. Close it and it stays away until your next visit."),
            SHOT("dashboard-news.png", "Kee's summary of what changed since the last visit, with links to the pages"),

            H("Choose your cards"),
            STEPS([
                ("On your dashboard, choose **Customise**.", "dashboard.customise"),
                "Drag a card by its handle to where you want it, or use its menu to move, change or remove it.",
                ("Under **Add to your dashboard**, choose **Add** beside a card. On a small screen, choose **Add cards** first.", "dashboard.cards"),
                ("Choose **Done** to save. **Cancel** leaves everything as it was.", "dashboard.done"),
            ], howto="arrange-your-dashboard", task="Add, move or remove cards on your dashboard"),
            SHOT("dashboard-customise.png", "Customising: the cards with a dashed frame, and the list of cards to add beside them"),
            P("Nobody else sees your layout. **Reset** goes back to the dashboard everyone starts with."),
            TABLE(["Card", "What it shows", "Needs"], [
                ["**Waiting for my review**", "Drafts to review and pages to check", "—"],
                ["**Pick up where you left off**", "Your drafts and recent pages", "—"],
                ["**My tasks**", "Open tasks with your name", "—"],
                ["**Starred spaces**", "The spaces you starred", "—"],
                ["**Your pages this week**", "How many people read the pages you made, day by day", "Pro"],
                ["**Access requests**", "People waiting for you to let them into a space. See [Access requests](access-requests.html)", "—"],
                ["**Activity**", "What people did", "—"],
                ["**Since you were last here**", "Kee's summary of what changed", "Kee"],
                ["**Coming up**", "The next events in [your calendar](my-calendar.html), two weeks ahead", "—"],
                ["**Latest blog posts**", "Posts from the [blogs](blogs.html) you follow", "—"],
                ["**Popular this week**", "The pages most people read", "Pro"],
                ["**Announcement**", "A message from your administrators", "—"],
                ["**Questions without an answer**", "Open questions in [Q&A](qna.html)", "Read Q&A"],
                ["**Searches that found nothing**", "What people looked for in the last 30 days without a result, with **Write it** to start the page", "Manage settings"],
                ["**Pages that need care**", "Your pages with broken links or no change in six months, and drafts left lying", "—"],
                ["**Worth another look**", "A good older page you haven't read lately. The arrows show another.", "—"],
                ["**Agile Planner**", "Your open work items, or a search of your own. See [Work items from Agile Planner](agile-planner.html)", "A linked Agile Planner"],
                ["**A database**", "A view of a [database](databases.html), such as a board of your team's work, to read and change", "—"],
                ["**Any page**", "A page of your choice, such as a notice for your team", "—"],
                ["**Plugins**", "What your installed [plugins](plugins.html) offer for the dashboard", "—"],
            ]),
            P("Cards you can't use, because of the licence, a permission or a switch, aren't in the list. **Any page**, **A database** and **Agile Planner** can be there up to six times, each showing something else. A dashboard holds up to 40 cards."),

            H("All your reviews"),
            P("The **Reviews** page lists every draft waiting for your answer and every page you check again by a date, from all spaces, grouped into **Overdue**, **This week**, **Later** and **No date**. **I asked for** has the reviews you wait for, and **Done** what you finished."),
            STEPS([
                ("On your dashboard, choose **See all reviews** under **Waiting for my review**.", "dashboard.reviews"),
                "Choose a kind or a space to narrow the list.",
                "Choose **Review changes** on a draft to read it and answer. See [Answer a request](reviews.html#answer-a-request).",
                ("On a page to check, choose **Still right** if nothing needs to change, or **Edit** if something does.", "reviews.still-right"),
            ], howto="see-everything-waiting-for-your-review", task="See all pages and drafts waiting for your review"),
            SHOT("dashboard-reviews.png", "The Reviews page: overdue, this week and later, with Still right, Edit and Review changes"),
            P("[Pages to check](reviews.html#still-right) also explains how to hand a page over to someone else."),

            H("On a phone"),
            P("Cards are one below the other, with three counts at the top: reviews, tasks and what is new. **Customise** is the button beside your name; use a card's menu to move it."),
            SHOT("dashboard-phone.png", "The dashboard on a phone, with the counts at the top"),

            H("In a new wiki"),
            P("While there is no space you can open, the dashboard shows how to begin: make a space, import one and invite people, as far as you may do each."),
            SHOT("dashboard-first-day.png", "The dashboard of an empty wiki: make a space, import one, invite people"),

            H("For administrators"),
            P("With the permission to manage settings (`settings:write`) you can do two more things while customising:"),
            UL([
                "**Make it the default for everyone** gives your layout to everyone who hasn't arranged their own, and to new people. Cards a person can't use are left out for them.",
                "The settings of the **Announcement** card hold a message for everyone: a title, a text, a link and the last day it shows. **Take it down** removes it.",
            ]),
            SHOT("dashboard-announcement.png", "An announcement at the top of the dashboard"),
            NOTE("Both raise [events](events.html) your policies can check: `dashboard.default.update` and `dashboard.announcement.update`."),
        ])),
]
