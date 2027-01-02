"""Depotex doc pages. Placeholder content — expand as features ship.

Each feature page is kept in step with the code in the depotex repo. When a
feature is added or changed there, update its page here and add a line to
CHANGELOG, then run `python3 depotex/_build/build.py`.
"""
from engine import H, P, UL, TABLE, NOTE, STEPS, CODE, WARN, SHOT
from content_scheduler import SCHEDULER
from content_alerts import ALERTS
from content_events import EVENTS
from content_policies import POLICIES
from content_automation import AUTOMATION
from content_plugins import PLUGINS
from content_directories import DIRECTORIES
from content_email import EMAIL
from content_sso import SSO
from content_logging import LOGGING
from content_systemcheck import SYSTEM_CHECK
from content_alerttuning import ALERT_TUNING
from content_oauth import OAUTH
from content_branding import BRANDING
from content_spaces import SPACES
from content_groups import GROUPS
from content_upstreams import UPSTREAMS
from content_storage import STORAGE
from content_database import DATABASE
from content_twostep import TWO_STEP
from content_encryptionkey import ENCRYPTION_KEY
from content_backups import BACKUPS
from content_integrity import INTEGRITY
from content_quarantine import QUARANTINE
from content_blocklist import BLOCKLIST
from content_vibe import VIBE
from content_sbom import SBOM
from content_reposettings import REPO_SETTINGS
from content_browse import BROWSE
from content_formats import FORMATS
from content_dashboard import DASHBOARD
from content_search import SEARCH
from content_profile import PROFILE
from content_kubernetes import KUBERNETES
from content_ratelimits import RATE_LIMITS
from content_quickstart import QUICKSTART
from content_admin import ADMIN
from content_access import ACCESS
from content_setup import SETUP
from content_helm import HELM
from content_envvars import ENV_VARS
from content_help import HELP
from content_advisories import ADVISORIES_PAGE
from content_threats import THREAT_PAGES
from content_migrate import MIGRATE

PLACEHOLDER = NOTE("Placeholder page. Full documentation lands before the public release.")

