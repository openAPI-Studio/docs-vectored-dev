"""Space export and restore: a space or one page tree as a space archive
(user guide), and Settings → Space exports with importing an archive (admin
guide).

Kept in step with apps/wiki/backend/internal/spaceexports and
apps/wiki/frontend/src/components/space-exports in the depotex repo.
"""
from engine import H, P, UL, TABLE, NOTE, WARN, SHOT, STEPS

SPACE_EXPORTS_USER = [
    ("space-export", dict(
        label="Export a space", title="Export a space or a page tree", icon="briefcase",
        desc="Download a whole space, or one page and the pages under it, as a space archive that a super admin can import again",
        keywords=["export", "space export", "export space", "archive", "space archive", "backup a space", "download a space", "page tree", "zip",
                  "move a space", "copy a space to another wiki", "restore a space", "full export", "locked pages", "expires", "kept"],
        blocks=[
            P("A space admin can export their space, or one page tree of it (a page and every page under it), as a **space archive**: one `.zip` file in the Wiki's own format. "
              "A super admin can import the archive again later, on this wiki or on another one, as a new space or into an existing space. See [Space exports and restore](space-exports.html)."),
            P("Use it to keep a copy of a space before a big change, to move a space to another installation, or to hand a page tree to another team. "
              "To download one page as Word or PDF, use **Download** in the page's **⋯** menu instead ([Import & export](import-and-export.html#download-a-page-as-word-or-pdf))."),

            H("Who can export"),
            UL([
                "**Space admins** can export their own space (the space admin role has the export permission).",
                "**Super admins** can export any space. Only super admins can include pages that are locked away from them (see [Locked pages](#locked-pages)).",
                "A super admin can turn exports off for everyone else in **Settings → Space exports** (see [Space exports and restore](space-exports.html#settings)).",
            ]),

            H("Export a space"),
            P("Exports are in the space's settings: **Space settings → Export & import** (in the **Data** group). The tab lists the space's exports, newest first."),
            SHOT("export-import-tab.png", "Space settings → Export & import: the space's exports with their status, size and expiry, and Export space…"),
            STEPS([
                ("Open the space and select **Space settings** in its sidebar.", "space-rail.settings"),
                "Open **Export & import** in the settings list.",
                "Select **Export space…**.",
                "Under **What to export**, keep **The whole space**, or choose **One page tree** and pick its top page with **Choose a page**.",
                "Under **Include**, untick what the archive should leave out: **Page history**, **Comments**, **Attachments**, **Blog posts**, **Whiteboards** or **Page locks**.",
                "Select **Start export**. The archive is built in the background. You can leave the page.",
                "When the export reads **Ready** (you also get an alert), select **Download**.",
            ], howto="export-a-space", task="Export a space or a page tree as an archive and download it"),
            SHOT("export-space-dialog.png", "The Export space dialog: the whole space or one page tree, and what to include"),
            P("To export one page tree straight from a page, open the page's **⋯** menu and choose **Export this page tree…**. The dialog opens with that page chosen."),
            SHOT("export-page-tree-menu.png", "A page's ⋯ menu with Export this page tree…"),
            TABLE(["Choice", "What the archive holds"], [
                ["**Page history**", "Every published version of each page. Untick it to keep only each page's current version."],
                ["**Comments**", "Comments and replies, with their formatting, mentions and whether they were resolved."],
                ["**Attachments**", "The files on each page: images, videos, PDFs and other files."],
                ["**Blog posts**", "The space's blog posts, with their dates, co-authors, covers and the blog's settings. Only for a whole space."],
                ["**Whiteboards**", "Each board as it is now, with its images when attachments are included. A wiki needs the Enterprise licence to import boards."],
                ["**Page locks**", "Who may see or edit each locked page. Pages locked away from you are left out either way. Untick it and every page that only some people may see is left out too, with everything under it, because the archive couldn't say who may see it."],
            ]),

            H("While it is made"),
            UL([
                "The row shows the export's progress: **Queued**, then **Exporting** (collecting pages, packing the archive, finishing, checking the archive), then **Ready**.",
                "The archive is a snapshot of the pages' published versions when the export started. Changes made after that are not in it.",
                "The person who started the export can **Cancel** it while it runs. Its partial archive is deleted.",
                "You get an alert when the export is ready, or when it failed and why.",
                "A ready row says what the archive holds (pages, versions, files and size), when it expires, and how many locked pages were left out.",
            ]),

            H("Download the archive"),
            UL([
                "The person who started an export can download it while they may still export the space. Super admins can download every export.",
                "The file is named after the space and the day, such as `platform-2026-12-13.depotex-space.zip`.",
                "A large archive can be downloaded in pieces: a browser or download manager that is cut off resumes where it stopped instead of starting again.",
                "Every download is recorded in the audit log. Your administrator's [policies](policies.html) can refuse downloads.",
                "An API token downloads an archive only when the token itself holds the space's export permission.",
            ]),

            H("Locked pages"),
            P("An export reads the space as the person who started it. Pages behind a [page lock](page-locks.html) you aren't on are left out, with everything under them, and the ready row says how many were left out."),
            P("A super admin can tick **Include pages locked away from me**. That makes a **Full** export: only super admins can download it, and the people on those locks get an alert that their pages were exported. It needs **Page locks** ticked."),
            P("When you export a page tree from under a locked page, its top page keeps that lock in the archive, so an import doesn't open it. If its top page is behind a lock on who may see it, the export needs **Page locks** ticked."),
            P("In the export list, a page tree whose top page is locked away from you reads **A page tree**, without its title or a link."),

            H("How long exports are kept"),
            UL([
                "Each export is kept for the days your super admin set (7 unless changed) and then deleted. The row shows **Expires on** with the date.",
                "A super admin can **Keep** an export, so it isn't deleted. A kept export shows **Kept**, and only a super admin can delete it.",
                "You can **Delete** an export you started that isn't kept.",
                "A space keeps a limited number of exports that aren't kept (5 unless changed), and each person can start a limited number of exports a day (10 unless changed).",
            ]),

            H("What an archive holds"),
            UL([
                "The pages' tree, titles, published versions (all or the latest), labels, width, heading numbering and covers.",
                "Comments, attachments, whiteboards and page locks, as chosen. Locks name people by email and groups by name.",
                "[Databases](databases.html), if chosen, with their fields, views and entries as they are now. Entry history and comments on entries stay behind.",
                "The HTML a page's [HTML blocks](macros.html) show, and which files are slide decks.",
                "For a whole space: the blog with its posts and settings, the space's icon, category, cover, overview layout, featured pages and page templates.",
                "A seal made with a key only this wiki holds. When the archive is imported here, the import screen says whether this wiki made it and whether it is unchanged since.",
            ]),
            H("What an archive doesn't hold"),
            P("The export dialog lists the main things that stay behind. Don't rely on an archive as a full backup of a space."),
            UL([
                "The space's members and their roles, its calendars, automations, look and banners, sidebar, space labels and Kee settings.",
                "Drafts and unpublished pages, and pages locked away from you (unless it is a full export).",
                "Reactions, reviews, watchers and view counts.",
                "Whiteboard templates, pictures inside comments, and where an inline comment sat in the page (its quoted text becomes the comment's first line on import).",
            ]),
            NOTE("A wiki imports archives up to 100 GiB. An export that is larger than that says so on its row from the start, because it couldn't be imported back here."),
            WARN("An archive holds the space's content and the names and emails of the people in it. Store and share it as carefully as the space itself."),
        ])),
]

