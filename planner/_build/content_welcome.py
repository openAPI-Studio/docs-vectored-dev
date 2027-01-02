"""Your first sign-in: the welcome a new person sees once, and the tour. Keep in step with apps/planner/frontend/src/components/welcome."""
from engine import H, P, UL, TABLE, NOTE, STEPS, SHOT

WELCOME = [
    ("first-sign-in", dict(
        label="Your first sign-in", title="Your first sign-in and the tour", icon="rocket",
        desc="The welcome for new people: a picture, a language and a first space, then a short tour you can take again from Help",
        keywords=["first sign-in", "first login", "welcome", "tour", "take the tour", "onboarding", "new user", "profile picture", "language", "first space", "skip"],
        blocks=[
            P("The first time you sign in to Agile Planner, a welcome helps you choose a picture, a language and a space. A short tour of the main controls follows. You can skip any part of it."),
            SHOT("welcome-start.png", "The welcome, with Get started and Go straight to Planner"),
            H("Set up your account"),
            P("Choose **Get started**. Each choice is saved as you make it, and **Back** returns to the step before."),
            STEPS([
                "Choose your picture|Pick one of the pictures, or **Upload a photo** (JPEG, PNG or WebP, up to 2 MB). **Use my initials** removes the picture.",
                "Choose your language|The welcome changes to it at once. You can change it later in your profile.",
                "Create or open a space|What you can do here depends on your permissions. See [Your first space](#your-first-space).",
            ]),
            P("**Skip for now** leaves a step out. To leave the whole welcome, choose **Go straight to Planner** on the first screen."),
            SHOT("welcome-picture.png", "Choosing a picture, with Upload a photo and Use my initials under the pictures"),
            H("Your first space"),
            TABLE(["You", "What the step offers"], [
                ["Can create spaces (the **Create Planner spaces** [permission](permissions.html#global-permissions))", "**Create a space**, or **Open a space** when there are spaces you can already see"],
                ["Can't create spaces", "The spaces you can already see, each with **Open**"],
                ["Can't create spaces, and there are none you can see", "**No spaces to open yet**. Ask an administrator to add you to one"],
            ]),
            P("To create a space, type a name. Planner suggests a key and an image, and you can change both. Then choose the **Scrum**, **Kanban** or **Blank** template. The space is private: only people you add can see it. You can change that, and everything else about it, in [Space setup](spaces.html#space-setup). For more templates, use [Create space](spaces.html#create-a-space) later."),
            SHOT("welcome-space.png", "Creating a first space: its image, name, key and template"),
            P("In the list of spaces, each one says **You can add work items** or **You can look around**. Opening a space only takes you to it. It doesn't add you as a member, and private spaces you aren't in don't show."),
            SHOT("welcome-open-space.png", "Opening a space you can already see, with what you can do in each"),
            H("The tour"),
            P("The tour points at the real controls, one at a time:"),
            TABLE(["Stop", "What it shows"], [
                ["**Create**", "Where to create work items from any page. **Create an item** opens the form, and the tour waits until you close it"],
                ["Your space", "How to go to another space. Without a space open, a later stop shows the Spaces list instead"],
                ["**Dashboards**", "Where your work and what is due are shown"],
                ["**My work**", "Your open items, and what is due today and this week"],
                ["**Pinned**", "Where to keep what you use most. **Pin something** lets you add a [pin](getting-around.html#pins) right away"],
                ["Search", "How to find a work item, a space or a saved filter"],
                ["**Ask Kee**", "Where to ask [Kee](kee.html) a question. Only where Kee is on"],
            ]),
            SHOT("welcome-tour.png", "The tour at Pinned, with the rest of the page in shade"),
            P("**Next** goes to the next stop. To end the tour, choose **✕** or press Escape."),
            H("Take the tour again"),
            P("Open **Help** (the question mark in the top bar) and choose **Take the tour**. You can do this as often as you like."),
            H("Who sees the welcome"),
            UL([
                "Each new person sees it once. After you finish or skip it, it doesn't come back in another browser or on another device.",
                "If you close the window before the end, the welcome opens again the next time.",
                "People who had signed in before Agile Planner had the welcome don't see it. They can take the tour from **Help**.",
                "If you followed a link to a page, such as a work item, and choose **Go straight to Planner**, you stay on that page and the tour doesn't start.",
                "Visitors who aren't signed in and AI agents never see it.",
            ]),
            NOTE("For administrators: the welcome can't be turned off or reworded. It gives nobody access to a space they couldn't already see."),
        ])),
]