# Newest first. One line per shipped or changed feature: (date, feature, summary).
# Releases after the initial one, newest first: (date, feature, one-sentence change).
# Only changes people using or running Depotex notice; nothing internal.
CHANGELOG = [
    ("2027-01-02", "Search", "People and groups are found with or without the accents in their names: `jose` finds José, and `müller` finds Muller too."),
    ("2027-01-02", "Search", "People and groups with Japanese or Chinese names are found by any part of the name."),
    ("2027-01-02", "Typing", "Fixed for Japanese, Chinese and Korean: the Enter that chooses a word while you type no longer saves, sends or picks something, and Escape and the arrow keys stay with the word too. This holds for every box."),
    ("2026-12-31", "Sign-in", "The sign-in page opens with the cursor in the **Email or username** box, and Tab now goes from it to **Password** and then to **Sign in**. **Remember me**, the show-password button and **Forgot password?** come after **Sign in**."),
    ("2026-12-31", "Spaces", "Spaces have icons: 24 built-in images, initials, or an image you upload, shown in the tiles, the table and on the space's pages. Existing spaces each get a built-in image; owners change it under **Settings → General**. See [Space icons](spaces.html#space-icons)."),
    ("2026-12-29", "Email", "New look for every email: a dark band with the icon and a title that says what it is about, one clear button, and a line saying why you get it. Emails now also follow dark mode and fit phones. The subjects of the system health and log alert emails changed, so check mail rules that look for the old ones. See [What the emails look like](email.html#what-the-emails-look-like)."),
    ("2026-12-29", "Notifications", "The **Notifications** page has new filters: **What happened** lists each kind of notification by name with how many you have, and **Warnings only** keeps what needs attention. The counts cover every notification, and the filters stay in place while the list scrolls."),
    ("2026-12-29", "Email", "Fixed: **Settings → Email** no longer shows an old **Last problem**, such as a refused password, after email works again. The problem goes as soon as a message is sent after it."),
    ("2026-12-29", "Phones", "Fixed on phones: the icon in the top bar keeps its shape. The name beside it gives up its room first, and is left out where only a letter or two would fit."),
    ("2026-12-28", "Vulnerabilities", "Fixed: Debian and Ubuntu packages are checked against OSV's current advisories. Before, Depotex read per-release files OSV stopped updating in October 2024, so newer advisories were missing and some fixed ones were still reported. The next check after upgrading downloads them again."),
    ("2026-12-28", "Vulnerabilities", "Fixed: packages an SBOM lists without a version (a placeholder such as `UNKNOWN`, common for packages bundled inside Next.js) are shown as not covered with the reason \"no version\". Before, they were matched as version 0 and reported with advisories that don't apply to them."),
    ("2026-12-28", "Vulnerabilities", "Debian findings show Debian's own rating of the advisory beside the score (such as **Debian: unimportant**), and **Settings → Vulnerability data** warns when a source's newest advisory is more than 30 days old."),
    ("2026-12-28", "Container images", "Changed: the Depotex images are built on Debian 13. Distroless stopped patching its Debian 12 images, which left Node.js and OpenSSL behind their security releases."),
    ("2026-12-28", "Performance", "Small files are now kept in each server's memory once downloaded, so later downloads of them skip the storage read: on S3 storage a cached Go module download took half the time. Set the size with ARTIFACT_BLOB_CACHE_MB (default 256 MB, 0 turns it off)."),
    ("2026-12-28", "Applications", "Fixed: an application used only by machines (with machine access) or by device sign-in no longer needs a redirect address. Before, you had to enter a made-up one to save it."),
    ("2026-12-28", "Docker", "Fixed: a Docker repository holding only images pushed or pulled by digest no longer says \"This repository is empty\" in Browse. Untagged images show in the tree and on their image's page with their digest, platforms, size and, in hosted repositories, when clean-up removes them. See [Docker](docker.html#in-the-artifact-browser)."),
    ("2026-12-28", "Look", "Changed: the product name in the top bar, the sign-in page, the setup wizard and page titles now use the same typeface as the rest of the app, in semibold, instead of a decorative serif."),
    ("2026-12-26", "Anonymous access", "Changed: SBOMs, component lists and vulnerability findings of a public space now need a sign-in. Anonymous readers can still browse and download its artifacts."),
    ("2026-12-26", "Anonymous access", "Changed: anonymous readers of a public space's proxy repository are served only what is already cached. Anything not yet cached asks for a sign-in (401), so a client with a token fetches it and a client without one gets nothing new from the upstream."),
    ("2026-12-26", "npm", "Changed: package documents and search results show maintainers' and publishers' email addresses only to people who may see profiles in the space or change the package. Other readers, including anonymous ones, see names only."),
    ("2026-12-26", "Cargo", "Fixed: a docs link stops working at once when its repository is taken offline or its version is blocked or quarantined."),
    ("2026-12-26", "Upstreams", "Fixed: an upstream's connection test no longer follows a redirect to an internal address or sends the upstream's credentials to another host."),
    ("2026-12-26", "Sign-in", "Fixed: many wrong passwords sent at the same moment could get more guesses checked than the account lockout and the per-address limit allow. Each attempt now counts before its password is checked."),
    ("2026-12-26", "Security", "The live-updates connection now accepts only the product's own pages and closes within a minute after its session ends. An application's access token, an endpoint key and token introspection stop working while their owner must change a temporary password, as API tokens already did."),
    ("2026-12-26", "Users", "An administrator can remove a person's single sign-on link from the user's page (**Single sign-on** card, **Unlink**), so someone whose account at the identity provider was made again can sign in. Raises the new event `sso.identity.unlink`."),
    ("2026-12-26", "Single sign-on", "Changed: OpenID Connect providers other than Microsoft Entra ID take a person's address only from the provider's email claim (`email` unless you set another). A sign-in without one is refused and shown in the provider's activity. Before, `preferred_username` and `upn` were also tried."),
    ("2026-12-26", "Directories", "Fixed: Active Directory groups with more than 1,500 members are read in full. A sync stops instead of emptying every group when the directory returns no groups. Microsoft Entra ID and Google Workspace syncs retry when the provider limits requests. A sync can no longer pass the license's user limit when someone is added by hand at the same time."),
    ("2026-12-26", "API tokens", "The permissions `api_tokens:read` and `api_tokens:write`, which never did anything, are no longer offered for tokens."),
    ("2026-12-26", "Agents", "Changed: an agent paused by an administrator can only be resumed by an administrator. Its owner sees **Paused by an administrator**."),
    ("2026-12-26", "Dialogs", "A list that opens near the bottom of a dialog shows all its choices. Before, the edge of the dialog cut it off."),
    ("2026-12-26", "Clusters", "During an upgrade from a version such as 1.9 to 1.10, the upgraded server now takes the lead. Before, 1.10 counted as older than 1.9."),
    ("2026-12-26", "Audit log", "The audit log shows a readable name for many more platform actions, such as plugins, backups, policies and applications."),
    ("2026-12-26", "Licensing", "A limit in full use now says **At the limit** instead of **Over limit**."),
    ("2026-12-25", "Setup wizard", "After **Complete setup**, the wizard waits until the server has restarted before it opens the sign-in page, so the first sign-in works at once."),
    ("2026-12-25", "Security", "Fixed: an API token or a connected application can no longer act for its owner where only the person should: approving an application or a device sign-in, rotating or changing other API tokens, changing the password, making recovery codes or turning two-step verification off, exporting personal data, ending sessions, and making an agent account's key. These need a browser sign-in now. A token can still list and revoke itself, and make narrower tokens that end when it does."),
    ("2026-12-25", "Sign-in", "Fixed: a sign-in link could send people to another site after they signed in. Also: a wrong current password in **Profile → Security** now counts towards the account lockout, an invitation or reset link stops working when the address or password it was sent for changes, and the sign-in field takes an email address or a username."),
    ("2026-12-25", "Directories", "Fixed: Microsoft Entra ID and Google Workspace directories never synchronized (**Sync now** did nothing). Also: a person whose directory entry has a problem (a missing or duplicate email) is no longer turned off as if they had left, the last super admin who can sign in is never turned off by a sync or by SCIM, and a preview no longer starts the regular schedule. Members no longer see a directory's connection settings and sync history."),
    ("2026-12-25", "Single sign-on", "Fixed: SAML sign-in failed for identity providers that put the browser's address in the answer (Shibboleth does). Also: when a provider's issuer, client or directory changes, its links to people are reset and they are matched by email again, and an account that is already linked can't be taken over by a second identity with the same email. See [Single sign-on](single-sign-on.html)."),
    ("2026-12-25", "API tokens", "Fixed: the token lists under **Profile → API tokens** and **Settings → API tokens** stopped after the first page. `expires_in_days` must now be between 1 and 3650 (0 or a negative number used to mean no expiry)."),
    ("2026-12-25", "Setup", "The first administrator's password needs 12 characters like everyone's (it was 8). The web app no longer adds the setup or recovery key by itself when `SETUP_TOKEN` or `RECOVERY_TOKEN` is in its environment: open the link from the server's log or type the key."),
    ("2026-12-25", "Repositories", "Fixed: Cargo owner lists and crate pages showed owners' email addresses to every reader; they show the username or name now, and the email only to people who manage owners. `npm login` tokens end after 90 days, and one that was approved but never collected is revoked. A proxy repository no longer passes an upstream's custom credential header on to another host it is redirected to, and doesn't follow a redirect to an internal address."),
    ("2026-12-25", "Docker", "Fixed: `/v2/_catalog` and image search now ask for a sign-in when anonymous access is off, as the rest of the registry does."),
    ("2026-12-25", "Install", "The Helm chart is published at `oci://ghcr.io/openapi-studio/charts/depotex`, and the server and web app images at `ghcr.io/openapi-studio`, with no sign-in needed: `helm pull` the chart to get `prime-secrets.sh`, and install or upgrade by version. See [Install with Helm](helm-chart.html)."),
    ("2026-12-25", "SBOM", "Fixed: the server's log files no longer contain the full address of a shared SBOM. Links opened before this update can still be in older log files; revoke them if people who shouldn't open them can read those."),
    ("2026-12-25", "Backups", "Fixed: taking a backup on Amazon S3 or MinIO storage no longer stops the server."),
    ("2026-12-24", "Plugins", "Updates to built-in plugins are offered on their rows in Settings → Plugins, with an Updates tab and Update all; another build of the installed version is offered as Reinstall, no longer as an update to the same version. See [Plugins](plugins.html)."),
    ("2026-12-24", "Plugins", "A plugin's page is split into Overview, Permissions, Places it extends, Screens and events, and Settings, and a plugin that extends many places lists them grouped by kind with a search. See [Plugins](plugins.html)."),
    ("2026-12-24", "Plugins", "While a plugin's page opens, its loading state fills the page, and a plugin can give it the shape of the screen that is coming."),
    ("2026-12-24", "Plugins", "A plugin can ask for an Enterprise licence; its page says when the licence doesn't include it. See [Plugins](plugins.html)."),
    ("2026-12-23", "Mobile", "Fixed: menus stay on the screen on a phone and scroll when they are long, and date and time boxes fit their form on an iPhone."),
    ("2026-12-23", "SBOMs", "**SPDX 3.0** documents (JSON-LD) and SPDX 2 documents written as YAML are read. Fixed: an SPDX tag-value document that lists files lost its described package and its dependency links; the package named by `documentDescribes` was not shown as the subject; CycloneDX components nested under the described component were missed; and files named `.cyclonedx.json` were not taken for SBOMs."),
    ("2026-12-23", "SBOMs", "SBOMs made from lockfiles now read `bun.lock`, `deno.lock`, `pylock.toml`, NuGet's `packages.lock.json` and `gradle.lockfile` too. Fixed: development-only packages of a lockfile shipped inside a package were listed as if installed with it, pnpm lockfiles of version 5 gave wrong versions for packages with peers, and a Poetry, uv or PDM package installed from a git repository or a folder was checked as the PyPI package of the same name."),
    ("2026-12-23", "SBOMs", "An SBOM file that comes with a package can no longer hide its own vulnerabilities: its \"not affected\" and \"fixed\" statements are shown as under investigation with what it said. Statements in SBOMs you upload and in build attestations work as before."),
    ("2026-12-23", "Security", "Hardening against hostile uploads: lockfiles and model cards are read within the same size and memory limits as other content, and a container image layer is measured by what it holds, not by the type it declares, before it is scanned. The scanner and the libraries that read archives and sign-in tokens are updated to their current releases, built with Go 1.27.5."),
    ("2026-12-23", "Storage", "Fixed: on Amazon S3 and MinIO a file larger than 5 GB could not be stored (the upload ended with an error after its last byte), and one larger than about 48 GB ran out of upload parts. Both sizes now work without changing the part size. Parts of uploads that never finished are removed from the bucket after a day."),
    ("2026-12-23", "Storage", "With local disk storage, an upload that says its size is refused at once when the disk has no room for it (`507`, reason `storage_full`), before anything is received."),
    ("2026-12-23", "Docker", "A layer pushed in several chunks is stored chunk by chunk and put together once at the end; before, every chunk rewrote all the chunks before it. A space whose quota is full now refuses a layer before receiving it."),
    ("2026-12-23", "Hugging Face", "Files of 256 MiB and more are uploaded in pieces of 64 MiB when the client offers it (huggingface_hub does): a piece that fails is sent again on its own, not the whole file. Quotas and upload rules are checked with the first piece."),
    ("2026-12-23", "Image scans", "A scan now has a memory limit (`IMAGE_SCAN_MAX_MEMORY`, half of the server's memory by default) and runs at a lower priority than the server, so scanning a large image on a small server no longer slows requests or takes the server down. An image over the limit, or one whose scan stopped the server three times, is not tried again, and the new **Images and packages not scanned** line of the system check counts them."),
    ("2026-12-23", "Install", "The Caddy and nginx examples and the Helm chart's ingress now send package-manager paths (`/v2`, `/v1`, `/repository`, `/terraform`) straight to the server, so image layers and model files of many gigabytes no longer pass through the web app, and the nginx example no longer caps them at 64 MB. The Helm chart scans images up to 3 GiB compressed (was 1 GiB). Existing proxies keep working unchanged."),
    ("2026-12-23", "Uploads", "A server stores at most 64 client uploads at the same time (`ARTIFACT_MAX_CONCURRENT_UPLOADS`). One more waits up to 30 seconds for a free slot, then gets `503` (reason `uploads_busy`) so the client retries, which keeps a burst of uploads from exhausting a small server's memory."),
    ("2026-12-23", "Sign-in", "**Two-step verification**: sign in with your password and a 6-digit code from an authenticator app, with ten recovery codes. Turn it on under your profile's **Security**; administrators can require it for administrators or everyone, with a grace period, under **Settings → Security → Two-step verification**, and remove it for someone who lost their phone (new permission `users:reset_mfa`, or `--reset-mfa` on the server). On every license tier. See [Two-step verification](two-step-verification.html)."),
    ("2026-12-23", "Integrations", "**Test** on a linked installation now notices when the other side no longer accepts the credentials, also on links that act only as each person, and **Change credentials** replaces them without removing the link."),
    ("2026-12-21", "Sign-in", "Fixed: password boxes in Microsoft Edge showed two eye buttons, ours and Edge's own; only ours is shown now."),
    ("2026-12-21", "Phones", "Fixed on phones: **Create** and the help menu no longer run off the left of the screen, and **API tokens** in the menu opens your tokens instead of showing as coming soon."),
    ("2026-12-14", "Reliability", "When the server is stopped or not answering, Depotex now shows **Cannot reach the server** and keeps trying, instead of the setup wizard; this happened behind Caddy or a Kubernetes ingress, which answer for a stopped server themselves. A server whose database is briefly unavailable as it starts no longer starts in setup mode either."),
    ("2026-12-03", "Plugins", "A plugin can add permissions of its own that roles carry: its setup guide and **Details** list each one with where it applies, the roles it suggests and whether it allows changes, for you to approve with its other permissions ([Plugins](plugins.html#permissions))."),
    ("2026-12-02", "Plugins", "A plugin manifest can give the plugin a display name per language (`title`), shown where its screens are grouped instead of the package name ([Plugins](plugins.html))."),
    ("2026-12-02", "Plugins", "Depotex now comes with its plugins built in (the API explorer and the MCP server for AI applications), none installed by default: **Settings → Plugins → Install new → Browse built-in plugins** installs one with a click, then it is set up like any other ([Built-in plugins](plugins.html#built-in-plugins))."),
    ("2026-11-29", "Migration", "The nx2dx migration tool now copies read-only and offline Nexus repositories (finished with `apply --finish`), counts versions already in Depotex by checksum, adds credentials and group changes on a re-run, honours rate limits and no longer stops at unusual file names or missing folders ([Move from Nexus](migrate-from-nexus.html))."),
    ("2026-11-27", "Migration", "New [Move from Nexus](migrate-from-nexus.html) guide for nx2dx, the tool that moves a Nexus Repository 3 installation to Depotex: assessment, plan, repositories and groups, content copy and verification, or Nexus kept behind a Depotex cache; with its limitations and known issues."),
    ("2026-11-26", "Search", "Callers who aren't signed in get a smaller search budget of their own: 30 searches a minute per address, in bursts of 10."),
    ("2026-11-26", "Branding", "A changed application name, brand colour, logo or browser icon now shows within about 30 seconds on servers whose clock paused while they slept (a laptop's Docker, a paused virtual machine); before, the old branding could stay for hours. See [Branding](branding-and-banners.html)."),
    ("2026-11-22", "Database", "The database password can be changed without downtime: `DATABASE_URL` now wins over the saved copy at start, servers fail over to a second login (`DATABASE_URL_STANDBY`) when one is refused, and super admins rotate passwords now or on a schedule under **Settings → Database**. See [Database password](database-credentials.html)."),
    ("2026-11-21", "Clustering", "A server that is refused at start (for example because its storage isn't shared) no longer stays in **Settings → Clustering** as **Left**, and the Statuses help explains Left. See [Clustering](deployment-modes.html#clustering)."),
    ("2026-11-21", "Clustering", "Redis can be added to, changed on or removed from a running installation in **Settings → Clustering → Redis**, with a connection test, so a single server can grow into a cluster. The page shows which servers use Redis and which need a restart. A second server can't join while a server runs without Redis. See [Add Redis to a running installation](deployment-modes.html#add-redis-to-a-running-installation)."),
    ("2026-11-21", "Install", "The Helm chart's MinIO setup job no longer runs out of memory on a fresh install (its memory is now set by `minio.provision.resources`). `prime-secrets.sh init` creates the namespace when it doesn't exist, and the Helm install notes show the version being deployed."),
    ("2026-11-21", "Rate limits", "The **Activity** and **Downloads** tabs of rate limits show people and API tokens by name (a token with its owner), with the key below, instead of ids such as `tok:3`."),
    ("2026-11-20", "Install", "The reverse proxy can send everything under `/api` straight to the server, and the Caddy and nginx examples and the Helm chart's ingress (`ingress.backendPaths`, now `[/api]`) do: API calls no longer use the web app's CPU. The server sets the security headers of API responses itself and refuses API requests over 32 MiB. A proxy that routes only `/api/ws` keeps working. See [Behind a proxy](install.html#behind-a-proxy)."),
    ("2026-11-20", "Security", "The server takes `X-Forwarded-For`, `X-Forwarded-Host`, `X-Forwarded-Proto` and `X-Real-IP` only from the proxies in `TRUSTED_PROXIES` (the same host by default) and removes them from anyone else. If your reverse proxy runs on another host and isn't listed, add it: the system check's new **Forwarded headers** line names an address that was refused."),
    ("2026-11-20", "Performance", "Pages are smaller: each one carried the texts of the screen's area again, and now the browser loads those once and keeps them."),
    ("2026-11-20", "Sign-in", "Links from invitation and password emails now open when the web app passes API calls on: the link's token was dropped on the way, so the page said the link was invalid."),
    ("2026-11-20", "Backups", "Restoring a backup on a new server works when its database user has a different name, as with most managed databases; a failed restore now raises its alert."),
    ("2026-11-20", "Alerts", "An alert sent to a role, such as **System health** for super admins, now appears live only for people with that role; before, everyone with Depotex open saw it pop up until they reloaded the page."),
    ("2026-11-20", "Scheduled jobs", "**Settings → Advanced → Scheduled jobs** shows each job's last outcome after a restart and on every server, whichever server ran the job; it showed only the time, with no outcome, for runs from before the server started or from another server."),
    ("2026-11-20", "Audit log", "Audit log entries for what people do in the web app or with API tokens now record their email, network address and client (browser, CLI or package manager); before, only sign-ins did."),
    ("2026-11-20", "Alerts", "The bell lists and counts alerts sent to your role, such as **System health** for super admins, after a page reload and after you read an alert; until now it left them out until you opened the alerts page."),
    ("2026-11-20", "System check", "The **System health** alert names each check as the system check does, such as **Synced directories (1: Acme LDAP); Disk space on web-1**, in your language (its email in English), instead of internal names like `identity.directories`. On the system check, a check that looked at one thing, such as **Disk space** on a server with one data directory, shows that item and what it found (**/data: Only 37.7 GB free of 270.6 GB (13 %)**) instead of **Free disk space.**"),
    ("2026-11-20", "Rate limits", "**Add override** in **Settings → Security → Rate limits → Overrides** saves the override again; it saved nothing and jumped to the Sign-in tab. Any dialog with its own form inside a settings page now saves only its own form."),
    ("2026-11-20", "Policies", "A policy's **Decisions** tab shows who acted by name and the values the condition checked, such as the sign-in address; erasing a user's personal data clears both from their decisions."),
    ("2026-11-20", "SBOM", "A version's Security tab counts the components its list shows, so a package without dependencies shows **Components 1**, marked **This package**. A component's badge says how many open advisories it has, in the colour of the worst one, which its tooltip names."),
    ("2026-11-20", "npm", "`npm audit` no longer reports a blocked version as also waiting in quarantine: it shows only the block."),
    ("2026-11-20", "Spaces", "A space's **Repositories** and **Members** tabs keep their counts after you save its settings; they disappeared until the page was reloaded."),
    ("2026-11-20", "Vibe artifacts", "The vibepack skill asks for a token with five permissions (`spaces:read`, `spaces:push`, `repo:browse`, `repo:read`, `repo:add`). It no longer asks for `depot:read`, which members can't grant and a push never needed."),
    ("2026-11-20", "Interface", "Counts read right for one: \"1 component\" on the Security tab, \"1 SBOM\", \"1 server running\" in the system check, \"In the group go-all\" for a repository in one group, and \"1 file is hidden because its content is missing\"; the same fix covers counts across every screen, in English and German, and counts of 1,000 or more no longer show \"NaN\" in SBOM and re-inspection notes."),
    ("2026-11-20", "Dashboard", "The administrator dashboard shows the **Cluster** health chip once; it was shown twice to anyone allowed to see the cluster."),
    ("2026-11-20", "Email", "Emails name the product with a capital letter (\"invited you to Depotex\"), unless Branding sets another name."),
    ("2026-11-20", "Setup", "When `FRONTEND_URL` isn't set, the setup and recovery links in the log say to open their path on your own address, since the full link would point at `localhost`; the install guide now lists `FRONTEND_URL`."),
    ("2026-11-20", "Setup", "Unattended setup no longer prints a setup wizard link and key, and no longer warns that the setup file is ignored after its own restart."),
    ("2026-11-20", "Setup", "The Redis URL hint in the setup wizard wraps between words and shows its example addresses as code."),
    ("2026-11-20", "Server", "Server commands no longer print a logger notice before their output (`./server --machine-id` prints only the installation ID)."),
    ("2026-11-20", "Repository groups", "People who aren't admins of a group see its **Members** and **Rules** tabs as text instead of an editor whose controls did nothing. See [Repository groups](repository-groups.html)."),
    ("2026-11-20", "Spaces", "A space's **Repositories**, **Members** and **Quarantine** tab counts change as soon as you create or delete a repository, add or remove a member, or release or block a quarantined version, without reloading the page."),
    ("2026-11-20", "API tokens", "**Profile → API tokens** shows **New token** to everyone signed in, as the API always allowed; it was shown only to super admins."),
    ("2026-11-20", "Branding", "The licence banner goes away as soon as a renewal is applied, and a banner added, changed or deleted in **Settings → Banners** shows in (or leaves) the top of the page at once, instead of up to five minutes later."),
    ("2026-11-20", "Repositories", "Version pages of Go, Helm, NuGet, APT, YUM and Hugging Face packages show what their metadata says on **Overview** (go.mod directives and retractions; Chart.yaml with its maintainers and dependencies; the .nuspec; Debian control and RPM header fields), and cards with nothing to show are no longer drawn."),
    ("2026-11-20", "Repositories", "A Cargo crate's Overview shows its Rust edition, read from Cargo.toml."),
    ("2026-11-20", "Repositories", "NuGet install commands name the package as it was published (`Acme.Tools`, not `acme.tools`), and proxied NuGet versions list their dependencies."),
    ("2026-11-20", "Repositories", "A conda package that is only on a label (such as `dev`) shows install commands for that label's channel."),
    ("2026-11-20", "Repositories", "The version side panel's size and downloads no longer overflow their tiles on long values."),
    ("2026-11-20", "Helm", "A chart's provenance file (`.tgz.prov`) shows as a signature (**Helm provenance**) on the version page when it names that chart's digest."),
    ("2026-11-20", "Terraform", "A provider version's `SHA256SUMS.sig` shows as a PGP signature, not cosign."),
    ("2026-11-20", "Hugging Face", "A model uploaded to a hosted repository shows its files, its model card on Overview and its AI BOM in the artifact browser, not only its commit manifest."),
    ("2026-11-20", "Notifications", "Depotex's vulnerability notifications show the category **New vulnerabilities** instead of an internal id such as `sbom_vuln:249`, in the bell, the notifications list and its category filter (one entry instead of one per SBOM)."),
    ("2026-11-20", "Notifications", "Muted categories are picked from a list of the notifications you've had, by name, instead of typed in. Muting a category now mutes all its notifications (every SBOM, job or page of that kind); a mute saved for one item before still works and can be removed from the list. See [Notifications](alerts.html)."),
    ("2026-11-20", "Notifications", "Administrators pick forced categories from a list under **Settings → Advanced → Alert tuning**; forcing a category forces all its notifications."),
    ("2026-11-20", "Vulnerability data", "The first package of a kind the OSV data files haven't been downloaded for yet (for example the first NuGet package of an installation) shows **Vulnerability check pending** until its advisories arrive, usually within minutes, instead of \"No known vulnerabilities\"; the download starts at once. See [Checking without the internet](sbom.html#checking-without-the-internet)."),
    ("2026-11-20", "SBOM", "An SBOM whose check covered no component (for example a hosted conda package whose dependencies are all version ranges) says **Nothing to check** instead of \"No known vulnerabilities\", on the SBOM, the Security summary and the version's side panel."),
    ("2026-11-20", "SBOM", "SBOMs are numbered from 1 in **Findings** and **Show where** (the first SBOM of a version was \"SBOM 0\")."),
    ("2026-11-20", "Uploads", "The `X-Depotex-Tag` upload header now works through the web address: uploads are tagged, and an unknown tag is refused with 400 `unknown_tag`."),
    ("2026-11-20", "Terraform", "`terraform login` works again through the web address; it failed with \"cannot fetch token: 405\"."),
    ("2026-11-20", "npm", "`npm audit` through a group links a blocked version to the group, the repository you used, instead of whichever member answered first."),
    ("2026-11-20", "Cargo", "`cargo owner --add` with one name says \"added alice as an owner of demo\"."),
    ("2026-11-20", "Rust toolchains", "The rustup setup lines now include your API token in the address, so they work in spaces that need sign-in."),
    ("2026-11-20", "Composer", "`composer audit` through a Packagist proxy or group no longer fails with 503 when none of your packages has an advisory."),
    ("2026-11-20", "RubyGems", "The setup lines sign Bundler and `gem` in with the API token alone, so an email address as your user name no longer breaks them."),
    ("2026-11-20", "RubyGems", "`gem owner` lists owners by email address for the people who may change them, and by name for everyone else, instead of bare user ids."),
    ("2026-11-20", "Conan", "Signing in with an account password says plainly to use an API token instead."),
    ("2026-11-20", "APT", "Uploading a `.deb` that is already stored, to add a distribution, answers with its md5 and sha1 as well as its sha256."),
    ("2026-11-20", "NuGet", "The NuGet setup no longer asks you to paste your token into `nuget.config`: it reads `%DEPOTEX_TOKEN%` from the environment."),
    ("2026-11-20", "YUM", "The YUM setup now works in internal and private spaces: it downloads the `.repo` file with your API token, adds the credentials readable only by root and saves the signing keys for dnf 5; `dnf config-manager` is offered for public spaces."),
    ("2026-11-20", "Conda", "The setup's \"Use … instead\" choices read correctly (\"Use an attestation (trusted publishing) instead\")."),
    ("2026-11-20", "Single sign-on", "A saved Keycloak, Okta, Auth0 or Microsoft Entra ID provider shows its **Domain**, **Realm** or **Tenant ID** again, read from the issuer URL, and changing one of them keeps the others. An issuer URL edited by hand is left alone: the page says to edit it in **Issuer URL**."),
    ("2026-11-20", "Directories", "**Dry run** and **Sync now** on a directory no longer say \"Something went wrong\" when the sync starts: the page says the sync was requested and shows the run when it finishes. Other actions that the server accepts without an answer body no longer show that error either."),
    ("2026-11-20", "Sign-in", "After you are signed out for inactivity or because the session reached its maximum length, the sign-in page says why again, and after signing in you return to the page you were on."),
    ("2026-11-20", "Interface", "Messages that pop up while a dialog is open (such as the result of **Test connection** in **Add upstream**) now show above the dialog and can be closed or acted on. They used to sit behind the dialog's blurred background, unreadable and out of reach."),
    ("2026-11-20", "npm", "New hosted npm repositories show **Allow publishing, never overwrite** under Publishing, which is what npm does: it never replaces a published version. Existing npm repositories keep their setting and their Settings tab explains that npm never replaces a version either way."),
    ("2026-11-20", "Repositories", "A new group in a space with no repositories of its format now says so, with a link to create one, instead of saying they are all members already."),
    ("2026-11-20", "Repositories", "A repository's **Your access** line now leaves out publishing on proxies and read-only repositories, and says **change versions** instead of overwrite where files can't be replaced."),
    ("2026-11-20", "Setup", "A misspelled key in the setup file is now reported by its path and line, with a suggestion, instead of Go internals."),
    ("2026-11-20", "Users", "An invited user's page says their password is still to be chosen from the invitation, instead of saying they sign in through the directory."),
    ("2026-11-20", "Terraform", "A Terraform module's version page shows its module block in the install bar instead of a tarball download."),
    ("2026-11-20", "Browse", "Coverage notes name package types by their display name (Hugging Face, RubyGems, Go) instead of their package URL type (huggingface, gem, golang), and so does the ecosystem filter on **Browse → Components**. A model's version page opens its download on the weights file, not `.gitattributes`, and a Conan reference opens on its latest recipe revision's `conanfile.py`, not a file of an older revision."),
    ("2026-11-20", "Repositories", "The YUM setup steps use the chosen folder's .repo when the repository has one repodata per folder; the root file now says which folders to use. See [YUM](yum.html)."),
    ("2026-11-20", "Browse", "Browse shows a package's highest version, not the last one uploaded, so a backport no longer looks like the newest release. npm packages show the version their `latest` tag names."),
    ("2026-11-20", "SBOM", "A version's SBOM shows the same component count in the side panel, its card and its **Components** list. The card says when the count includes the package or model the SBOM describes."),
    ("2026-11-20", "SBOM", "An application version's SBOM shows the same component count in its header, its **Components** tab and the upload message: the header counted the entries in the file and left out the application's own component."),
    ("2026-11-20", "Rate limits", "Rate limit activity and the dashboard's rate limits card no longer say Redis is unavailable on a single server that runs without Redis. When a configured Redis can't be reached, the Activity tab shows a warning."),
    ("2026-11-20", "Alerts", "Marking a notification read lowers the unread count by one (it dropped by two), and other open windows and tabs show it as read straight away, not only the new count."),
    ("2026-11-20", "YUM", "Signed RPMs show their signature and signing key on the version page, checked against the repository's trusted keys; adding or removing a trusted key checks the packages already stored again. A signed package showed \"No signatures, SBOMs or provenance\"."),
    ("2026-11-20", "Scheduled jobs", "When the filters on Settings → Advanced → Scheduled jobs match no job, the page says so and offers **Clear Filters**, instead of saying no jobs are registered. Its About section now says singleton jobs take a lease in the database (Redis isn't needed for them)."),
    ("2026-11-20", "Backups", "The restore command (`--restore-file`) names the backup file in its summary line, and restores it starts record the file name in their history and audit entry."),
    ("2026-11-20", "Backups", "The restore command stops at once with a clear message when a Depotex server of the installation is still running, instead of waiting with no output; a second server started with the same `INDEX_DIR` stops with a message too."),
    ("2026-11-15", "Repositories", "Go, Maven, PyPI (the Python logo), Cargo (the Rust logo), Composer, Helm and Git LFS repositories show their ecosystem's official logo next to the format's name (Maven and Go, whose logos spell the name, show the logo alone), with a version for dark themes. Other formats keep their generic icon. **Connect an AI agent** shows the Model Context Protocol logo, and the API explorer shows the OpenAPI logo beside its version."),
    ("2026-11-13", "SBOM", "**New since upload** means found by a later check: what an SBOM's first vulnerability check finds no longer reads as new. A package nobody had stored before showed all its findings as new on the first report."),
    ("2026-11-13", "SBOM", "`sbom.vulnerability.resolved` is no longer lost when a server stops in the middle of a vulnerability check: it is raised after the restart, as `sbom.vulnerability.found` already was. Findings that scanner plugins add or take away are delivered the same way."),
    ("2026-11-13", "Automation", "A rule's run now shows **Retrying** while Depotex will try a failed step again, and **Failed** only once it gave up; each finished step is saved at once, so a server stopping in the middle of a run no longer repeats the steps that had finished (a webhook or email sent twice). See [Automation](automation.html)."),
    ("2026-11-13", "Users", "Enabling a disabled user who was invited and never chose a password makes them **Invited** again instead of active without a password; directory sync and SCIM now follow the same rules for disabling and re-enabling people, and neither touches an anonymized account."),
    ("2026-11-13", "APT", "`InRelease` always carries the armor checksum line. Without it, `apt update` could refuse a hosted repository or group with a signature error although the signature was good: about one index in 256 for an RSA 2048 signing key, and every index for an imported RSA 3072 key."),
    ("2026-11-13", "Setup", "Setup never changes an installation that exists: completing it against a database that is already set up (the wizard pointed at one, or **Complete setup** pressed twice) only joins this server to that installation. It used to replace that administrator's password and the saved license and storage settings. See [Setup wizard](setup-wizard.html#a-database-that-is-already-set-up)."),
    ("2026-11-13", "Integrity", "Content an interrupted upload left half-stored while files use it is now judged by the [integrity check](integrity.html) after the upload grace period, instead of being skipped forever: its files are confirmed, or listed as broken."),
    ("2026-11-13", "Directories", "A directory sync or automation run that a stopped server left **Running** is marked failed by the nightly cleanup instead of showing as running forever."),
    ("2026-11-13", "Browse", "Every server now inspects uploaded versions (2 at once each, `INSPECT_WORKERS`), so adding a server adds inspection capacity; before, one server read one version at a time for the whole cluster. Image and package scans run on every server too, one of each kind per server. See [how fast content is read](browse.html#how-fast-content-is-read)."),
    ("2026-11-13", "Browse", "New uploads are inspected ahead of bulk re-inspection and of versions from before an upgrade, and a version you re-inspect from its own page goes first. Scans keep the place in line of the version that asked for them."),
    ("2026-11-13", "System check", "New **Inspection queue** and **Scan queue** checks warn when new uploads or scans wait too long, and `/metrics` reports the queues' size, age and rate (`depotex_inspection_queue_versions`, `depotex_inspections_total`, `depotex_scan_queue_scans` and others)."),
    ("2026-11-13", "Quarantine", "A blocked version whose age rule's time has passed stays **Blocked**, and only that: the quarantine list showed it under Released as well and counted it twice, and Browse could show it as no longer quarantined. Every list, count and package index now decides a version's quarantine state the same way."),
    ("2026-11-13", "Clustering", "A server marked **dead** after a pause or a network break becomes active again by itself with its next heartbeat. It stayed dead in [Settings → Clustering](clustering.html) until it was restarted, although it was serving requests."),
    ("2026-11-13", "Plugins", "Two changes to one plugin at the same moment (an upgrade while someone deactivates it, from any two servers) now run one after the other, and the one decided on an outdated state is refused with a message to reload (`plugin_changed`). An upgrade could turn a plugin back on right after it was deactivated."),
    ("2026-11-13", "Promotion", "A background [promotion](spaces.html#promotion) or metadata rebuild that the job's time limit or a server shutdown interrupts goes back to the queue and runs again within a minute. It used to stay Running for up to an hour first. A promotion that can't finish within 6 hours of its first start fails with `promote_time_limit`."),
    ("2026-11-13", "SBOM", "Vulnerability data sync is sturdier: an advisory the database can't store is skipped and counted on **Settings → Vulnerability data** instead of stopping its ecosystem, two servers checking the same packages no longer fail each other, a slow advisory source can't hold the job past its time limit, and matches found just before a restart still raise `sbom.vulnerability.found` and their alerts afterwards."),
    ("2026-11-13", "SBOM", "With the **OSV API** source, components whose package URL has no version are no longer matched against every advisory of their package. Their findings disappear at the next check, so counts for SBOMs with such components can drop."),
    ("2026-11-12", "SBOM", "Pro: **Browse → Findings** lists the vulnerabilities of every SBOM you can see in one place, filtered by severity, status, format, space, repository and whether a fix exists, and exports them as CSV or JSON (`GET /api/sbom/findings`, `GET /api/sbom/findings/export`). Exports are in the audit log."),
    ("2026-11-12", "SBOM", "Share links can be listed and revoked: **Share link** shows the links an SBOM has, with who made them and how often they were opened, and **Revoke** closes one at once (`GET` and `DELETE …/shares`, event `sbom.share.revoke`). A link is now shown only once, when it is made. Links made before this release stop working at the upgrade: make new ones for the people who still need them."),
    ("2026-11-12", "SBOM", "Vulnerability counts are counted per vulnerability: several advisory records of one CVE (a GHSA and a PYSEC record, for example) are one finding in reports, version counts, policies, alerts and exports, with the records it merges named (`merged` in the API). Expect lower counts for Python packages in particular."),
    ("2026-11-12", "SBOM", "SBOMs Depotex makes from package metadata leave out dependencies that aren't installed with the package (Maven test, provided, system and optional; npm, Composer and RubyGems development; Cargo development and build), say how many were left out (`leftOut`) and show each component's scope (`scope`, also in exports). Stored versions with such dependencies are inspected again after the upgrade, so their counts and policy results can change."),
    ("2026-11-12", "Promotion", "Pro: Terraform provider and module versions, Hugging Face commits and Git LFS objects can be [promoted](spaces.html#promotion) to another repository of their format, without copying their content. A promoted Hugging Face commit becomes the target's `main`, and can come from a proxy once all its files are cached."),
    ("2026-11-12", "Vulnerability data", "Go advisories load again from OSV's data files: one advisory with long non-English text stopped the whole Go download, so Go modules were shown without known vulnerabilities. They are checked again after the next download."),
    ("2026-11-12", "PyPI", "With vulnerability data on (Pro), the JSON API lists a release's known advisories, so `pip-audit` against a Depotex repository reports them."),
    ("2026-11-12", "NuGet", "With vulnerability data on (Pro), package metadata names the known advisories of hosted packages too, so `dotnet list package --vulnerable` reports them."),
    ("2026-11-12", "Hugging Face", "The download link of a commit's file on its version page works (it answered 404)."),
    ("2026-11-12", "Kubernetes", "The Helm chart gives the server pod's `/tmp` 20 GiB (was 8) and no longer lowers the image scan limits, so images up to 4 GiB compressed and 16 GiB unpacked are inspected. The server now knows the limit (`TEMP_SPACE_LIMIT`, set by the chart): a scan or vulnerability data file that doesn't fit waits instead of evicting the pod, and the new system check **Temporary space for scans** warns when a full-size scan can't fit. `backend.scratch.enabled` puts `/tmp` on a volume of its own for larger images. Nodes need 20 GiB of ephemeral storage for the pod, or set `backend.tmpSize` lower together with the scan limits."),
    ("2026-11-12", "Vulnerabilities", "Vulnerability checks are on by default with a Pro license, using OSV's data files, so nothing about your packages leaves the installation. An installation that never saved **Settings → Vulnerability data** starts checking after the upgrade; one that saved its settings keeps them. The new system check **Vulnerability data** warns when checks are off, paused, failing or out of date."),
    ("2026-11-12", "Maven", "New hosted Maven repositories publish once by default: deploying a release file that already exists is refused (`409`), as on Maven Central. Snapshot files and `maven-metadata.xml` are still replaced, and replacing a snapshot needs the Overwrite permission. Existing repositories keep their setting; change it under the repository's **Publishing** setting."),
    ("2026-11-11", "Security", "Files served from repositories can no longer act as the person viewing them: every download carries a sandbox Content-Security-Policy and `X-Content-Type-Options: nosniff`, so an HTML or SVG file opened in a browser runs no scripts and sends no requests. Package managers are unaffected."),
    ("2026-11-11", "Security", "Other people's sign-in details (last sign-in and address, failed attempts, lock and password state, sign-in history, the **Locked** filter) now need the new `users:security` permission, held by organization admins. Members still see who exists; everyone sees their own. API tokens and applications that read sign-in history need the new scope."),
    ("2026-11-11", "Security", "The web app's Content-Security-Policy is enforced by default. `CSP_ENFORCE=false` sends it report-only."),
    ("2026-11-11", "API tokens", "A person's API tokens are refused (401 `password_change_required`) while they must replace a temporary password, and work again once they have."),
    ("2026-11-11", "Quarantine", "A new, re-enabled or widened vulnerable-version rule now also checks the versions already stored, within a few minutes, and handles them as the re-check setting says."),
    ("2026-11-11", "Kubernetes", "The Helm chart gives the server pod's `/tmp` 8 GiB (was 2) and limits container image inspection to images of 1 GiB compressed and 4 GiB unpacked, so inspecting a large image can no longer evict the pod. Raise `IMAGE_SCAN_MAX_BYTES` and `IMAGE_SCAN_MAX_UNPACKED` together with `backend.tmpSize`."),
    ("2026-11-11", "API", "A request whose address contains a NUL byte is answered 400 instead of 500."),
    ("2026-11-09", "Dashboard", "The [dashboard](dashboard.html) is redesigned. Administrators get a line of health chips, six figures (now with vulnerable versions and refused requests), backups, supply-chain security, 14-day traffic, formats in use, cluster and rate-limit cards, and a vulnerable column in the spaces table. Members get their usage, tokens, security in their spaces, watched packages and vibe check-ins. Plugins can add their own cards."),
    ("2026-11-09", "Browse", "**Watch** on a version's page follows its package: watched packages show on your dashboard with their newest version and known vulnerabilities."),
    ("2026-11-09", "Plugins", "Calls to a plugin's MCP server are counted per day and per application (`GET /api/plugins/{name}/endpoint-usage`); the `depotex-mcp` plugin shows them on an **AI agent connections** dashboard card."),
    ("2026-11-09", "Conda", "Hosted conda channels take `rattler-build upload prefix` and `pixi upload prefix` uploads, to the channel or a label, with `--skip-existing`; attestations sent with them (after [trusted publishing](oauth-applications.html#trusted-publishing-for-conda-clients-enterprise), Enterprise) are stored beside the package, checked against the trust roots and shown per build with who signed them and whether they name this channel; the `conda.attestation.verify` event reports each result. See [Upload with rattler-build or pixi](conda.html#upload-with-rattler-build-or-pixi-prefix) and [Attestations](conda.html#attestations)."),
    ("2026-11-09", "Conda", "Hosted conda channels have [notices](conda.html#notices) that `conda notices` and conda's install commands show, set by repository admins in the Settings tab, and serve [channel files for older clients](conda.html#channel-files-for-older-clients): `current_repodata.json` (conda's classic solver), `repodata.json.bz2` and `channeldata.json`."),
    ("2026-11-09", "Conda", "Hosted conda channels have [labels](conda.html#labels) (`…/label/dev`): upload to a label, add or remove labels per build in the browser or the API, and install from a label's channel; and [repodata patches](conda.html#repodata-patches), conda-forge's `patch_instructions.json` per platform folder, that fix dependencies, licences or take builds out of the index without rebuilding packages. During an upgrade, servers still on the previous release list label-only files in the root channel too."),
    ("2026-11-09", "Conan", "`conan upload --force` of a [Conan](conan.html) revision that is already stored brings back a file storage lost, when the client sends the same bytes."),
    ("2026-11-09", "Conan", "A [Conan proxy](conan.html#proxy-repositories) can fetch recipes only, never binaries, from its upstream (**Recipes only** in its Settings tab), so clients build binaries from source, as the Conan client's `remote.recipes_only` does."),
    ("2026-11-09", "Conan", "The system check warns about [Conan proxies](conan.html) whose upstream is still ConanCenter's frozen address `center.conan.io`, naming them, so they can be switched to `https://center2.conan.io`."),
    ("2026-11-09", "Conan", "Conan packages can be [promoted](conan.html#promotion) between repositories without copying their files: a version from the browser with all its revisions, or exactly the revisions of a `conan list --format=json` package list through the API; Conan packages are copied, never moved."),
    ("2026-11-09", "Promotion", "A [background promotion](spaces.html#promotion) needs the Read permission on the whole source repository and the Publish permission on the whole target; with access to some paths only, promote while you wait, where every file is checked against it."),
    ("2026-11-08", "RubyGems", "CI jobs in GitHub Actions publish gems with RubyGems' own `rubygems/configure-rubygems-credentials` action and no stored secret (Enterprise): it exchanges the job's identity token for a key valid for 15 minutes, through an application's [workload identity](oauth-applications.html#workload-identity-no-secret-in-the-pipeline). See [Publish without a stored token](rubygems.html#publish-without-a-stored-token-enterprise)."),
    ("2026-11-08", "RubyGems", "RubyGems proxies can keep versions their upstream yanks listed for lockfiles that pin them, fetch every platform's file of a downloaded version, and proxy registries that serve only the dependency API, such as GitLab; versions yanked upstream are marked in the browser and raise `rubygems.upstream_gem.update`. See [Proxy settings](rubygems.html#proxy-settings)."),
    ("2026-11-08", "RubyGems", "Gems moved from another registry can be [imported with their publish dates](rubygems.html#import-with-publish-dates): each file keeps the date its old registry lists for that exact file, so Bundler's cooldown and quarantine age rules count from the release, not from the move. Dates come from a RubyGems proxy of that registry or from its info files."),
    ("2026-11-08", "RubyGems", "Attestations pushed with `gem push --attestation` are verified against Sigstore, offline, and shown as verified, failed or not verifiable with who signed them; the browser filters by the result, the `rubygems.attestation.verify` event lets automation act on it, and super admins add trust roots in **Settings → Security → Attestation trust**. See [RubyGems attestations](rubygems.html#attestations)."),
    ("2026-11-08", "RubyGems", "RubyGems repositories answer RubyGems.org's search, `api/v1/search.json`, for scripts and tools: hosted and group repositories search their gems, proxies ask their upstream at each search. See [RubyGems repositories](rubygems.html#search-api)."),
    ("2026-11-08", "Conan", "Conan 2 uploads skip files whose content a hosted Conan repository of the same space already holds and you can read, so [promoting a revision](conan.html#uploads-that-skip-known-content) to another repository sends no file bytes; anything else is sent as before."),
    ("2026-11-08", "Conan", "[Cleanup policies](spaces.html#revision-rules) can delete old Conan revisions: keep each reference's newest recipe revisions and each binary's newest package revisions, and delete binaries nobody downloaded for a number of days. The preview lists the revisions a run would delete; deleted revisions can't be restored."),
    ("2026-11-08", "Conan", "Uploading a binary through a Conan group no longer needs `conan upload --force` when another member already has its recipe revision: the member uploads go to copies the recipe revision from it without copying the files' content (from a proxy only when it has cached the whole recipe). See [Conan groups](conan.html#groups)."),
    ("2026-11-08", "SBOM", "OSV malicious-package records (`MAL-…`) are marked **Known malicious** on findings and advisories, and the new **Refuse known malicious packages** policy template refuses or quarantines versions whose SBOM contains one. See [SBOM policies](sbom.html#policies-on-sboms)."),
    ("2026-11-08", "Vulnerability data", "Proxies refuse versions known to be malicious, before passing on a download or serving a cached copy (Pro, **Settings → Vulnerability data → [Malicious packages](sbom.html#malicious-packages)**, set to refuse by default once vulnerability data is on), for npm, PyPI, Maven, Go, Cargo, NuGet, Composer and RubyGems."),
    ("2026-11-08", "Quarantine", "[Vulnerable-version rules](quarantine.html#vulnerable-versions) now also hold known-malicious packages whatever their severity and fix (a new switch, on by default), and a stored version found malicious later is quarantined at once; a version released automatically or before the record arrived that downloads refuse as malicious is listed as **Refused at download** and can be released, and releasing a version with known-malicious records asks you to confirm them."),
    ("2026-11-06", "Alerts", "One problem now sends one **System health** alert instead of a **Cluster health** and a **System check** alert, updated in place as it gets worse, changes or clears, with a daily reminder while it lasts; a new problem the hourly system check finds is checked again two minutes later before it alerts, and a paused server's scheduled jobs get 15 minutes to catch up before they count as overdue. See [Alert tuning](alert-tuning.html#one-alert-per-problem)."),
    ("2026-11-06", "Alert tuning", "New **Settings → Advanced → Alert tuning**: [mute](alert-tuning.html#mute-an-alert) a problem, a check, a server or a whole alert category for a while, until it clears or until removed (with **Mute…** on alerts, the system check and Clustering), turn a check's notifications off or keep only failures, and change how long it waits, how often it reminds and its thresholds (overdue jobs, failed runs, disk space, late heartbeats)."),
    ("2026-11-06", "Block list", "[Block-list rules](blocklist.html#rules), in Settings and in each space's Settings, are shown as a table like the quarantine rules: a switch turns a rule on or off without opening it, and each rule shows what it blocks and its formats."),
    ("2026-11-08", "Conan", "Pro: Conan versions are checked for known vulnerabilities through OSV's advisories for their upstream source code: measured against ConanCenter, 12% of versions (600 of 4,912) get an answer (7% a full check with nothing left undecided), and the rest show [not covered](conan.html#vulnerabilities) with the reason (no OSV record for the project, no usable source link, built from a commit, an advisory whose list of affected releases can't be trusted, and others), never clean."),
    ("2026-11-04", "Policies", "Sign-ins are no longer sometimes refused with \"This action was refused by an extension\" when a server had been idle or its database was briefly slow: servers keep [policies](policies.html#performance) in memory and pick up changes made on other servers within about a second without Redis, and `POLICY_CACHE_TTL` is no longer used."),
    ("2026-11-02", "Quarantine", "[Quarantine rules](quarantine.html#vulnerable-versions) can hold versions with known vulnerabilities of their own the moment a proxy fetches them or they're uploaded (Enterprise, with vulnerability data); proxies leave such versions out of the lists clients resolve from, so ranges pick the fixed version, and a refused download names the advisories and the version that fixes them. Stored versions are judged again when new advisories name them, following the re-check setting, and versions held until checked are released once found clean."),
    ("2026-11-02", "Conan", "Conan archives are checked against each revision's manifest in the background, and a mismatch [quarantines](conan.html#archive-checks) the version; version pages show the recipe's licence, description, homepage, topics and sources, and each binary's integrity, size and package revisions; and SBOMs a package ships under metadata/ appear under Security (C/C++ components, and a package's own SBOM listing only itself, stay not covered)."),
    ("2026-11-02", "Conda", "Pro: conda versions get [SBOMs](conda.html#sboms-and-vulnerabilities) from their dependencies, and packages fetched through proxies of conda-forge, Bioconda and Anaconda's channels are read with Syft, so the Python and CRAN R packages inside them are checked for vulnerabilities; conda packages themselves, Bioconductor and other R packages, and the few C/C++ libraries Syft recognises show as not covered (most C/C++ libraries inside conda packages aren't listed)."),
    ("2026-11-02", "SBOM", "Components of a kind no vulnerability data covers (such as C/C++ Conan packages, conda packages or generic entries) now show as [not covered](sbom.html#vulnerability-data) instead of clean, a version made only of them no longer gets the green check, versions where only some components are covered (for example container images whose SBOMs list generic or GitHub entries) show \"No known vulnerabilities\" without the green check, `sbom.scan.complete` says how many were checked and not covered, and CRAN, Hackage, Swift and Bitnami packages are checked from OSV's data files too."),
    ("2026-11-02", "Conan", "Conan proxies and groups leave blocked versions, and with Hide quarantined versions on the ones quarantine holds, including versions not fetched yet that an age rule would hold by their upstream revision time, out of a version's revisions, its latest revision and search, so a version range such as `[>=1.0 <2]` installs the newest version that passes ([Hidden versions](conan.html#hidden-versions); search looks up the age of at most 50 versions per answer); block-list rules for Conan read Conan version ranges such as `>=1.0 <2`, `~1.2`, `^1.2` and `1.2.*`."),
    ("2026-11-02", "Conda", "Conda proxies and groups leave blocked builds out of the metadata conda, micromamba and pixi solve from, and, with Hide quarantined versions on, the builds quarantine holds, including ones not fetched yet that an age rule would hold by when the proxy first saw them, so clients pick the newest build that passes ([Hidden versions](conda.html#hidden-versions)); block-list rules for conda read conda version specs such as `1.8.*`, `=1.8` and `1.8|1.9`, and existing conda rules are now read the conda way (`<2.3` also covers `2.3rc1`), while Maven ranges such as `(1.0,2.0)` keep their meaning."),
    ("2026-11-01", "Promotion", "Pro: [promote](spaces.html#promotion) versions to another repository of their format, in the same space or another, by id or by tag, copied or moved (the source keeps them in its trash), from a tag's Promote button, a version's menu, the API, in the background for up to 5000 versions, or by an AI agent's promote_version tool; works for every format that takes browser uploads and for Docker images, and a policy can require tags first."),
    ("2026-11-01", "Tags", "Pro: spaces have [tags](spaces.html#tags) with a description and attributes to put on versions from the Tags tab, the API or CI uploads (the X-Depotex-Tag header); tags show on version pages and in search results, and cleanup policies can keep tagged versions."),
    ("2026-11-01", "Repositories", "A repository's Metadata card checks or repairs what it serves to clients against its stored files (index files, package lists, manifest records), and Settings → Repositories does it for every repository or every one of a format; [Rebuild metadata](spaces.html#rebuild-metadata)."),
    ("2026-11-01", "Cleanup", "Versions a cleanup policy removed can be restored from the space's new [Trash](spaces.html#trash) tab or purged for good at once, and a policy's last run can be undone in one step."),
    ("2026-11-01", "Proxy repositories", "A proxy's Proxy cache card has Re-check now, which makes it ask its upstream again for everything it cached, and lists the remembered \"not found\" answers so you can forget one, a folder or all of them; see [Re-check with the upstream](spaces.html#re-check-with-the-upstream)."),
    ("2026-10-29", "Clustering", "Jobs that repeat at an interval (system check, vulnerability sync, quarantine expiry and others) now run on one server per interval instead of on every server of a cluster."),
    ("2026-10-29", "Performance", "Many uploads at once into one space no longer wait for each other: in a cluster of three servers, uploads are about 60% faster and their slowest responses about 2.5 times quicker."),
    ("2026-10-29", "Installation", "Pool settings in `DATABASE_URL` (`pool_max_conns` and the other `pool_` options) no longer make setup and upgrades fail with \"unrecognized configuration parameter\"."),
    ("2026-10-29", "Block list", "In a cluster, a block list's dry run (Check) now includes a rule saved on another server a moment ago, instead of up to 5 seconds later."),
    ("2026-10-26", "Conan", "Conan proxy repositories (Pro): a proxy caches ConanCenter (with the new ConanCenter upstream preset), an Artifactory or conan_server remote or another Depotex, on its own or in a group, checks each revision's manifest against its revision ID before keeping it, and keeps revisions installable after the upstream removes them; new Conan proxies follow Settings → Security → Proxy checksums."),
    ("2026-10-25", "Repository groups", "A group's largest upload now also applies to uploads sent without their size (chunked): they are refused once they pass it, with nothing stored."),
    ("2026-10-25", "Conan", "Conan groups: one remote for Conan 2 over several repositories, with revisions, binaries and search merged from the members and conan upload routed by the group's write rules (when a binary's recipe revision is in another member, the refusal names it and conan upload --force completes the upload); a recipe name any hosted member has hides upstream recipes of that name, for downloads too (on by default, in the group's Conan settings)."),
    ("2026-10-25", "Conan", "Conan repositories: hosted repositories for Conan 2 (2.0 or later) take recipe revisions and their binaries from conan upload (a revision appears complete when its manifest arrives, and uploading it again with --force keeps it), sign in with an API token as the password, answer install, list, search, download and remove with revisions and metadata files, and show each version's recipe revisions and binaries in the browser, where a revision can be deleted."),
    ("2026-10-25", "RubyGems", "RubyGems group repositories: one address for hosted gems and RubyGems.org, with hosted names shadowing upstream ones, pushes routed to a hosted member, and Bundler downloading only what changed"),
    ("2026-10-25", "RubyGems", "Proxy repositories of RubyGems.org and other gem registries (Pro): Bundler and gem install through them, each .gem checked against the registry's SHA-256 (new proxies follow Settings → Security → Proxy checksums), quarantine age rules judged by each version's publish date, and hidden versions left out of what Bundler resolves"),
    ("2026-10-25", "Block list", "Version ranges are read in each format's own syntax where it has one, so a rule for RubyGems takes requirements such as ~> 1.2 or >= 1.0, < 2 and reads them as gem and Bundler do, and a range is kept as you type it (Maven-style ranges, and spaces inside a version, are still saved without spaces)."),
    ("2026-10-25", "Conda", "Conda groups: one channel for conda, micromamba and pixi over hosted channels and proxies, with sharded and whole repodata merged from the members and uploads from rattler-build routed by the group's write rules; hosted package names hide upstream packages of the same name, for downloads too (on by default); and conda proxies also serve an upstream channel whose repodata.json points its packages at another address."),
    ("2026-10-24", "RubyGems", "Hosted RubyGems repositories, on every license tier: gem push and rake release (a version RubyGems counts as one already pushed, such as 1.0.0 after 1.0, is refused as on RubyGems.org, and pushing a gem again restores its file when the integrity check found it missing), installs with Bundler and gem, platform builds as files of one version, gem yank per platform, gem owner (owners listed by email address, user name or id, each of which --remove takes) and reserved gem names, and .gem files in the upload form."),
    ("2026-10-24", "Conda", "Conda channels: hosted repositories take .conda and .tar.bz2 packages from rattler-build, curl or the web (a rerun upload of the same file passes), serve repodata and, when turned on, sharded repodata to conda, micromamba and pixi, and can yank builds; proxy repositories (Pro) cache conda-forge, Bioconda or another channel, fetching only files the upstream lists and checking each against its sha256; new conda proxies follow Settings → Security → Proxy checksums."),
    ("2026-10-23", "Vibe artifacts", "Enterprise: gems a Gemfile.lock locks for a platform (such as nokogiri 1.16.8-x86_64-linux) are checked at their version, so vulnerabilities fixed in that version no longer show on check-ins, gems.locked files are read too, and check-ins already pushed are read again in the background after the upgrade (with several servers, re-inspect vibe repositories once every server runs this version)."),
    ("2026-10-23", "API tokens", "Package managers can send an API token as the user name with an empty password (Bundler's token-only setting), and an OAuth access token on its own with no scheme, so a CI job can publish with the access token it gets through workload identity."),
    ("2026-10-23", "Proxy repositories", "Settings → Security has a Proxy checksums switch (on by default, PROXY_STRICT_CHECKSUMS until saved) that proxy repositories set to the new Checksums value Use the Security setting follow: on, a file whose checksum doesn't match the upstream's is refused; off, it is served with a warning; repositories set to Strict, Warn or Off keep their own setting, and a repository's settings show what Use the Security setting means at the moment."),
    ("2026-10-23", "Policies", "The Compliance tab of a policy on depot.repository.create now sees each existing repository's type, space, upstream and proxy checksum setting, so a condition such as payload.type == \"proxy\" && payload.checksum_policy != \"strict\" lists the proxy repositories that aren't Strict."),
    ("2026-10-23", "APT and YUM", "Generated indexes now carry Last-Modified and answer an unchanged If-Modified-Since with 304, so apt-get update no longer downloads an unchanged index again."),
    ("2026-10-23", "Repositories", "The Browse format filter and the block-list, quarantine and cleanup rule dialogs list formats in the order the API does (Terraform, Composer and Hugging Face move), and a repository's Largest artifact setting explains that, left empty, the format's own limit applies when it is smaller than the installation's, and that a limit set there replaces both."),
    ("2026-10-23", "Browse", "A version with several files, such as wheels and a source archive or a jar and its POM, has a File picker on its page that Download, the curl command and the checksums follow, and the AI tools' download link lists the version's files to choose from."),
    ("2026-10-22", "Performance", "Each server keeps spaces, repositories, roles, access grants and repository settings in memory and drops them as soon as they change on any server, so a download reads the database twice instead of eight times; READ_CACHE_ENABLED=false turns this off on a server."),
    ("2026-10-17", "Plugins", "Connect an AI agent in the profile menu has a Vibepack skill tab to download the agent skill and see how to use it, and plugin screens can offer a .zip from their package to download."),
    ("2026-10-17", "Vibe artifacts", "Enterprise: the vibepack skill connects an AI agent with the Depotex AI tools or a saved API token, asks for the project's name, status and other details before its first save, and offers screenshots, captured pages or mock-ups; its script saves a check-in from a terminal without an agent, asking the same questions step by step."),
    ("2026-10-14", "Quarantine", "Enterprise: quarantined versions can be blocked (kept, and refused from then on) or deleted and blocked, in their repository, their space or every space, for one version or every version of the name; repository admins get a Quarantine tab for their repository."),
    ("2026-10-14", "Block list", "Block-list rules now refuse uploads and proxy caching of the versions they match too, and rules made from quarantine also refuse their files' content under any name."),
    ("2026-10-14", "Vibe artifacts", "Enterprise: check-ins record what must keep working, the environment they need and whether their tests passed; the project page offers the last passing check-in to go back to, and milestones can be named or renamed from the Vibe browser."),
    ("2026-10-14", "Vibe artifacts", "Enterprise: Settings can let pushes with secrets or hidden characters through as high findings, and download the typosquat check's popular-package list from an address you set, daily or on demand, falling back to the built-in list."),
    ("2026-10-14", "Vibe artifacts", "Enterprise: every push is checked: secrets and hidden characters in AI instruction files refuse it, and packages that don't exist or are new, open database rules, lockfile vulnerabilities and risky code show as findings on the check-in's new Findings tab."),
    ("2026-10-14", "Vibe artifacts", "Enterprise: AI coding tools can search, pull, compare and publish vibe projects through the Depotex AI tools (MCP); every publish answers with the check-in's link in the Vibe browser."),
    ("2026-10-14", "Vibe artifacts", "Enterprise: the Vibe browser searches projects, milestones, what changed and screenshot captions, with project and check-in pages, a timeline, a screenshot wall and a zip download of each check-in."),
    ("2026-10-13", "Vibe artifacts", "Enterprise: vibe artifact repositories hold projects pushed as numbered check-ins with files and screenshots; every push answers with a link to the check-in in the Vibe browser."),
    ("2026-10-13", "Vibe artifacts", "Enterprise: turn on vibe artifacts in Settings → Repositories → Vibe artifacts to add the Vibe browser to the menu, beside Browse."),
]