SPACE_EXPORTS_ADMIN = [
    ("space-exports", dict(
        label="Space exports and restore", title="Space exports and restore", icon="briefcase",
        desc="Settings → Space exports: export settings, every space's exports, and importing a space archive as a new space or into an existing one",
        keywords=["space exports", "export", "import", "restore", "restore a space", "space archive", "archive", "import a space", "copy a space",
                  "key taken", "keep", "clean-up", "retention", "storage for exports", "full export", "update an earlier import", "re-import",
                  "resume import", "import incomplete", "html blocks", "people matching", "page locks", "whiteboards"],
        blocks=[
            P("Space admins export their spaces as **space archives** (see [Export a space or a page tree](space-export.html)). "
              "Super admins look after every export and import archives in **Settings → Space exports**. Only super admins open this page, and only super admins import archives."),

            H("Settings"),
            SHOT("space-exports-settings.png", "Settings → Space exports: storage used and the export settings"),
            TABLE(["Setting", "Default", "Effect"], [
                ["**Allow space exports**", "On", "Space admins may export their spaces. When it is off, only super admins can export spaces"],
                ["**Keep each export for (days)**", "7", "From 1 to 90. An export expires this many days after it is made. A change applies to exports made after it"],
                ["**Storage for exports (GB)**", "50", "From 1 to 100,000. A new export is refused when it wouldn't fit. **Storage used** shows what archives take now"],
                ["**Exports per space**", "5", "From 1 to 100. A space with this many exports that aren't kept refuses a new one. Kept exports don't count"],
                ["**Exports a person may start a day**", "10", "From 1 to 1,000, counted over the last 24 hours"],
                ["**Delete expired exports**", "On", "Each day, archives older than the days above are deleted, unless they are kept"],
                ["**Keep every new export**", "Off", "New exports are kept until a super admin deletes them"],
            ]),
            P("Archives are stored in the wiki's file storage, in a place of their own. Changing the settings raises the `export_settings.update` event and is audited."),
            WARN("Space archives and uploaded archives are not part of the platform's [backups](backups.html). After the platform is restored from a backup, a daily check marks exports and imports whose files are gone as failed (**files lost**), and deletes stored archive files that nothing refers to."),

            H("Every space's exports"),
            P("**All exports** lists every export of every space, newest first. Filter it by **Space key** and **Status**."),
            SHOT("space-exports-list.png", "All exports: Download, Keep or Stop keeping, and Delete, with the Kept and Full badges"),
            UL([
                "**Download**: super admins can download every export, full exports included.",
                "**Keep** keeps an export past its expiry, until a super admin deletes it or selects **Stop keeping**. Kept exports outlive their space, so a deleted space can be brought back from one.",
                "**Delete** deletes the archive. A deleted export stays in the list with the status **Deleted**.",
                "**Full** marks an export with pages locked away from the person who started it. Only super admins download those.",
            ]),

            H("Import a space archive"),
            P("**Import a space archive** takes a `.zip` that this wiki or another one exported. The archive is checked first. Nothing is written until you choose where it goes and start the import."),
            STEPS([
                "Open **Settings → Space exports** and select **Choose archive** under **Import a space archive**.",
                "Pick the `.zip`. Wait while it uploads and is checked. Nothing is written yet.",
                "Read what the archive holds: the space, the counts, how many people were found here, and whether this wiki made it.",
                "Under **Where to import it**, choose **As a new space** and type its **Key**, or choose **Into an existing space** and type that space's key and where the pages go.",
                "If the key is taken, pick one of the free keys suggested, or type another.",
                "Check the **Name** and **Visibility** of a new space (private unless you change it).",
                "Select **Start import**, and read the report when it is done.",
            ], howto="restore-a-space-from-an-archive", task="Restore a space from a space archive, as a new space or into an existing space"),
            SHOT("import-space-upload.png", "A checked archive: the space, what it holds, the people found here, and \"Made by this wiki and unchanged since\""),
            P("**Cancel import** stops an upload, a check or an import. A running import stops after the item it is writing, and what it already imported stays. **Discard this archive** drops a checked archive. **Recent imports** lists earlier imports with their reports."),

            H("A taken key"),
            P("An import never merges into a space because of its key. When the archive's key is taken, the key field says **A space already has this key.** and suggests free keys. A restore as a new space is always a copy next to the old one."),
            SHOT("import-space-key-taken.png", "The archive's key is taken: free keys suggested, the new space's name and visibility"),

            H("Into an existing space"),
            UL([
                "The pages go at the top level of the space, or under a published page you choose with **Change**.",
                "A page whose title is already taken in the space gets a number after its title, and the report lists it.",
                "The space itself doesn't change: its icon, cover, category, overview, settings, blog settings, templates and featured pages stay as they are. The report lists what the archive had and was not brought over.",
            ]),

            H("Update the pages an earlier import made"),
            P("When an archive this wiki made is imported into a space that an earlier import of the same space went into, the form offers **Update the N pages an earlier import of this archive made here**."),
            SHOT("import-space-update.png", "Into an existing space with Update the pages an earlier import made ticked"),
            UL([
                "Each of those pages gets the archive's page as a new version, but only where the content changed. Pages that already have it are counted as **Pages unchanged**.",
                "New comments and files are added, and changed files are replaced in place. Comments that came with the earlier import aren't added twice.",
                "A page edited here since the earlier import is left as it is, and the report says so.",
                "A page that was locked in the original since the earlier import gets that lock here before its new content. If the lock can't be set, the page keeps the content it had and the report says so.",
                "Each page's history, settings, existing comments and any lock it has here stay. Whiteboards from the earlier import are kept as they are.",
                "Pages new in the archive are added.",
                "Left unticked, the archive comes in as copies next to those pages.",
            ]),
            SHOT("import-space-update-report.png", "The report of an update: pages unchanged, nothing written twice, the whiteboard kept"),

            H("People, locks and HTML blocks"),
            UL([
                "**People** are matched to accounts here by email. An account id in the archive counts only when that account's email matches too. The check says how many were found and names the ones not found. Their content comes in with their name as text.",
                "People erased from this wiki since the archive was made are never matched. They come back as \"Deleted user\" and are counted apart from people not found.",
                "**Page locks** come back with the people and groups found here (groups by name), and you are always added, so the copy stays reachable. A view lock with nobody found here is locked to you only. An edit lock with nobody found is left unlocked. The report counts both.",
                "A locked page is never imported open. If this wiki refuses a page's lock (a [policy](policies.html), for example), the page is locked to you alone. If that is refused too, the page and everything under it are left out.",
                "**HTML blocks**: in an archive this wiki made, the blocks come back while HTML blocks are on here. For an archive from elsewhere, the check counts its HTML blocks, and they are brought in only when you tick **Bring in the N HTML blocks this archive carries**. Tick it only if you trust where the archive came from: the blocks run in the browser of everyone who opens those pages. Left unticked, or with HTML blocks off, the blocks stay empty and the report says so.",
                "**Whiteboards** need the Enterprise licence. Without it, boards are left out with a note. A restored board's preview and search text fill in the first time someone opens it.",
                "**Slide decks**: the wiki reads each deck file again before it plays it. A deck larger than this wiki takes stays on its page as a download.",
            ]),

            H("While it runs and after"),
            UL([
                "Progress shows the steps: creating the space, creating pages, restoring page locks, writing content, and finishing the space. Imports run in the background on any server, and you get an alert when one is done or failed.",
                "A new space gets the archive's icon, category (by name, where this wiki has one), cover, automatic covers, overview layout, access request setting, blog settings and featured post, featured pages and page templates. A part that can't be set is listed under **Worth a look**.",
                "Blog posts keep their date, excerpt and address where it is free.",
                "The report counts pages created, updated and unchanged, and the versions, comments and attachments the import wrote. It also counts locks restored, pages left unlocked, pages locked to you only and locked pages left out. **Left out** gives the reasons and **Worth a look** links the pages to check.",
            ]),
            SHOT("import-space-report.png", "The report of an import as a new space"),

            H("Failed and cancelled imports"),
            P("For 7 days after an import fails or is cancelled while running, its archive is kept and the import can carry on:"),
            UL([
                "**Resume** carries on from where it stopped. Nothing it already made is made twice.",
                "A new space the import made shows **Import incomplete** until the import is resumed to the end, or until you select **Delete this space**, which deletes the space and everything in it.",
                "After 7 days the archive is gone and the import can't carry on. Delete the space and import again, or keep it as it is.",
            ]),

            H("Large archives"),
            UL([
                "Uploads go in parts of 16 MiB. When an upload is cut off, choose the same file again and it carries on from where it stopped.",
                "Downloads of exports can be resumed by any browser or download manager that resumes downloads.",
                "Checking and importing run in slices in the background. They carry on after a server restart, and one large import doesn't hold up the others.",
            ]),

            H("Events and audit"),
            TABLE(["Event", "When"], [
                ["`space.export.start`", "An export starts. Policies can refuse it"],
                ["`space.export.complete`", "An export is ready, failed or was cancelled"],
                ["`space.export.download`", "An archive is downloaded. Policies are asked before every download and can refuse it"],
                ["`space.export.keep`, `space.export.delete`", "A super admin keeps or stops keeping an export, or an export is deleted"],
                ["`export_settings.update`", "The settings above change. Policies can refuse it"],
                ["`space.restore.start`", "An import of an archive starts. Policies can refuse it"],
                ["`space.restore.complete`", "An import of an archive is done, failed or was cancelled"],
            ]),
            P("Every export, download, keep, delete and import is in the [audit log](logging-and-audit.html). Pages, comments, files and locks that an import writes raise their usual events. See [Events](events.html)."),

            H("Limits"),
            TABLE(["Limit", "Value"], [
                ["Archive size to import", "100 GiB"],
                ["Entries in an archive", "2,000,000"],
                ["One page's data in an archive", "64 MiB"],
                ["People in an archive", "500,000"],
                ["One HTML block", "64 KiB"],
                ["Upload part", "16 MiB"],
                ["A failed or cancelled import can resume for", "7 days"],
            ]),
            NOTE("An archive isn't a full backup of a space: members and roles, calendars, automations and the space's look, among others, are not in it. See [What an archive doesn't hold](space-export.html#what-an-archive-doesn-t-hold). After importing a new space, set these up by hand. Matching people by hand on import is planned. Today the check names the people not found."),
        ])),
]
