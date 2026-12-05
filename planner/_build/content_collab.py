"""Item collaboration: comments, files, watching and votes; notifications,
notification schemes and attachment settings."""
from engine import H, P, UL, TABLE, NOTE, STEPS, SHOT

COLLAB = [
    ("collaboration", dict(
        label="Comments, files & watching", title="Comments, files and watching", icon="send",
        desc="Comments with replies, reactions, mentions and internal notes; attachments; watchers and votes",
        keywords=["comment", "reply", "thread", "resolve", "reaction", "mention", "internal note", "attachment",
                  "file", "upload", "version", "image", "exif", "location", "watch", "watcher", "vote"],
        blocks=[
            P("Every work item has a conversation, its files, the people watching it and its votes. Everything here follows the item: if you can't see an item (its space or its [security level](security-levels.html)), you can't see its comments or files, aren't told about it and can't be mentioned on it."),
            NOTE("The comment, attachment and watch panels appear on the item view, which comes in a later update. Until then they are used through the [REST API](rest-api.html#collaboration); the rules on this page are the same for both."),
            H("Comments"),
            P("Write in the comment box under the item and choose **Send**. Format text, add links, code and lists, and paste or drop images (up to 20 MB each). Reply under a comment to keep a conversation together, and resolve it when it's done (**Reopen** brings it back). Filter the list by **All**, **Open** or **Resolved**."),
            P("Type **@** to mention someone. They get a notification. You can mention only people who can see the item; Agile Planner refuses a mention of anyone else so the item isn't revealed to them. AI agent accounts can be mentioned too, on items their agent settings let them see."),
            P("Edit or delete your own comments. People with **Edit all comments** or **Delete all comments** can change anyone's; the comment keeps its author. Deleting a thread's first comment deletes its replies."),
            SHOT("items-comments.png", "An item's comments: a thread with a reply, reactions, an internal note badge and the comment box"),
            H("Reactions"),
            P("Choose the smiley under a comment to add a reaction (thumbs up, thumbs down, laugh, hooray, confused, heart, rocket, eyes). Choose a reaction again to take yours back. Hover a reaction to see how many people chose it."),
            H("Internal notes"),
            P("People with **Add internal notes** can limit a comment to a space role (such as Administrators or Managers) or a group they belong to. Only people in that role or group see the note; it is marked with a badge. Notifications of an internal note go only to its readers."),
            P("Events of an internal note (for policies, automation and plugins) say that it is restricted and to whom, but never carry its text."),
            H("Attachments"),
            P("Choose **Attach files** to add files to an item, or drop a new version of a file onto its **Upload** button; earlier versions are kept. Rename or delete files you added; people with **Delete all attachments** can delete any. Administrators choose the largest file and the extensions Agile Planner refuses ([Attachment settings](attachment-settings.html))."),
            TABLE(["Kind of file", "What happens on upload"], [
                ["JPEG, PNG, GIF and WebP images", "Their location and camera data (EXIF with the GPS position, XMP, IPTC, comments and the extra pictures phones append) is removed; the picture itself is kept as it is. An image Agile Planner can't read far enough to clean is refused (`image_unreadable`), never kept with its data."],
                ["HEIC, AVIF and TIFF photos", "Kept as they are, with their data, and only ever downloaded, never shown in the page. Remove their location data before attaching them if it matters."],
                ["Every other file", "Downloaded with its own type; it can't run as a web page in Agile Planner."],
            ]),
            SHOT("items-attachments.png", "An item's attachments with size, who added them, version and actions"),
            H("Watching and votes"),
            P("Choose **Watch** to hear about every change to an item; the button shows signed-in members how many people watch it (people reading a public space see the button without the count, and the same for votes). People with **Manage watchers** can add or remove other people, only people and agents who can see the item. Being mentioned tells you once but doesn't make you a watcher."),
            P("Choose the vote button to vote for an item (**Vote for items**). Votes can't change once the item is done."),
            SHOT("items-watch-vote.png", "The Watch and vote buttons in an item's header"),
            H("Limits"),
            P("Each person has a budget per kind of request, shared by every server; over it, Agile Planner answers `429 rate_limited` with `Retry-After`."),
            TABLE(["Requests", "Budget per person"], [
                ["Uploads (attachments, versions, comment images)", "60 a minute; large files also 30 an hour"],
                ["Writing, editing, resolving and deleting comments", "30 a minute"],
                ["Reading comment lists", "120 a minute"],
                ["Reactions; the mention search; watching and voting", "60 a minute each"],
            ]),
            H("Permissions"),
            TABLE(["Space permission", "What it allows"], [
                ["Add comments (`comments:add`)", "Comment, reply, react, mention"],
                ["Add internal notes (`comments:internal`)", "Limit a comment to a role or group"],
                ["Edit own comments / Edit all comments", "Change your comments / anyone's"],
                ["Delete own comments / Delete all comments", "Delete your comments / anyone's"],
                ["Add attachments (`attachments:add`)", "Attach files, upload versions, rename"],
                ["Delete own attachments / Delete all attachments", "Delete your files / anyone's"],
                ["Manage watchers (`items:watchers`)", "Add and remove other watchers"],
                ["Vote for items (`items:vote`)", "Vote"],
            ]),
            H("Events"),
            P("Comments, reactions, comment images, attachments, watching and votes raise `work_item.comment.*`, `work_item.comment.reaction`, `work_item.comment_image.upload`, `work_item.attachment.*`, `work_item.watch` and `work_item.vote`, before (a policy can refuse) and after. Attachment events carry the type and size Agile Planner found, not what the uploader claimed. See [Events](events.html#comments-files-and-watching)."),
        ])),

    ("notifications", dict(
        label="Notifications", title="Notifications", icon="bell",
        desc="What you are told about work items, in the app and by email, and how to change it",
        keywords=["notification", "email", "bell", "digest", "preferences", "mention", "own changes",
                  "work logged", "over budget"],
        blocks=[
            P("Agile Planner tells you about changes to work items in the app (the bell) and by email. You are told only about items you can see; if an item becomes restricted before an email goes out, it is left out. Who is told about which change is set per space by its [notification scheme](notification-schemes.html)."),
            H("Your preferences"),
            P("Open your profile settings → **Planner notifications**, or the link at the bottom of any Agile Planner email. For each kind of change (item created, assigned, status changed, new comment, field changed, work logged, you are mentioned, other changes) choose **In the app**, **Email** or both. Chat is kept for when a chat connection is set up."),
            P("Choose whether to hear about changes you make yourself (off by default), and whether to get one email a day instead of one shortly after each change. Emails are gathered for a minute, so several changes arrive in one email."),
            SHOT("notifications-preferences.png", "Planner notification preferences: kinds of change by channel, own changes and the daily digest"),
            H("Notices from time tracking"),
            UL([
                "**Work logged**: when someone logs time on an item, the people its notification scheme names for that change are told (its watchers by default), but not the person who logged it, unless they chose to hear about their own changes.",
                "**Over budget**: when an item's AI tokens pass its token budget, its assignee is told, and when the assignee is an AI agent, the agent's owner too, also when the agent logged the tokens itself. See [Time tracking](time-tracking.html#token-estimates-and-budgets).",
            ]),
            P("Each change tells each person once, even when a server restarts while it is being delivered."),
            H("When an email can't be sent"),
            P("When one person's email fails, Agile Planner tries that person again later, waiting longer each time (up to an hour), while everyone else's emails go out. An email is never sent twice for the same change. The job `planner-notify-batch` is reported failing only when every email of a run fails."),
        ])),

    ("notification-schemes", dict(
        label="Notification schemes", title="Notification schemes", icon="sliders",
        desc="Which change to a work item tells whom, per space",
        keywords=["notification scheme", "recipients", "reporter", "assignee", "creator", "watchers", "role",
                  "group", "default scheme"],
        blocks=[
            P("**Settings → Planner → Notification schemes** (global permission **Manage Planner configuration**, `planner_config:manage`; AI agent accounts can't change schemes). A scheme says which change to an item tells whom. Each space uses one scheme, picked in its settings under [Schemes](spaces.html#schemes); new spaces use the built-in **Default** scheme."),
            P("For each change (item created, assigned, status changed, new comment, field changed, work logged) tick **Reporter**, **Assignee**, **Creator** or **Watchers**, and add space roles, groups or people fields."),
            UL([
                "People are told only about items they can see, and their own [preferences](notifications.html#your-preferences) decide the channel.",
                "Mentions always tell the person mentioned.",
                "The built-in scheme can't be deleted. A scheme spaces use can't be deleted until they pick another.",
            ]),
            SHOT("settings-notification-schemes.png", "Settings → Planner → Notification schemes with the change-by-recipient grid"),
            H("Events"),
            P("`notification_scheme.create`, `notification_scheme.update` and `notification_scheme.delete`, before (a policy can refuse) and after. See [Events](events.html#configuration)."),
        ])),

    ("attachment-settings", dict(
        label="Attachment settings", title="Attachment settings", icon="file",
        desc="The largest file people may attach and the file extensions Agile Planner refuses",
        keywords=["attachment settings", "file size", "blocked extensions", "upload limit"],
        blocks=[
            P("**Settings → Planner → Attachments** (global permission **Manage Planner configuration**, `planner_config:manage`; AI agent accounts can't change it). Set the largest file people may attach (1 to 200 MB) and the file extensions Agile Planner refuses (such as `exe`, `bat`), for every space. Images always lose their location and camera data ([Attachments](collaboration.html#attachments))."),
            SHOT("settings-attachments.png", "Settings → Planner → Attachments: largest file and blocked extensions"),
            P("A change raises `planner.attachment_settings.update`, before (a policy can refuse) and after."),
            H("Missing files"),
            P("[Configuration health](configuration-health.html#integrity-checks) checks for attachments whose file is gone from storage. **Repair** removes those attachments, and only while the server can verify it is reading your installation's storage."),
        ])),
]