PAGES = [
    ("install", dict(
        label="Install Depotex", title="Install Depotex", icon="rocket",
        desc="Start the server, the setup key, the reverse proxy and package-link addresses",
        keywords=["install", "setup", "wizard", "first run", "bootstrap", "proxy", "nginx", "caddy", "websocket", "help", "support", "version", "footer", "about", "early access"],
        blocks=[
            NOTE("Depotex isn't released yet. Early adopters: [contact us for access](../../support.html?tool=depotex&type=access) to get the server and a license."),
            P("Depotex is a self-hosted platform. It needs PostgreSQL. Redis is optional for a single node and required for a cluster. On Kubernetes, use the container images and the [Helm chart](helm-chart.html); see also [Docker & Kubernetes](kubernetes.html). Before you start, [plan the installation](install-planning.html): sizing, the database, storage and the address people will use."),
            H("First boot"),
            P("Set `DATABASE_URL`, `CONFIG_ENCRYPTION_KEY` and `FRONTEND_URL` (the address people open, such as `https://depotex.example.com`), then start the server. After the first boot the database URL is saved encrypted on the node, so later boots only need the encryption key."),
            H("The setup key"),
            P("A fresh installation starts in setup mode and prints a one-time setup key in its log, in a line like `open the setup wizard … setup_url=https://…/setup?token=…`. Open that URL: setup only proceeds with the key, so nobody else who can reach the server can take it over before you do. The page removes the key from the address bar as soon as it has read it and keeps it only for that browser tab, so it doesn't stay in your history; reloading the tab keeps working, a new tab needs the link again."),
            P("The link is built from `FRONTEND_URL`. Without it the server prints `http://localhost:3000/…` and says to open the path (`setup_path=/setup?token=…`, in the same line) on your own address instead."),
            P("The key changes each time the server restarts. Set `SETUP_TOKEN` to choose it yourself, for example when several nodes share the setup."),
            H("Setup wizard"),
            SHOT("setup-wizard.png", "The setup wizard's first step: the installation ID to request a license with, and the license"),
            P("The wizard asks for the license, the PostgreSQL connection, storage, the optional Redis cache and the first administrator, in that order. Each step is described, with screenshots, in [Setup wizard](setup-wizard.html). To bring back a lost installation, its last step offers **Restore from a backup** (see [Backups → Disaster recovery](backups.html#disaster-recovery))."),
            P("Credentials entered in the wizard are stored encrypted in the database, not in environment variables."),
            NOTE("`CONFIG_ENCRYPTION_KEY` is required on every start and protects every stored credential. Use a long random value (for example `openssl rand -base64 32`) and keep it somewhere safe: without it the installation cannot start. To keep it in AWS Secrets Manager or Azure Key Vault, see [Encryption key](encryption-key.html)."),
            H("Unattended setup"),
            P("To set up without the wizard (scripts, containers, configuration management), describe the installation in a YAML file and pass it at first start with `--setup-config`. The file, every key and the Helm chart's equivalent are in [Set up without the UI](headless-setup.html)."),
            CODE("chmod 600 setup.yaml\nCONFIG_ENCRYPTION_KEY=... ADMIN_PASSWORD=... ./server --setup-config setup.yaml"),
            H("Behind a proxy"),
            P("Set `TRUSTED_PROXIES` to the addresses of your load balancer and any other proxy in front of Depotex (IPs or CIDRs, comma-separated). The default trusts only the same host. Client addresses are used for IP allowlists, [rate limits](rate-limits.html) and audit logs: without the right setting, everyone behind the proxy shares one address and one budget."),
            P("**Tell the web frontend a proxy is in front.** Set `FRONTEND_BEHIND_PROXY=true` on the web frontend when a reverse proxy or load balancer in front of it sets `X-Forwarded-For`, `X-Forwarded-Host` and `X-Forwarded-Proto` (Caddy does by default, the nginx example below does, as do Kubernetes ingress controllers and cloud load balancers). The frontend then passes them on to the server. Without it the frontend ignores them, because anyone who reaches its port directly could send their own: every browser then counts as one address for rate limits, the sign-in lockout and the audit log, and repository addresses in package metadata (npm, PyPI) are built from the `Host` header the browser sent. The [Helm chart](kubernetes.html) sets it when its ingress is enabled."),
            WARN("With `FRONTEND_BEHIND_PROXY=true`, only the proxy may reach the frontend's port (3000 by default): a client that reaches it directly can choose the address Depotex sees."),
            P("**Route the API to the server.** Everything under `/api` is answered by the server: the API the pages call, and the WebSocket at `/api/ws` that delivers alerts at once. Have the proxy in front of Depotex send `/api` (and paths under it) straight to the backend with WebSocket upgrades allowed, and everything else to the frontend:"),
            TABLE(["Path", "Goes to", "Notes"], [
                ["`/api`, `/api/…`", "Backend (port 8080 by default)", "Allow the WebSocket upgrade; keep idle connections open for at least an hour; no body limit of the proxy's own"],
                ["`/v2`, `/v2/…`, `/v1/…`, `/repository/…`, `/terraform/…`, `/.well-known/terraform.json`", "Backend", "Package-manager traffic. No body limit and no buffering of the proxy's own; allow an hour for a request. Recommended: the frontend passes these on too when they reach it, but every byte then goes through the web app"],
                ["Everything else", "Frontend (port 3000 by default)", "Pages, scripts and styles"],
            ]),
            CODE("""# Caddy
depotex.example.com {
    encode zstd gzip
    @api path /api /api/*
    reverse_proxy @api 127.0.0.1:8080
    @packages path /v2 /v2/* /v1/* /repository/* /terraform/* /.well-known/terraform.json
    reverse_proxy @packages 127.0.0.1:8080
    reverse_proxy 127.0.0.1:3000
}

# nginx (inside server { … })
gzip on;
gzip_proxied any;
gzip_types application/json application/javascript text/css text/plain image/svg+xml;
location /api/ {
    proxy_pass http://127.0.0.1:8080;
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection $connection_upgrade;  # map $http_upgrade $connection_upgrade { default upgrade; '' ''; } in http { … }
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    proxy_read_timeout 1h;        # live connections stay open
    client_max_body_size 0;       # the server applies its own limits
    proxy_request_buffering off;
}
location ~ ^/(v2|v1|repository|terraform)/ {   # package managers: image layers, model files
    proxy_pass http://127.0.0.1:8080;
    proxy_http_version 1.1;
    proxy_set_header Connection "";
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
    client_max_body_size 0;       # each repository has its own size limit
    proxy_request_buffering off;  # nothing is written to the proxy's disk on the way in…
    proxy_buffering off;          # …or on the way out
    proxy_max_temp_file_size 0;
    proxy_read_timeout 1h;        # a large upload is checked and stored after its last byte
    proxy_send_timeout 1h;
}
location / {
    proxy_pass http://127.0.0.1:3000;
    proxy_set_header Host $host;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    proxy_set_header X-Forwarded-Host $host;
    proxy_set_header X-Forwarded-Proto $scheme;
}"""),
            P("The server sets the security headers of API responses itself and refuses requests that are too large, so it is safe to reach this way. It doesn't compress: turn compression on at the proxy, as in the examples. Cloud load balancers (AWS ALB, Azure Application Gateway, Google Cloud Load Balancing) pass WebSockets through; add a path rule for `/api/*` to the backend and raise the idle timeout. The [Helm chart](kubernetes.html)'s ingress routes `/api` this way by default."),
            P("**Large uploads and downloads.** A Docker layer of a few gigabytes or a model file of tens of gigabytes is one request to `/v2` or `/repository`. Send those paths to the backend as above: the server reads and stores them as a stream, so its memory doesn't grow with the file's size. A proxy that buffers request bodies, caps their size (nginx's default is 1 MB) or times out while the server checks and stores the file after its last byte is the usual reason a large push fails. A request can last as long as the upload takes, plus the time to move the file into place: allow an hour."),
            P("The web frontend can pass API calls on too, and does when a request for `/api` reaches it, so an installation without this route keeps working. Two things differ then: WebSockets can't pass, so alerts refresh every 30 seconds and the system check shows a **Live updates** warning unless at least `/api/ws` is routed to the backend; and every call uses the frontend's CPU as well as the server's."),
            P("A proxy on another host than the server must be in the server's `TRUSTED_PROXIES`: the server removes `X-Forwarded-For`, `X-Forwarded-Host`, `X-Forwarded-Proto` and `X-Real-IP` from any sender that isn't listed. The system check's **Forwarded headers** line on each server says when that happened and from which address."),
            P("**Request size.** The server refuses API requests (`/api`) larger than 32 MiB with `413 payload_too_large`, the largest it takes there: an SBOM upload (`BROWSE_GUARD_MAX_SBOM`). Uploads to repositories, from the browser or a package manager, and vulnerability data bundles aren't limited this way. API requests that go through the web frontend are checked there first, against `FRONTEND_API_BODY_LIMIT` bytes (default `33554432`, 32 MiB); raise it with `BROWSE_GUARD_MAX_SBOM`, or when `PLUGIN_MAX_PACKAGE_SIZE` goes above 31 MiB. Under `/api`, let the proxy take bodies of any size (nginx: `client_max_body_size 0` in that location) and leave the limits to the server; elsewhere it must allow your largest package upload."),
            H("After an update"),
            P("When Depotex is updated, pages people already have open notice within a few minutes, or as soon as they return to the tab, and show **A new version is available** with **Reload** and **Later**. Nothing reloads on its own, so unsaved work isn't lost. During a rolling upgrade of several servers the message appears once the new version is serving. Proxies and CDNs must not cache the `/app-version` address. It answers anyone, signed in or not, with the build identifier of the running frontend; that is intended (open pages compare it) and it tells nothing else about the installation."),
            H("Addresses in package links"),
            P("Package managers get links from Depotex (npm tarballs, NuGet and Cargo addresses, Composer and Terraform metadata, the gem links in RubyGems' JSON API, yum `.repo` files and more) that use the address they reached it at, so a CI runner on an internal name and a laptop on the public one each get links that work for them. That address comes from the request, which a client can forge."),
            P("Under **Settings → General**, list **Other addresses clients use** (a host or host:port per line, such as `depotex.internal` or `10.0.0.5:8080`), then turn on **Package links use only these addresses**. From then on a request at any address that isn't the Depotex address or listed gets links to the Depotex address. The switch is off until you turn it on, needs the Depotex address saved first and the `settings:write` permission, and applies on every server within seconds."),
            SHOT("settings-general-addresses.png", "Settings → General: the Depotex address, other addresses clients use, and the package links switch"),
            WARN("List every address your tools use before turning the switch on: a client at an address that isn't listed gets links to the Depotex address, which an isolated network may not reach. The page warns when the address you're using isn't listed."),
            NOTE("Depotex needs its own host name: it can't be served under a path such as `https://tools.example.com/depotex/`."),
            H("Security headers"),
            P("Pages are served with security headers (frames from other sites are refused, the referrer is trimmed, HSTS). A Content-Security-Policy is enforced on every page; violations are logged by the frontend as `[csp]` lines (`CSP_ENFORCE=false` sends it report-only, blocking nothing). Files downloaded from repositories carry their own sandbox policy and `nosniff`: an HTML or SVG file someone uploaded, opened in a browser, runs no scripts and can't use your session."),
            H("Help menu and footer"),
            P("Once signed in, everyone has a **?** (Help) menu at the top of every page and a footer at the bottom:"),
            TABLE(["Where", "What"], [
                ["**? menu**", "**Documentation**, **Getting started**, **What's new**, **Send feedback**, **Report a bug**, **Contact support**, and **About**"],
                ["**About**", "The version, build, build date and which server answered; **Copy details** copies them, with the page and browser, for a support request"],
                ["**Footer**", "On the left, the version, build and the server that answered the page (with several servers it can change between pages), whether Depotex runs as a cluster or a single server, and a button that copies these details for a support request. On the right, the Documentation, What's new, Support and Report a bug links your administrators set, the language (when more than one is installed), and a switch between the light, dark and high-contrast themes."],
            ]),
            P("Neither is shown on the sign-in page. When **Report a bug** or **Contact support** is an email address, the new message already holds the version and server details."),
            P("**Point the links elsewhere.** Under **Settings → General → Help menu** (`settings:write`, every license tier) set each link to an `https://` address or a `mailto:` email address, for example your own wiki or service desk. Leave a link empty to hide its item, and **Reset to defaults** to go back. Changes raise the `site.help.update` event."),
        ])),

    ("recovery", dict(
        label="Recovery Mode", title="Recovery Mode", icon="shield",
        desc="What happens when an installed server can't start, and how to fix it",
        keywords=["recovery", "troubleshooting", "startup", "database", "redis", "license", "encryption key"],
        blocks=[
            P("If an installed server can't start — the database is down, the encryption key is wrong, storage is unreachable, the Redis URL can't be read, the license no longer matches — it doesn't just exit. It starts in recovery mode, finds what's wrong, and shows you how to fix it."),
            H("Open the recovery page"),
            P("The server log shows a line like `open the recovery page … recovery_url=https://…/recovery?token=…`. Open that URL. It is built from `FRONTEND_URL`: when that isn't set, the link starts with `http://localhost:3000`, so open the line's `recovery_path` (`/recovery?token=…`) on your own address instead. The key keeps the diagnostics private; set `RECOVERY_TOKEN` to choose it. Like the setup key, it is removed from the address bar once the page has read it."),
            H("What it checks"),
            TABLE(["Check", "Common causes"], [
                ["Bootstrap file", "The server was started with a different CONFIG_ENCRYPTION_KEY, or the file is damaged"],
                ["Database connection", "PostgreSQL is down or unreachable, every credential the server holds is refused (the password changed: put the new one in `DATABASE_URL` and restart, see [Database password](database-credentials.html)), or the URL points at another installation's database"],
                ["Database schema", "An upgrade's migration failed partway"],
                ["Stored configuration", "Wrong encryption key, or the wrong database"],
                ["Redis", "Redis is down or moved"],
                ["File storage", "Directory not writable, bucket missing, credentials expired"],
                ["License", "Expired, or issued for another installation ID (the server moved)"],
            ]),
            H("Fixing it"),
            P("Each failed check lists ways to fix it. Some can be applied from the page — entering a new database or Redis URL, applying a new license, or running without Redis on a single node. The server tests the change, saves it encrypted, and restarts; the page reloads when it's back."),
            WARN("Recovery never changes data on its own. Repairs such as fixing a failed migration are described, not performed — take a backup first."),
            NOTE("The server only enters recovery mode on a machine that was already set up. A brand-new installation always starts the setup wizard."),
        ])),
    ("deployment-modes", dict(
        label="Single Node &amp; Cluster", title="Single Node &amp; Cluster", icon="grid",
        desc="Run Depotex on one node or many with the same features",
        keywords=["cluster", "single node", "redis", "high availability", "scaling"],
        blocks=[
            P("Every Depotex feature works the same on one node or many. What changes is how the nodes coordinate. On Kubernetes, the Helm chart runs the server as a StatefulSet and scales it with `backend.replicas`: see [Docker & Kubernetes](kubernetes.html#clustering)."),
            TABLE(["", "Single node", "Cluster"], [
                ["License", "Standard or higher", "Pro or higher"],
                ["PostgreSQL", "Required", "Required, shared by all nodes"],
                ["Redis", "Optional", "Required, shared by all nodes"],
                ["Storage", "Any backend", "S3, MinIO, Azure, or a shared volume"],
                ["Nodes", "1", "Up to the license limit"],
            ]),
            H("Redis"),
            P("Give Redis as a URL in the setup wizard, the unattended setup file (`cache.redis_url`) or, on a running installation, in **Settings → Clustering → Redis** (see [Add Redis to a running installation](#add-redis-to-a-running-installation)). The recovery page can change it too when a server can't start. Depotex supports three kinds:"),
            TABLE(["Kind", "URL"], [
                ["One server", "`redis://:password@redis.internal:6379/0`, or `rediss://` for TLS"],
                ["Sentinel group", "`redis+sentinel://:password@s1:26379?master_name=mymaster&addr=s2:26379&addr=s3:26379`: Depotex follows the primary when Sentinel fails over"],
                ["Redis Cluster", "`redis+cluster://:password@n1:6379?addr=n2:6379&addr=n3:6379`: every shard is used"],
            ]),
            UL([
                "Each kind takes TLS (`rediss`, `rediss+sentinel`, `rediss+cluster`), a private certificate authority (`ca_file=/path/ca.pem`) and Redis ACL users (`user:password@`).",
                "Redis coordinates; PostgreSQL keeps the records. If Redis becomes unavailable, Depotex keeps working: each server counts [rate limits](rate-limits.html#redis-and-clusters) on its own, sign-in keeps working (sessions are kept in PostgreSQL, so a sign-out made while Redis is away still holds when it returns), scheduled jobs keep running once per cluster and a leader is still elected (both are coordinated in PostgreSQL), live updates (the alert bell, job status) and search changes still reach every server through PostgreSQL, and changes reach other servers within 30 seconds instead of at once. It logs one warning when Redis goes and one message when it returns. A server that starts while Redis is down starts anyway, after waiting 10 seconds for it, and connects once Redis answers; the recovery page lists an unreachable Redis as a warning.",
                "A failover can lose the last few writes to Redis; results stay correct because PostgreSQL holds the records.",
            ]),
            H("Add Redis to a running installation"),
            P("An installation set up without Redis runs on one server. To grow it into a cluster, add Redis first. Super admins do it on **Settings → Clustering**, in the **Redis** card:"),
            STEPS([
                "Open Settings → Clustering|The **Redis** card says **Not set up** and lists the servers that are running, each with **No Redis**. On a Standard license the card is below the upgrade prompt: a single server may use Redis too.",
                "Select Set up Redis|Enter the Redis URL (one server, Sentinel or Redis Cluster, as in the table above). Put the password in the URL or in **Password**.",
                "Select Test connection|Depotex connects to every server the URL names. It says **Connected**, or why not: the URL can't be used, Redis refused the user name or password, or Redis can't be reached from this server. Nothing is saved yet.",
                "Select Save|The URL is tested again and saved, encrypted, with the rest of the setup configuration.",
                "Restart the server|A server starts using Redis when it restarts. Until then the card marks it **Restart needed**. After the restart it shows **Uses Redis**.",
                "Start the next server|Once every running server shows **Uses Redis**, start the second server with the same database and shared storage. A server can't join while another one runs without Redis: it stops with an error that says what to do (add Redis, or restart the server that still runs without it).",
            ]),
            SHOT("clustering-redis-card.png", "Settings → Clustering → Redis: Redis saved, the running server marked Restart needed"),
            UL([
                "**Change** works the same way. The saved password is never shown: the form shows the URL without it, and leaving **Password** empty keeps it (for Sentinel, the Sentinels' `sentinel_password` is kept too). Each server shows **Restart needed** until it restarts with the new setting; the card checks again every 15 seconds until none does.",
                "Changing to a different Redis while several servers run splits the cluster until every server has restarted: restarted servers use the new Redis, the others the old one, so live updates and rate limits aren't shared between the two groups for that time. The form says so. Restart the servers one after another without a pause, or change Redis while one server runs.",
                "**Remove** forgets the URL, so the server runs without Redis after its next restart. It is only offered while one server runs: a cluster needs Redis.",
                "Why a restart: rate limits, live updates, caches and server stats are connected to Redis when a server starts. A restart switches all of them at once, cleanly, on each server in turn.",
                "Each change raises `cluster.redis.update` (before and after; the before-event can be refused by a policy or plugin). It carries the Redis servers the URL points at and whether credentials changed, never the URL's password. Changes are in the audit log as `redis:update`, `redis:remove` and `redis:test`.",
            ]),
            TABLE(["Permission", "Who has it", "Allows"], [
                ["`redis:admin`", "Super admins only", "Seeing, testing, adding, changing and removing Redis in Settings → Clustering"],
            ]),
            H("Database connections"),
            P("Each server opens up to `pool_max_conns` connections to PostgreSQL (by default 4, or the number of CPUs if that is more). Set it in `DATABASE_URL`, for example `postgres://depotex:…@db:5432/depotex?pool_max_conns=25`. In a cluster every server opens its own, so keep the number of servers × `pool_max_conns`, plus room for maintenance, under PostgreSQL's `max_connections` (100 by default)."),
            H("Read cache"),
            P("Each server keeps what most requests look up, such as spaces, repositories, roles, access grants, upload rules, quota limits and repository settings, in its own memory. PostgreSQL tells every server the moment one of these changes, from any server, and each server also checks for changes every second, so a change applies everywhere almost at once. Redis is not needed for this, and it works the same when Redis is down."),
            P("Whether an API token is valid, sessions and storage used against a quota are never kept in memory: revoking a token or disabling a person takes effect on every server at once. A server that can't check for changes for three check intervals (3 seconds by default) stops using what it kept and reads the database until checking works again."),
            TABLE(["Variable", "Default", "Meaning"], [
                ["`READ_CACHE_ENABLED`", "`true`", "`false` turns the read cache off on this server: every request reads the database. Use it if you suspect a server is showing an old setting."],
                ["`READ_CACHE_CHECK_INTERVAL`", "`1s`", "How often a server checks for changes in case it missed a notice (up to `1m`)"],
                ["`READ_CACHE_MAX_AGE`", "`5m`", "The longest a server uses something it read, whatever the checks say (`1s` to `1h`)"],
                ["`READ_CACHE_MAX_ENTRIES`", "`20000`", "How many items each kind of lookup keeps per server"],
            ]),
            H("Clustering"),
            P("Nodes register themselves, send heartbeats, and elect a leader. **Settings → Clustering** lists every node in a table: status (the leader has a crown), [health](system-check.html#cluster-health), name and machine ID, version, CPU, memory, uptime and last heartbeat. **Cluster health** above the table sums up every server's latest self-check, with **View server** for each thing that needs attention. Select a node to open its identity, resources and recent events below its row, and rename it with the pencil (Pro). A node that stops responding gets a red notice above the table saying how many heartbeats it missed, with **View node**. How clustering works and the environment variables that tune it are explained below the table."),
            TABLE(["Status", "Meaning"], [
                ["**active**", "Running."],
                ["**draining**", "Shutting down: finishing its work before it stops."],
                ["**left**", "Shut down cleanly. Removed from the list after a day (`CLUSTER_DEAD_NODE_TTL`); a server that starts again with the same identity becomes active again."],
                ["**dead**", "Stopped sending heartbeats (30 seconds by default, longer for the leader) without shutting down cleanly. A server that was only paused or cut off from the database (a long stall, a network break) becomes **active** again by itself with its next heartbeat; one that stays dead is removed after a day."],
            ]),
            P("A server whose start is refused after it registered, for example because its storage isn't the cluster's shared storage, is not listed as **left**: it never served. A new server is taken off the list again. A server that ran before goes back to how it was listed before that start (one that had crashed shows as **dead**), and its recent events show **Start refused**. The server's own log says why it was refused."),
            P("**Statuses** under How clustering works explains each status, and the configuration list includes `CLUSTER_DEAD_NODE_TTL`, which removes dead and left servers from the list."),
            SHOT("clustering-statuses-help.png", "Settings → Clustering, How clustering works: the Statuses list with Left, and the configuration variables"),
            P("When the server showing the page can't reach Redis, a notice above the table says since when, and what still works. Each node's CPU and memory come live over Redis; until it is back, other nodes show the values they last saved (every minute), and their details say when that was. The [system check](system-check.html) lists Redis as a warning on each server that can't reach it."),
            SHOT("clustering-redis-degraded.png", "Settings → Clustering while Redis can't be reached: the notice above the node table"),
        ])),

    *KUBERNETES,
    *DASHBOARD,
    *SEARCH,
    *PROFILE,
    *SPACES,
    *GROUPS,
    *FORMATS,
    *BROWSE,
    *UPSTREAMS,
    *REPO_SETTINGS,
    *STORAGE,
    *DATABASE,
    *TWO_STEP,
    *ENCRYPTION_KEY,
    *MIGRATE,
    *BACKUPS,
    *INTEGRITY,
    *QUARANTINE,
    *BLOCKLIST,
    *VIBE,
    *SBOM,
    *DIRECTORIES,
    *SSO,
    *OAUTH,
    *BRANDING,
    *LOGGING,
    *SYSTEM_CHECK,
    *ALERT_TUNING,
    *EMAIL,
    *SCHEDULER,
    *ALERTS,
    *EVENTS,
    *POLICIES,
    *AUTOMATION,
    *PLUGINS,
    *RATE_LIMITS,
    ("repositories", dict(
        label="Repositories", title="Repositories", icon="briefcase",
        desc="Create and manage artifact repositories",
        keywords=["repositories", "artifacts", "maven", "npm", "pypi", "python", "pip", "docker", "raw", "hosted", "proxy", "group"],
        blocks=[
            P("A repository holds artifacts of one format and belongs to a [space](spaces.html). Its address is `/repository/<space>/<repository>/`, so the name only has to be unique within its space. There are three types: **hosted** (stores what is published to it), **proxy** (fetches from an upstream such as Maven Central and keeps a copy; Pro license or higher) and **group** (combines repositories of the format behind one address; see [Repository groups](repository-groups.html))."),
            H("Create a repository"),
            STEPS([
                "Open the space|Choose **Spaces** in the sidebar, open the space and its **Repositories** tab.",
                "Select New repository|You need the space's **Maintainer** or **Owner** role, or to be a super admin.",
                "Enter a name|2–64 characters: lowercase letters, digits, dots, underscores or hyphens, starting with a letter or digit. It is part of every artifact address and can't be changed later. Format names (`npm`, `maven`, …) are reserved: `/repository/<space>/<format>/` is the space's universal address for that format.",
                "Pick a format and a type|Only the formats the space allows are offered (see [Supported formats](formats.html)); the format can't be changed later. A proxy repository also needs an upstream from the space's list; a group needs its members, in the order they're asked, and the member uploads go to, and can become the space's universal address for the format.",
                "Add a description|optional.",
                "Select Create repository|It appears in the list and can be used at once.",
            ]),
            P("A repository opens on **Browse**, with its address, setup instructions for its package manager and its contents; **Versions**, **Settings** and **Access** are beside it. See [Spaces → Repositories](spaces.html#repositories) for settings, access, upload rules and cleanup."),
            H("Every repository"),
            P("**Repositories** in the sidebar (super admins) lists every repository of the installation, grouped by space: its format, type, whether it can be published to and overwritten, and when it last changed. Filter by format, type, space or name; **Browse** opens a repository in the [artifact browser](browse.html), **Open space** opens its space."),
            SHOT("repositories-list.png", "Repositories: every repository, grouped by space, for administrators"),
            H("Delete a repository"),
            P("Choose the bin next to a repository, in its space or in the list above, and confirm. The repository disappears at once, on every server: nobody can browse, download from or publish to it, and a group it belongs to leaves it out. It isn't gone yet: it is kept, with everything in it, so a super admin can restore it."),
            H("Restore a deleted repository"),
            P("Super admins find deleted repositories under **Settings → Repositories → Deleted repositories**: each with its space, format and type, when and by whom it was deleted, when it will be removed for good, and how many versions and how much storage it holds."),
            SHOT("settings-deleted-repositories.png", "Settings → Deleted repositories: two deleted repositories, each with Restore and Delete permanently"),
            UL([
                "**Restore** brings the repository back as it was: its files and versions, its settings, the roles people had on it and its place in groups. It is refused when the space no longer allows the repository's format (add the format to the space first), or when a proxy repository's upstream is no longer on the space's list.",
                "**Delete permanently** removes it now instead of waiting, and frees its storage. This can't be undone.",
            ]),
            P("A deleted repository is removed for good 7 days after it was deleted, by the Deleted Repositories job (Settings → Scheduler; change `retention_days` there to keep them longer or shorter). Until then:"),
            UL([
                "it keeps its name: a new repository can't take the name until the old one is restored or removed;",
                "its storage still counts against its space's quota;",
                "its space can't be deleted, and an upstream it uses can't be deleted. Both say deleted repositories still hold them: restore them or delete them permanently first.",
            ]),
            TABLE(["Permission", "Who has it", "Allows"], [
                ["`depot:write`", "Super admins", "See, restore and permanently delete deleted repositories"],
            ]),
            H("Permissions"),
            TABLE(["Permission", "Who has it", "Allows"], [
                ["`spaces:repos:write`", "Space Maintainer and Owner", "Create, change and delete the space's repositories"],
                ["`depot:read`", "Super admins", "See every repository of the installation"],
                ["`depot:write`", "Super admins", "Delete any repository from the list of every repository"],
            ]),
            P("Creating a repository raises the `depot.repository.create` event, so a [policy](policies.html) can restrict names or formats (the **Allowed repository formats** template)."),
        ])),
    ("licensing", dict(
        label="Licensing", title="Licensing", icon="shield",
        desc="License tiers, installation ID and updating a license",
        keywords=["license", "tier", "installation id", "entitlements", "trial", "renewal", "buy", "pricing", "contact"],
        blocks=[
            P("A Depotex license is a signed file bound to the installation's ID. Its tier decides which features are available; it can also cap how many people may sign in and how many servers may run."),
            H("Tiers"),
            TABLE(["Tier", "Adds, for example"], [
                ["**Standard**", "Spaces with hosted and group repositories in every format, the artifact browser, users and groups, backups, email and viewing scheduled jobs"],
                ["**Pro**", "Proxy repositories, [tags](spaces.html#tags) and [promotion](spaces.html#promotion), clustering (several servers), the [system check](system-check.html), the audit log, [policies](policies.html), [automation](automation.html), [plugins](plugins.html), API token IP allowlists and rotation"],
                ["**Enterprise**", "[Single sign-on](single-sign-on.html), [quarantine](quarantine.html), the [block list](blocklist.html), [branding](branding-and-banners.html), [vibe artifacts](vibe-artifacts.html) and managing everyone's API tokens"],
            ]),
            P("Each feature's page says which tier it needs. A feature the license doesn't cover shows what it would need instead of its settings, and its API answers `402 license_required`."),
            P("**Settings → Application → Licensing** (the `licenses:admin` permission) shows the license at a glance: its tier and status, who it's issued to, when it expires, and how many users and servers are in use against its limits (amber from 80%, red at the limit). Below are the features it turns on, its license ID, and the installation ID to quote when requesting a new license (**Copy** puts it on the clipboard)."),
            P("Super admins see a banner at the top when the license expires within 30 days (information, then a warning in the last 14 days and a problem in the last 7), is in its grace period, has expired or isn't valid; its **Update license** button takes you to the update section. `LICENSE_BANNER_DAYS` changes the 30 days (`0` turns the banner off)."),
            H("Get a license"),
            NOTE("Depotex isn't released yet. Early adopters: [contact us for access](../../support.html?tool=depotex&type=access), and we'll send the server and a license."),
            P("To get a license, a trial or a renewal, or to change your tier, user limit or server limit, contact us through [vectored.dev/#contact](https://vectored.dev/#contact) or email [support@vectored.dev](mailto:support@vectored.dev). Include:"),
            TABLE(["What", "Where to find it"], [
                ["**Installation ID**", "The setup wizard's License step (**Copy installation ID**), **Settings → Application → Licensing**, or `./server --machine-id` on the machine that will set Depotex up (on Kubernetes, `prime-secrets.sh installation-id`: see [Install with Helm](helm-chart.html)). A cluster has one ID: every server shares the one it was set up with."],
                ["**Licensee**", "The organization name to show on the license"],
                ["**Tier**", "Standard, Pro or Enterprise (see [Tiers](#tiers))"],
                ["**Users and servers**", "How many people will sign in, and how many servers will run (1 for a single server)"],
                ["**Term**", "Start date and length, or the license ID you are renewing"],
                ["**Contact**", "Who receives the license and renewal reminders"],
            ]),
            P("You receive a license file (`.json`). Apply it in the setup wizard on a new installation, in the setup file or Helm values for an [unattended setup](headless-setup.html), or under **Update license** below on a running one."),
            NOTE("The installation ID is saved in the database when Depotex is set up, so adding servers or moving them to new machines with the same database keeps it. A new installation (a new database, including one you restore a backup into) has its own ID and needs a license for it: request it before you move."),
            H("When a license expires"),
            UL([
                "**Grace period:** a license can allow some days of grace after its expiry date. Everything keeps working; the page and the banner say how many days ago it expired.",
                "**After the grace period**, or with a license that isn't valid (issued for another installation ID, damaged), Depotex only answers sign-in, health checks and the license itself: every other page, API call and package download is refused with `402 license_required` until a valid license is applied. Nothing is deleted.",
                "Apply the renewal as below; it takes effect at once, without a restart.",
            ]),
            H("Updating the license"),
            SHOT("licensing.png", "Settings → Application → Licensing: the license, its features and IDs, and the update section"),
            STEPS([
                "Load the new license|Under **Update license**, select **Upload .json file** (or drop the file on it), or open **Paste the license instead**, paste it and select **Check license**.",
                "Compare|Depotex checks the signature and that the license was issued for this installation, then shows the current and the new license side by side. Changed rows are highlighted, with notes such as how much later it expires, a user or server limit below what's in use now, or features it adds or removes.",
                "Apply|Select **Apply license**, or **Cancel** to keep the current one. The page shows the new license at once.",
            ]),
        ])),

    ("api-tokens", dict(
        label="API Tokens", title="API Tokens", icon="link",
        desc="Scoped tokens for automation and integrations",
        keywords=["api", "token", "automation", "ip allowlist", "rate limit"],
        blocks=[
            P("API tokens let scripts, package managers and integrations call Depotex without a browser session. Each token belongs to a person, carries a chosen set of their permissions, can expire, can be limited to some network addresses, and has its own rate limit. For applications acting for many people, see [OAuth applications](oauth-applications.html)."),
            SHOT("api-tokens.png", "Profile → API tokens: your tokens and your rate limits"),
            H("Create a token"),
            STEPS([
                "Open your API tokens|Open the profile menu (your initials, top right) and choose **API tokens**.",
                "Select New token|Above the list of your tokens. The form opens in place.",
                "Name it|Up to 128 characters, for example `CI/CD pipeline`.",
                "Choose when it expires|7, 30, 60, 90, 180 or 365 days, or never; the form shows the date. An organization policy can set a shorter maximum.",
                "Optionally, start from a template|**Read only**, **CI and release pipeline**, **Vibe pack** (what the vibepack skill needs to check in and pull vibe projects), **Security review**, **Space admin** or **All API access** (marked *Broad access*). A template only fills the permission list, with the permissions you hold; change it as you like.",
                "Choose its permissions|Grouped by what they're about; filter by name, open a group, or tick a group to take all of it. Only permissions you hold yourself are offered.",
                "Optionally, limit where it's used from|Up to 20 IP addresses or ranges (CIDR). Pro license or higher.",
                "Select Create token|Copy the token now: it starts with `dpt_` and is shown only once, above your tokens. Depotex keeps only a hash of it.",
            ]),
            SHOT("profile-api-token-create.png", "Profile → API tokens → New token: expiration, templates and permissions"),
            H("Use a token"),
            P("Send it as a bearer token. Tools that only know user names and passwords (Maven, pip, curl `-u`) can send it as the password, with any user name, or as the user name with an empty password, which is what Bundler sends when its setting holds only a token. Tools that send a key with no scheme, such as Cargo, send the token on its own."),
            CODE('curl -H "Authorization: Bearer $DEPOTEX_TOKEN" https://depotex.example.com/api/spaces\ncurl -u ci:$DEPOTEX_TOKEN https://depotex.example.com/repository/platform/tools/scripts/bootstrap.sh\ncurl -u "$DEPOTEX_TOKEN:" https://depotex.example.com/repository/platform/tools/scripts/bootstrap.sh'),
            P("An [OAuth access token](oauth-applications.html) (`dpo_at_…`), such as the one a CI job gets through workload identity, can be sent in each of these ways too. A token given as the user name counts only when the password is empty: next to a password that isn't a token, the request counts as having no credentials."),
            H("Rotate and revoke"),
            UL([
                "**Rotate** gives the token a new secret. The old one keeps working for 60 seconds, so a pipeline can switch without failing. Pro license or higher.",
                "**Revoke** (the bin) stops a token at once, after you confirm it in the row.",
                "Each person may have 25 active tokens unless the organization policy says otherwise.",
            ]),
            H("API description"),
            P("`GET /api/openapi.json` answers an OpenAPI 3.1 description of every `/api` route this server serves, for anyone signed in (with a token or the web app's session). It is built from the running code, so it always matches the server's version. Each operation says what it does, the permission (`x-permission`) and licence tier (`x-tier`) it needs, its error reasons (`x-reasons`), and its request and response bodies; routes not described yet are listed with `x-undocumented`. Routes that answer with a secret, such as creating a token, are marked `x-returns-secret`. Package-format routes (`/repository/…`) aren't in it: each format's page shows its client setup."),
            CODE('curl -H "Authorization: Bearer $DEPOTEX_TOKEN" https://depotex.example.com/api/openapi.json > depotex-openapi.json'),
            H("Rate limits"),
            UL([
                "Each token has its own budget on the API, set by the license: 1,000 requests a minute on Standard, 5,000 on Pro, 10,000 on Enterprise. All of one person's tokens together may make twice that (2,000 / 10,000 / 20,000). Package downloads and uploads have their own, larger budget (20,000 a minute).",
                "A token's requests don't use up its owner's budget in the browser.",
                "Administrators can give one token, or everyone in a role or organization, a different budget: the gauge button on a token, or [Rate limits](rate-limits.html#overrides).",
                "**Profile → API tokens → Your rate limits** shows your budgets.",
                "A token that was never issued counts as a failed sign-in for the address that sent it, however it was sent, so guessing tokens is refused after 20 tries in 15 minutes.",
            ]),
            H("What a token can do"),
            UL([
                "A token can only be given permissions its owner already has. The permission list when creating a token shows every permission you can give, including repository, space and upstream permissions (hover one for what it allows). A permission name Depotex doesn't know is refused.",
                "A token used to create another token can only give it permissions it has itself.",
                "A token never does more than its owner can do right now. If the owner's role is reduced, their tokens lose the extra permissions immediately.",
                "If the owner is suspended or deactivated, their tokens stop working.",
            ]),
            H("Organization policy"),
            P("With an Enterprise license, administrators with `api_tokens:admin` can set, through the API (`GET`/`PUT /api/admin/tokens/policy`), the longest a new token may live, how many active tokens each person may have, and permissions no token may carry; and list or revoke every token in the organization (`GET /api/admin/tokens`, `DELETE /api/admin/tokens/{id}`). A [policy](policies.html) can also limit tokens on every tier from Pro: the **Maximum API token lifetime**, **Keep permissions out of API tokens** and **API tokens need an IP allowlist** templates."),
            H("IP allowlists behind a proxy"),
            P("If Depotex runs behind a load balancer or reverse proxy, list every proxy in `TRUSTED_PROXIES` so the allowlist sees the real client address. Forwarding headers from anyone else are removed, and the [system check](system-check.html) says so."),
        ])),

    ("changelog", dict(
        label="Changelog", title="Changelog", icon="history",
        desc="What each release of Depotex includes, newest first",
        keywords=["changelog", "release notes", "whats new"],
        blocks=[
            *([H("Since the initial release"), TABLE(["Date", "Feature", "Change"], [list(row) for row in CHANGELOG])] if CHANGELOG else []),
            H("Initial release"),
            P("The first release of Depotex: a self-hosted artifact repository that runs on a single server or as a cluster, with the same features either way. Later releases are listed above this one as they ship."),
            TABLE(["Area", "What's included"], [
                ["Package formats", "[Maven](maven.html), [npm](npm.html), [PyPI](pypi.html), [Docker and OCI images](docker.html), [Helm](helm.html), [Go](go.html), [NuGet](nuget.html), [Cargo](cargo.html), [APT](apt.html), [YUM](yum.html), [Terraform and OpenTofu](terraform.html), [Hugging Face](huggingface.html), [Git LFS](git-lfs.html), [Composer](composer.html) and [raw files](raw.html), each working with its standard client for downloading and publishing."],
                ["Repositories", "Hosted repositories; [proxy repositories](upstreams.html) that cache Maven Central, npm, PyPI, Docker Hub, internal mirrors or another Depotex; [group repositories](repository-groups.html) that combine them behind one address, with a universal address per format in every space. Write policies, upload rules, cleanup policies, storage quotas and uploads from the browser. Deleted repositories can be restored for 7 days. New spaces start with a default storage quota (50 GB, set in Settings → Repositories)."],
                ["Spaces and access", "[Spaces](spaces.html) that are private, internal or public, with Viewer, Developer, Maintainer and Owner roles for people, groups and service accounts, per-repository access and content selectors."],
                ["Browsing and search", "The [artifact browser](browse.html): search across every repository you can see, filters, a tree per repository, and a page per version with install commands, files, checksums, dependencies and security status. [Search](search.html) from the top of every page (Ctrl+K or /) for the spaces, repositories, artifacts, settings, people and groups you can open."],
                ["SBOMs and vulnerabilities", "[SBOMs](sbom.html) in SPDX and CycloneDX, stored with artifacts, uploaded for applications from CI, or made by Depotex from package metadata or a lockfile the package ships, for Maven (with parent POMs), npm, PyPI, Go, Cargo, NuGet and Composer, and read from container images with Syft (Pro); operating system packages checked per distribution release, including those in APT and YUM repositories once their release is set; coverage scores that say how much of each version could be checked (Pro); first-seen dates, \"new since upload\" and a fix-it checklist with the upgrade command; a Security tab that sums up a version (vulnerabilities, coverage or why there is none, re-check), then cards for each SBOM with its downloads and exports; re-checks that alert instead of quarantining, or quarantine after a grace period; malformed SBOMs listed as unreadable instead of quarantined; completeness scores, each vulnerability explained in place (its weakness by name, the CVSS vector in plain words, the affected versions of every release line and the fix for yours, its description), component search everywhere, vulnerability data from OSV (asked online, or downloaded and matched inside the installation, or uploaded for installations with no internet), scanner plugins whose findings merge with OSV's and count in policies, SBOMs packed inside wheels, NuGet packages and Java archives, re-check and re-inspect on request for a version, a repository or everything, VEX assessments, AI BOMs for models and datasets, and export and sharing."],
                ["Supply-chain controls", "[Quarantine](quarantine.html) rules and manual holds, the [block list](blocklist.html), [integrity checks](integrity.html) of every stored file, and automatic quarantine of unsafe package metadata."],
                ["Policies, automation and plugins", "[Policies](policies.html) that block, warn about or adjust actions, from templates or your own conditions, with dry runs, exemptions and compliance scans; [automation](automation.html) rules that send alerts, webhooks and emails on [events](events.html); signed [plugins](plugins.html), including MCP servers for AI applications and an API explorer."],
                ["Users and sign-in", "[Directories](users-and-directories.html): Local, LDAP, Active Directory, Microsoft Entra ID, Google Workspace and SCIM; [single sign-on](single-sign-on.html) with OpenID Connect and SAML; [your profile settings](profile.html) (avatar, theme and language: English or German, notifications, password, sessions, tokens and connected apps); invitations and password resets by email, profile pictures in every list of people (`profiles:view`), sessions and timeouts, CAPTCHA, lockout after failed attempts, anonymous access, and GDPR data export and anonymization."],
                ["Applications and tokens", "[OAuth applications](oauth-applications.html) with consent, device sign-in for command-line tools, service accounts and workload identity for CI; [API tokens](api-tokens.html) with permissions, templates to start from, expiry, IP allowlists and rotation; [rate limits](rate-limits.html), overrides and download quotas."],
                ["Notifications", "In-app [alerts](alerts.html) with the bell, a notifications page and preferences; [email](email.html) through SMTP providers or the Amazon SES API with an IAM role; [banners](branding-and-banners.html) for announcements, with an optional title."],
                ["Administration", "The [dashboard](dashboard.html), the [system check](system-check.html) and cluster health, [scheduled jobs](scheduler.html), log levels, log files and exports, the [audit log](logging-and-audit.html), profiling, Prometheus [metrics](monitoring.html), [branding](branding-and-banners.html) per theme and your own help links."],
                ["Backups and recovery", "[Backups](backups.html) on a schedule or on demand, encrypted, kept on a separate target, checked and test-restored; restore into a new installation from the setup wizard; [recovery mode](recovery.html) when an installed server can't start."],
                ["Installation", "A [setup wizard](install.html) or an unattended setup file; [container images and a Helm chart](kubernetes.html); a [single server or a cluster](deployment-modes.html) with Redis as one server, Sentinel or Redis Cluster; [storage](storage.html) on a local disk, S3 (with IAM roles), MinIO or Azure Blob."],
            ]),
        ])),
]

# The user guide's start page and the admin guide's own pages (guides.py says
# which guide and folder each page is in).
PAGES = QUICKSTART + PAGES + ADMIN + ACCESS + SETUP + HELM + ENV_VARS + HELP + ADVISORIES_PAGE + THREAT_PAGES
