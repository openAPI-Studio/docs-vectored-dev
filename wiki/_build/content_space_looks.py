"""Space looks: a space's own theme, background, side navigation, banners,
ready-made themes and, where a super admin allows it, custom CSS and widgets.

Shared page (user and admin guides). Kept in step with
apps/wiki/backend/internal/spacelook and
apps/wiki/frontend/src/components/spaces/look in the depotex repo.
"""
from engine import H, P, UL, TABLE, NOTE, WARN, STEPS, SHOT

SPACE_LOOKS = [
    ("space-looks", dict(
        label="Space looks and themes", title="Space looks: themes, banners and custom code", icon="grid",
        desc="Give a space its own colours, background, side navigation and banners, start from a ready-made theme, and, where a super admin allows it, add custom CSS and widgets",
        keywords=["space look", "space looks", "theme", "themes", "space theme", "ready-made themes", "handbook", "runbook", "launch", "team home", "boardroom",
                  "accent", "colour", "color", "font", "background", "pattern", "tile", "scene", "side navigation", "nav style", "logo", "banner", "announcement",
                  "custom css", "css", "widget", "widgets", "javascript", "html", "sandbox", "safe mode", "custom look", "look=safe", "contrast", "publish look",
                  "preview", "history", "restore", "space looks settings", "approve", "sites", "grants", "look & feel", "look and feel"],
        blocks=[
            H("What a space look is"),
            P("A space look changes how a space's pages, overview and side navigation look, for everyone who reads the space. Pages themselves stay on a plain surface, so text always reads well. A look has these parts:"),
            TABLE(["Part", "What it changes", "Who can change it"], [
                ["**Ready-made themes**", "Five themes made for the Wiki (Handbook, Runbook, Launch, Team home and Boardroom), each with its colours, background, side navigation and, for most, widgets", "Space admins"],
                ["**Colour and font**", "The space's accent colour and the font of its headings", "Space admins"],
                ["**Background**", "A tint, a pattern or an image behind the pages", "Space admins"],
                ["**Side navigation**", "The style of the space's side navigation, the current page marker, its width, a header with the space's logo", "Space admins"],
                ["**Banners**", "Up to five announcements above the space's pages, one shown at a time", "Space admins"],
                ["**Custom CSS**", "Your own styles, applied inside the space only", "Super admins, or space admins where a super admin allows it"],
                ["**Widgets**", "Small pieces of HTML and JavaScript in a sandbox, in places you choose", "Super admins, or space admins where a super admin allows it"],
            ]),
            SHOT("space-looks-themed-page.png", "A page in a space with the Handbook theme: the tinted side navigation with the space's logo, serif headings, a Warning banner and the Questions about this page widget"),
            P("A look is edited as a **draft**. Nothing changes for readers until a space admin chooses **Publish**, and every publish is kept as a version you can go back to. A space that never published a look uses the Wiki's own look."),

            H("Who can change a look"),
            TABLE(["What", "Licence", "Who"], [
                ["Colour and font, background, side navigation, banners, ready-made themes and their widgets", "Standard", "Space admins of the space"],
                ["Custom CSS, and **Copy code to edit** on a ready-made theme", "Pro", "Super admins, once a super admin allows CSS for the space. Space admins too, where **Admins may write code** is on for the space"],
                ["Widgets you write, ready-made widgets that reach an outside site, and approving new widget code", "Enterprise", "As for custom CSS, once a super admin allows widgets for the space"],
            ]),
            P("Custom CSS and widgets are off for every space until a super admin turns them on for that space in **Settings → Space looks** (see [Settings for super admins](#settings-for-super-admins)). Ready-made themes are on for every space unless a super admin turns them off."),

            H("Change a space's look"),
            P("The look is edited in **Space settings → Look & feel**, in four tabs: **Theme**, **Banner**, **Custom code** and **History**. The space's cover and the way to **Customise overview** are at the end of the Theme tab (see [Covers and the space overview](covers.html))."),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar, then **Look & feel**.", "space-rail.settings"),
                ("In the **Theme** tab, choose a ready-made theme with **Use this theme**, or set **Colour and font**, **Background** and **Side navigation** yourself.", "space-appearance.gallery"),
                ("Check **Contrast**: every check must pass in light and dark mode before the look can be published.", "space-appearance.contrast"),
                ("Choose **Save draft**. To see the draft on the space's pages before anyone else does, choose **Preview**; only you see it, in this browser, until you choose **Stop preview**.", "space-appearance.preview"),
                ("Choose **Publish**, with a few words under **What changed** if you like. The space shows the new look at once.", "space-appearance.publish"),
            ], howto="change-a-space-look", task="Change how a space looks: its theme, colours, background or side navigation"),
            SHOT("space-looks-editor-theme.png", "Space settings → Look & feel, Theme tab, with the ready-made themes first and Save draft, Preview and Publish below"),
            P("If the draft has problems, **Publish** says how many errors to fix, and each is shown where it is (a line and column for CSS). **Unsaved changes.** means the draft in the editor isn't saved yet."),

            H("Ready-made themes"),
            P("Ready-made themes set the colour, font, background and side navigation in one go. Most also bring widgets, which you can switch off one by one and fill in with your own text."),
            TABLE(["Theme", "Suits", "Look", "Widgets"], [
                ["**Handbook**", "HR, policies, onboarding and guides", "Sand colours, serif headings, a paper pattern, a tinted side navigation with the logo", "**Policy status** (under the banner, on pages with labels you name), **Questions about this page** (under each page)"],
                ["**Runbook**", "Engineering, operations and on-call", "Slate colours, monospace headings, a blueprint pattern, a dark side navigation", "**Service status** (under the banner), **On call now** (bottom of the navigation), **Report a problem** (under each page)"],
                ["**Launch**", "Product launches, campaigns and events", "Sunset colours, rounded headings, the Sea scene on the overview, an accent side navigation with the logo", "**Countdown** (under the banner), **Milestones** (on the overview), **Share feedback** (under each page)"],
                ["**Team home**", "A team's own space and its projects", "Forest colours, a dots pattern, a strongly tinted side navigation", "**Quick links** (on the overview), **Team rhythm** (bottom of the navigation), **Was this useful?** (under each page)"],
                ["**Boardroom**", "Leadership, board packs and strategy", "Midnight colours, serif headings, a plain background, a narrow side navigation with an accent line", "**Key figures** and **Next meeting** (on the overview)"],
            ]),
            SHOT("space-looks-ready-made-themes.png", "The five ready-made themes, with Use this theme, In use and Copy code to edit, and the settings of the theme's widgets"),
            UL([
                "**Use this theme** links the space to the theme: its colour, background and side navigation replace the draft's, and its widgets are switched on. You can still change the colours and background afterwards. When the Wiki is upgraded with a newer version of the theme, the space gets it.",
                "Under **Widgets of …**, switch each of the theme's widgets on or off and fill in its settings, such as the launch date of **Countdown** or the figures of **Key figures**. A widget that reads data from an outside site (marked **Needs …**) shows only once a super admin lets the space reach that site, and needs an Enterprise licence.",
                "**Copy code to edit** (Pro, where custom code is allowed) makes the theme's CSS and widgets the space's own code in the draft, replacing the draft's CSS and widgets. Later versions of the theme no longer reach the space.",
            ]),
            P("A ready-made widget that needs settings, such as the Launch countdown's date or the milestones list, shows on the space only once they are filled in; until then the Theme tab says what is missing."),
            NOTE("A ready-made theme's styles and widgets come with the Wiki and show whether or not the space may use custom code. A super admin can turn ready-made themes, or just their widgets, off for every space."),

            H("Colour and font"),
            UL([
                "**Colour**: Default, Ocean, Forest, Sunset, Plum, Slate, Midnight or Sand, or **Your own**: a hex colour such as #2563eb. The shade for dark mode is worked out for you.",
                "**Heading font**: Sans, Serif, Rounded or Mono. Body text keeps the Wiki's own font.",
            ]),

            H("Background"),
            P("What shows behind the pages. Choose its **Kind**:"),
            UL([
                "**Plain** or **Tint** (**Light** or **Strong**, in the accent colour).",
                "**Pattern**: one of twelve **Patterns** (Dots, Grid, Diagonal lines, Crosshatch, Plus signs, Hexagons, Isometric, Waves, Topography, Blueprint, Terrazzo, Paper), one of four **Scenes** (Contours, Haze, Hills, Sea), or **Your own tiles** uploaded under **Images and files**. Pick the **Colours** (from the accent or one of ten palettes), **Size** and **Strength** (Subtle, Medium, Strong); **Shuffle** draws a new variation.",
                "**Image**: an image uploaded under **Images and files**, with where it is focused, how much it is dimmed and blurred. Phones show a tint instead of the image, to save data.",
            ]),
            P("**Where** shows the background on the overview only or on every page; **Fade** fades it towards the top or around the page; **When scrolling** keeps it still or moves it with the page."),
            SHOT("space-looks-background.png", "Background: the Paper pattern in the accent colour, with Size, Strength, Where, Fade and When scrolling, and a preview in light and dark mode"),

            H("Side navigation"),
            UL([
                "**Style**: Plain, Tint, Strong tint, Accent or Dark.",
                "**Current page**: marked with a Pill, a Bar or Bold text.",
                "**Width**: Narrow, Standard or Wide.",
                "**Header with logo**: the space's logo and name above the navigation (pick the **Logo** from **Images and files**).",
                "**Pattern in the navigation**: the background's pattern, subtle, behind the navigation. **Accent line**: a thin line in the accent colour beside it.",
            ]),
            P("The navigation's links, its filter and **Space settings** always stay, whatever the style or the CSS. They take the theme's colours, which the CSS can't change."),
            SHOT("space-looks-side-nav.png", "Side navigation: Style, Current page, Width, Header with logo and its Logo, Pattern in the navigation and Accent line"),

            H("Contrast"),
            P("The look is checked as you change it, and again when you publish, in light and dark mode: the accent against the page needs at least 3:1, the navigation's text at least 4.5:1, and a pattern stays at most 1.4:1 against its background so it reads as texture. A look whose accent or navigation text fails a check can't be published."),

            H("Banners"),
            P("A banner is a one-line announcement above the space's pages, such as a change freeze or an upcoming launch. A space has up to five; one shows at a time, the first in the list that is showing to the reader."),
            STEPS([
                ("Open **Space settings → Look & feel** and the **Banner** tab.", "space-appearance.tabs"),
                ("Choose **Add a banner** and write its **Title** and **Message**. The message is one line of plain text with at most one link, written [label](address).", "space-appearance.banners"),
                ("Pick a **Style** (Space colours, Information, Warning or Important) and **Who sees it**: everyone who can see the space, signed-in people, or members of the space.", "space-appearance.banners"),
                ("Optionally set **Shows from** and **Shows until**, and whether **People can close it**.", "space-appearance.banners"),
                ("Choose **Save banner**. It shows at once (or from its start time), without publishing the look.", "space-appearance.banners"),
            ], howto="add-a-space-banner", task="Show an announcement banner at the top of a space's pages"),
            SHOT("space-looks-banner.png", "A Warning banner above a space's page, with its close button"),
            SHOT("space-looks-banner-edit.png", "The Banner tab: a banner being added for members of the space, with its preview"),
            P("Each banner is marked **Showing**, **Scheduled** or **Off**. A closed banner stays closed in that reader's browser until its text changes. A link to a site outside the Wiki asks the reader first (**This link leaves the wiki for …**)."),

            H("Custom CSS"),
            P("With CSS allowed for the space (Pro), the **Custom code** tab has a **CSS** editor. Your CSS applies only inside the space, and the Wiki's own marks (page notices, comments, bylines, the Custom look marker) always stay visible, whatever the CSS says."),
            UL([
                "Write selectors such as `.wiki-nav`, `.wiki-tree-item` or `.wiki-page-title`.",
                "Refer to an uploaded file as `url(\"asset:name\")`. Nothing else is loaded from outside the space: no `@import` and no outside addresses.",
                "Up to 64 KB of CSS. Rules the Wiki can't take (a property it doesn't know, a selector that reaches outside the space) are reported with their line and column; errors stop the publish.",
            ]),
            SHOT("space-looks-custom-code.png", "The Custom code tab: the CSS editor with its size, Images and files, and a widget being added"),

            H("Widgets"),
            P("With widgets allowed for the space (Enterprise), the **Custom code** tab also has **Widgets**: small pieces of HTML, with scripts, in places you choose. A space has up to 12."),
            UL([
                "**Place**: **Under the banner**, on the **Overview**, **Under each page**, **Beside each page (wide screens)** or at the **Bottom of the navigation**.",
                "**Height in pixels**: from 40 to 800, or empty to fit the content.",
                "**What the widget gets to know**: only what you tick, from the space key, the page ID, the page title, its labels and the reader's language. On a page with a page lock it gets nothing about the page.",
                "**Try it here** shows the widget in the editor, where it can't reach any site; **Preview** shows it on the space's pages with the sites it may reach.",
            ]),
            P("Widgets run in a sandbox: they have no access to the Wiki, its cookies or the reader's account, can't open other pages by themselves, and reach only the outside sites a super admin allowed for the space. Readers see each widget marked as coming from the space (**From this space**, or the space's name above the page). If a widget fails or tries to reach a site it may not, only the people who manage the space's look see why."),
            WARN("Never have a widget ask readers for their Wiki password. Anything typed into a widget goes to the widget, not the Wiki; the editor warns you when a widget asks for a password."),

            H("Images and files"),
            P("**Images and files** (in the Theme tab and the Custom code tab) holds the space's logo, background images, pattern tiles and fonts: PNG, JPEG, WebP, GIF or SVG images, or WOFF2 fonts, up to 5 MB each and 25 MB for the space. An SVG is cleaned of scripts and outside references when it is uploaded. A file the draft or the published look uses can't be removed."),

            H("Reset to the wiki's look"),
            P("To start again, select **Reset to the wiki's look** in the **Theme** tab (it shows while the space has a look of its own). The colour, font, background and side navigation go back to the Wiki's own and the ready-made theme is no longer used; the space's own CSS and widgets stay, and you remove them on **Custom code**. The reset is a draft: **Publish** to show it to readers, and **History** keeps the earlier look to restore."),
            H("History and restoring"),
            P("The **History** tab lists the published versions, newest first; the last 50 are kept. **Compare with current** shows what changed, and **Restore** publishes an older version again as a new version (your unsaved draft changes are lost)."),
            SHOT("space-looks-history.png", "History: published versions with Compare with current and Restore"),

            H("What readers see"),
            UL([
                "A space whose look uses CSS or widgets (its own or a ready-made theme's) shows a small **Custom look** mark at the bottom of the page, beside the sidebar. **View without custom style** opens the space in safe mode: its colours and background stay, its CSS, patterns and widgets are left out, and a strip at the bottom offers **Show the space's style**. Adding `?look=safe` to a space's address does the same.",
                "Anyone can turn **Show spaces' own looks** off in their profile settings under **Space looks**. Every space then uses the Wiki's own look for them; banners and widgets still show. The switch is kept for their account, so it applies on every computer and phone they sign in on.",
                "In the High contrast theme, spaces use the Wiki's own look. **Space settings** pages show the space's colours and side navigation, never its background, CSS, widgets or banner.",
            ]),
            SHOT("space-looks-marker.png", "The Custom look mark with View without custom style"),

            H("Settings for super admins"),
            P("Super admins (the `settings:write` permission) decide what spaces may do in **Settings → Space looks**."),
            UL([
                "**Ready-made themes**: space admins can use the ready-made themes (on by default).",
                "**Widgets in ready-made themes**: themes may bring their widgets (on by default).",
                "**Public spaces reach no other sites**: widgets in spaces anyone can read can't reach any outside site, whatever is allowed for the space.",
                "**Approve code before it shows** (Enterprise): a version that adds or changes widgets, published by someone who isn't a super admin, waits for a super admin's approval; the space keeps its current version until then.",
            ]),
            P("**Spaces** lists every space, and **Find a space** finds one by its name or key. Each space has its switches: **CSS**, **Widgets** and **Admins may write code** (otherwise only super admins write the space's code). **Sites and approvals** opens the sites its widgets may reach and the versions waiting for approval, and **Turn look off** switches the space's CSS and widgets off for everyone at once; its admins keep their draft and versions."),
            STEPS([
                ("Open **Settings → Space looks**.", "space-looks.settings"),
                ("Under **Spaces**, find the space and turn on **CSS**, **Widgets** or both. Turn on **Admins may write code** if the space's admins should write it, not only super admins.", "space-looks.spaces"),
                ("To let its widgets reach an outside site, open **Sites and approvals**, enter the site's host name (such as api.example.com), choose **Call** (widgets may fetch from it) or **Code** (widgets may load scripts from it) and **Allow**.", "space-looks.spaces"),
            ], howto="allow-custom-code-in-a-space", task="Let a space use its own CSS and widgets, and choose the outside sites its widgets may reach"),
            SHOT("space-looks-settings.png", "Settings → Space looks: the switches, and every space, with CSS and Widgets allowed for one"),
            UL([
                "Name one site: wildcards aren't allowed. A site where anyone can publish (a CDN, GitHub Pages) is marked **Anyone can publish** and needs **Allow anyway**, since a widget could load anyone's code from it.",
                "A space can be allowed up to 30 sites.",
                "The Wiki checks every 15 minutes that the server's public address passes the widgets' sandbox headers intact. If a proxy strips them, widgets are turned off on their own until the headers are back, and the [system check](system-check.html) says so.",
            ]),

            H("Ask Kee to restyle a space or add a banner"),
            P("Space admins can ask Kee, in their own words, to change a space's theme colour, heading font, background or side menu style, or to add, change or turn off a banner, for example \"make this space green with a dotted background on every page\" or \"warn everyone in this space about Friday's maintenance from Monday to Friday\". Kee proposes the change; nothing changes until you choose **Apply**."),
            UL([
                "A look proposal shows the space's look now and after, with the theme's colour. **Apply** publishes it as a new version for everyone, which you can restore from **History** like any other. The space's custom CSS, widgets, images and ready-made theme stay as they are: Kee never writes code.",
                "A banner proposal shows the banner as readers will see it, with who sees it and its dates. **Apply** saves it; it shows on the space's pages as scheduled.",
                "If someone has unpublished changes to the look in **Look & feel**, Kee doesn't propose a look: publish or discard the draft first. If the look or the banner changes after Kee proposed something, **Apply** refuses and you ask again.",
                "Only space admins can ask for these changes; Kee won't show anyone else a space's look settings or banners. Outside AI apps get the same tools (`get_space_look`, `set_space_look`, `set_space_banner`) when an administrator lets their toolset change things. See [Tools](kee-tools.html).",
            ]),
            SHOT("space-looks-kee-proposal.png", "Ask Kee proposing a new space look: the look now and after, with Apply"),

            H("Events"),
            P("Publishing or restoring a look raises `space_look.publish`; adding, changing or removing a banner raises `space_banner.update`; a change in **Settings → Space looks** or to what one space may use raises `space_look_settings.update`. Policies can refuse each of them, for example looks with widgets. A change made through Kee or an outside AI app says so (`via`). See [Events](events.html)."),
        ],
    )),
]
