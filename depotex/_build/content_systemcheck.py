"""System check page. Keep in step with libs/platform/systemcheck and the
modules' HealthChecks in the depotex repo."""
from engine import H, P, UL, TABLE, NOTE, WARN, STEPS, SHOT

SYSTEM_CHECK = [
    ("system-check", dict(
        label="System Check", title="System Check", icon="shield",
        desc="Check the database, Redis, storage, email, directories, identity providers, license, servers, jobs and event delivery, with alerts when something breaks, and each server's health every minute",
        keywords=["system check", "health check", "integrity", "connectivity", "latency", "monitoring", "status", "diagnostics", "disk space", "certificate expiry", "cluster health", "node health"],
        blocks=[
            H("Overview"),
            P("The system check tests that Depotex and everything it depends on work, and how long each answers: the database, Redis, file storage, the mail server, synced directories, identity providers, the license, every server of a cluster, scheduled jobs and the delivery of events to policies, automation and plugins. It runs every hour and whenever you select **Run now**, and tells administrators when something gets worse or recovers. Pro license or higher; the `settings:write` permission (super admins)."),
            SHOT("system-check.png", "Settings → System check: what needs attention and every check's result"),
            P("Open it under **Settings → Advanced → System check**. The top of the page shows the overall result of the run (all checks pass, how many need a look, or how many problems) with its time and how many checks are OK, warnings and problems. Beside it, a strip of bars shows the last 12 runs, oldest to newest: short and green when everything passed, tall and amber or red when something didn't. Select a bar to see that run, and **Back to the latest run** to return."),
            P("**Needs attention** lists every warning and problem first, problems on top, with where it happened (shared services or a server) and a button to the settings that fix it, such as **Open Email settings**. **Shared services** lists the checks made once for the whole installation; select a row for its details. **Each server** shows the checks every server makes side by side, one column per server; select a cell for that server's details. A check that looked at one thing shows that item and what it found, such as **/data: Only 37.7 GB free of 270.6 GB (13 %)** for **Disk space** on a server with one data directory; a check of several things (several directories, several identity providers) shows its summary and lists each one when you select it. While a run is in progress, servers that haven't reported yet show **Running**."),

            H("What is checked"),
            TABLE(["Check", "Warning", "Problem"], [
                ["Database", "Slow to answer", "Unreachable, or a migration stopped half way"],
                ["License", "Expires within 30 days, 90 % of seats used, or in the grace period", "Expired, invalid or missing"],
                ["Servers", "A server stopped or stopped reporting, or servers run different versions", ""],
                ["Redis (each server)", "Slow", "Unreachable from that server"],
                ["File storage (each server)", "Slow", "Can't write or read back a test file"],
                ["Artifact storage integrity", "Broken files, or the last integrity check failed, was skipped or is over a week old", "—"],
                ["ConanCenter address", "A [Conan proxy](conan.html) still uses ConanCenter's frozen address `center.conan.io` (the first ten are named, as space/repository): switch its upstream to `https://center2.conan.io`", ""],
                ["Backup target (each server)", "Backups are kept in the installation's own storage (see [Backups](backups.html#backup-target))", "The backup target can't be reached, its marker is wrong, or a test file can't be written and read back"],
                ["Test restores", "The last test restore failed, or none passed in 15 days (Enterprise)", ""],
                ["Database credentials (each server)", "A credential the server holds is refused or points at another installation's database, or its environment holds an out-of-date password (see [Database password](database-credentials.html))", ""],
                ["Database password rotation", "The last rotation was given up, or the schedule is more than a day overdue", ""],
                ["Shared storage (each server)", "Not checked yet", "The server's storage doesn't hold this installation's storage ID: not the cluster's shared storage, or another installation's (see [Storage](storage.html))"],
                ["Disk space (each server)", "Less than 15 % free where logs are written (changeable in [Alert tuning](alert-tuning.html))", "Less than 5 % free"],
                ["Mail server", "Slow", "Can't connect, secure the connection or sign in (nothing is sent)"],
                ["Email queue", "Messages failed in the last 24 hours", "Most messages failed"],
                ["Synced directories", "The last sync failed or was blocked", "A directory can't be reached or read"],
                ["Identity providers", "A SAML signing certificate expires within 30 days", "Discovery or metadata can't be read, or the certificate expired"],
                ["Scheduled jobs", "A job's last run failed, or it's overdue: later than 10 minutes or two of its own intervals, whichever is longer (not in the first 15 minutes after the server was paused)", "A job failed three times in a row (all three changeable in [Alert tuning](alert-tuning.html))"],
                ["Event delivery", "Deliveries late or failed for good in the last 24 hours", "More than 100 deliveries late"],
                ["Audit log (each server)", "Entries waiting to be written", "Entries were lost"],
                ["Log file (each server)", "", "The log file can't be written"],
                ["Inspection queue", "New uploads have waited longer than 15 minutes to be read (changeable under the check's settings). Until a version is inspected, its SBOMs, findings and policy checks are missing. Add a server or raise `INSPECT_WORKERS`; see [how fast content is read](browse.html#how-fast-content-is-read). Bulk re-inspection may take as long as it takes and only shows as a number", ""],
                ["Scan queue (Pro)", "An image or package scan has waited longer than two hours (changeable under the check's settings). Each server runs one scan of each kind at a time: add a server, and check that the scan jobs are on and the temporary directory has room", ""],
                ["Images and packages not scanned (Pro)", "In the last 7 days, scans ended without a result: the image or package is larger than the scan limits (`IMAGE_SCAN_MAX_BYTES`, `IMAGE_SCAN_MAX_UNPACKED`), its scan needed more memory than a scan may use (`IMAGE_SCAN_MAX_MEMORY`), or the server stopped each of the three times it scanned it. Those versions are stored and served, but have no SBOM from a scan. Raise the limit or give the server more memory, then choose **Re-inspect SBOMs** on the versions", ""],
                ["Temporary space for scans (each server)", "The temporary directory is smaller than one full-size image or package scan (`IMAGE_SCAN_MAX_BYTES` + `IMAGE_SCAN_MAX_UNPACKED`): scans that don't fit wait. Give it more room or lower the two limits", ""],
                ["Vulnerability data (Pro)", "Checks are turned off or paused, the last update failed, or the data is older than two re-check periods (change the number under the check's settings). Opens **Settings → Vulnerability data**", ""],
                ["Live updates", "Browsers can't open live updates through the Depotex address: the reverse proxy doesn't route `/api/ws` to the backend (alerts then refresh every 30 seconds). See Getting Started → Behind a proxy", ""],
                ["Forwarded headers (each server)", "The server removed `X-Forwarded-For`, `X-Forwarded-Host` or `X-Forwarded-Proto` from requests in the last 15 minutes, because the sender isn't in `TRUSTED_PROXIES`; the line names the latest address. If it is your reverse proxy or the web app, add it to `TRUSTED_PROXIES` and restart the server: until then everyone behind it shares one address for rate limits and the sign-in lockout, and links may name the wrong host. If it isn't, make sure only your proxy can reach the server's port", ""],
                ["Secure cookies (each server)", "`AUTH_COOKIE_SECURE=false` while Depotex is reached at an address other than localhost, so session cookies could travel over plain HTTP. Serve Depotex over HTTPS (or terminate TLS in a reverse proxy in front of it) and remove the setting", ""],
                ["Server clock (each server)", "The server's clock is more than 30 seconds from the database's: right codes from authenticator apps may be refused there ([two-step verification](two-step-verification.html)). Turn on time synchronization (NTP)"],
            ]),
            SHOT("system-check-inspection-queue.png", "System check with new uploads waiting for inspection: the Inspection queue warning, and the Inspection queue and Scan queue lines under Shared services"),
            P("A check that doesn't answer within its time limit (usually 20 seconds) counts as a problem. A server that doesn't report within five minutes is marked as not reporting."),

            H("Notifications"),
            P("Under **Notifications** at the bottom of the page, choose an in-app alert and/or email (email must be set up), for super admins and/or organization admins (with a notification on, choose at least one), then **Save** in the bar that appears at the bottom. The system check and cluster health share one **System health** alert: you're told when a problem appears (a new one is checked again two minutes later first, so a blip doesn't alert), when it gets worse or changes, once a day while it stays, and once when everything is OK again. The alert lists the checks by the names this page uses, in your language, with the items and servers involved, such as **Synced directories (1: Acme LDAP); Disk space on web-1**; it shows on the bell of everyone it is sent to, after a page reload too. Each run raises `system.check.completed` and each change `system.check.changed`, so [automation](automation.html) can also send a webhook to your chat or paging tool."),
            SHOT("system-check-health-alert.png", "A System health alert in the bell, naming each check with its items and server"),
            P("To mute a problem, select **Mute…** beside it under **Needs attention** or on the alert. To turn a check's notifications off, keep only its failures, or change its thresholds, use [Alert tuning](alert-tuning.html)."),
            STEPS([
                "Run it once|Open **Settings → Advanced → System check** and select **Run now**. Results appear within seconds; other servers add theirs within a minute.",
                "Fix what's red|Open **Details** for the error, fix the cause (for example the mail password), and run again.",
                "Choose notifications|Tick **In-app alert** and/or **Email** and the roles, then **Save**.",
                "Adjust the schedule (optional)|Change the `system-check` job under **Settings → Advanced → Scheduled jobs**, or set `SYSTEM_CHECK_INTERVAL`.",
            ]),
            NOTE("Runs are kept for 30 days. The check never sends email, syncs directories or changes data; it only connects, signs in and reads."),

            H("Cluster health"),
            P("Besides the hourly run, every server checks itself every minute and reports to the others, and once a minute Depotex decides one health status for the whole installation. This tells you within a couple of minutes that a server has a problem, and which one. Pro license or higher; it works the same with one server or many."),
            P("See it under **Settings → Clustering** (permission `cluster:read`). **Cluster health** at the top shows the status (Healthy, Warnings or Problems), when it was last checked, and the first five things that need attention, each with the server it's on. Select **View server** to open that server's row. The table's **Health** column shows each server's own status (**No report** when it hasn't reported for three minutes), and a server's details list every check of its latest report, problems first, with a button to the settings that fix it and a link to the full system check."),
            TABLE(["Cluster health looks at", "Warning", "Problem"], [
                ["Each server's own checks (Redis, file storage, shared storage, disk space, audit log, log file, secure cookies)", "A check warns", "A check fails"],
                ["Health reports", "A server hasn't reported for three minutes", ""],
                ["Heartbeats", "A server's heartbeat is more than two minutes old, or a server stopped", ""],
                ["Versions and leader", "Servers run different versions, or no server is the leader", ""],
                ["License", "", "More servers are active than the license allows"],
                ["Redis", "Redis can't be reached, so reports are read from the database", ""],
            ]),
            P("Storage checks run every five minutes, the others every minute. The checks of shared services (mail, identity providers, directories, jobs, events) stay in the hourly system check."),
            P("Cluster health notifies through the same **System health** alert as the system check, to the people chosen under **Notifications** on this page: a problem it sees for two minutes is told, and a problem both see (such as a paused server) is one alert, not two. Each change of the cluster status raises `cluster.health.changed`. **Mute…** beside a problem on Settings → Clustering mutes it; see [Alert tuning](alert-tuning.html)."),
            NOTE("When Redis is down the reports are read from the database, so cluster health keeps working and shows a warning about Redis."),

            H("Configuration"),
            TABLE(["Variable", "Default", "What it does"], [
                ["`SYSTEM_CHECK_INTERVAL`", "`1h`", "How often the scheduled check runs"],
            ]),
            P("The cluster health jobs (`node-health-report` on every server, `cluster-health` once per cluster) run every minute; `cluster-health` can be turned off under **Settings → Advanced → Scheduled jobs**."),

            H("Events"),
            P("`system.check.completed` (every run: status and counts), `system.check.changed` (what got worse or recovered), `cluster.health.changed` (the cluster health status changed and held for two minutes: the new and previous status and what needs attention) and `system_check.settings.update` (notification settings; can be blocked by subscribers). See [Events](events.html)."),
        ])),
]
