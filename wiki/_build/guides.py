"""Which guide each page belongs to, and the two sidebars.

Same layout as depotex/_build/guides.py:

- the **user guide** (wiki/docs/): for people who read and write pages;
- the **admin guide** (wiki/admin/): for the people who install, license,
  configure, secure and run the wiki.

A page lives in one folder. Pages both audiences need (SHARED) stay in docs/
and are listed in both sidebars; the sidebar a shared page shows is the guide
the reader came from (assets/nav-local.js remembers it for the tab).

Content links pages by bare file name (`spaces.html`); the engine points each
link into the right folder.

While several people write pages at once, `WIKI_DOCS_PARTIAL=1` lets the build
run with pages still missing; the published build is always strict.
"""
import os

# Pages written for the admin guide.
ADMIN = [
    "index", "install-planning", "sizing", "install", "helm-chart", "deployment-modes", "environment-variables", "encryption-key",
    "setup-wizard", "headless-setup", "licensing", "recovery",
    "settings-reference", "access-overview", "users-and-directories", "single-sign-on", "rate-limits",
    "storage", "database-credentials", "email", "branding-and-banners",
    "analytics-settings", "calendar-emails", "calendar-feeds", "confluence-import", "space-exports", "qna-moderation", "template-library", "space-automations",
    "security-hardening", "anonymous-access", "search-engines-and-robots", "policies", "logging-and-audit",
    "personal-data",
    "system-check", "alert-tuning", "monitoring", "backups", "upgrades", "scheduler", "alerts-admin",
    "automation", "plugins",
    "workbench-setup", "workbench-admin-console", "workbench-runner",
    "kee-setup", "kee-providers", "kee-access", "kee-limits", "kee-data", "kee-outside-apps", "kee-search",
    "known-issues", "faq", "support",
]

# In docs/, listed in both sidebars.
SHARED = ["changelog", "api-tokens", "two-step-verification", "oauth-applications", "spaces", "access-requests", "automate-a-space", "covers", "space-sidebar", "space-looks", "events", "kee-tools", "kee-scheduled-help", "kee-space-digest",
          "workbench", "workbench-api", "workbench-automations", "workbench-cookbook", "workbench-troubleshooting"]

USER_GROUPS = [
    ("Start here", ["getting-started", "home-and-navigation", "dashboard", "search", "profile-and-notifications", "two-step-verification", "alerts",
                    "api-tokens", "@admin"]),
    ("Spaces & pages", ["spaces", "covers", "space-sidebar", "space-looks", "pages-and-the-page-tree", "page-locks", "access-requests", "automate-a-space", "editor", "macros", "macro-toolkit", "drafts-and-publishing", "reviews",
                        "page-history-and-versions", "selected-text", "comments", "editing-together", "copies-and-templates",
                        "attachments-and-media", "files-and-attachments", "slides", "lists-of-pages", "links-and-dates", "tasks", "link-cards",
                        "labels-and-feedback", "import-and-export", "space-export", "mirror-spaces", "blogs", "databases", "database-fields", "whiteboards"]),
    ("Kee (AI)", ["kee", "kee-editor", "kee-writing-helpers", "kee-suggestions", "kee-images", "kee-summaries", "meet-kee", "ask-kee", "kee-studio", "connect-ai-apps", "kee-scheduled-help", "kee-space-digest", "kee-import-cleanup", "kee-tools"]),
    ("Workbench (scripts)", ["workbench", "workbench-api", "workbench-automations", "workbench-cookbook", "workbench-troubleshooting"]),
    ("Q&A", ["qna"]),
    ("Calendar & analytics", ["calendar", "space-calendars", "calendar-events", "calendar-invitations", "my-calendar", "calendar-blocks", "analytics"]),
    ("Mobile", ["mobile"]),
    ("Integrations & what's new", ["agile-planner", "events", "oauth-applications", "changelog"]),
]

ADMIN_GROUPS = [
    ("Admin guide", ["index", "@user"]),
    ("Install", ["install-planning", "sizing", "install", "helm-chart", "deployment-modes", "environment-variables", "encryption-key"]),
    ("Set up", ["setup-wizard", "headless-setup", "licensing", "recovery"]),
    ("Configure", ["settings-reference", "access-overview", "users-and-directories", "single-sign-on",
                   "oauth-applications", "api-tokens", "rate-limits", "storage", "database-credentials", "email", "branding-and-banners"]),
    ("Spaces & content", ["spaces", "access-requests", "covers", "space-sidebar", "space-looks", "analytics-settings", "calendar-emails", "calendar-feeds", "confluence-import", "space-exports", "template-library", "space-automations", "automate-a-space", "qna-moderation"]),
    ("Kee (AI)", ["kee-setup", "kee-providers", "kee-access", "kee-limits", "kee-data", "kee-search", "kee-outside-apps", "kee-scheduled-help", "kee-space-digest", "kee-tools"]),
    ("Workbench (scripts)", ["workbench-setup", "workbench-admin-console", "workbench-runner", "workbench", "workbench-api",
                             "workbench-automations", "workbench-cookbook", "workbench-troubleshooting"]),
    ("Security", ["security-hardening", "two-step-verification", "anonymous-access", "search-engines-and-robots", "policies",
                  "logging-and-audit", "personal-data"]),
    ("Operate", ["system-check", "alert-tuning", "monitoring", "backups", "upgrades", "scheduler", "alerts-admin",
                 "events", "automation", "plugins"]),
    ("Help", ["known-issues", "faq", "support", "changelog"]),
]

PARTIAL = os.environ.get("WIKI_DOCS_PARTIAL") == "1"


def _check(cond, msg):
    if not cond:
        if PARTIAL:
            print("warning (partial build):", msg)
        else:
            raise SystemExit(msg)


def place(pages):
    """Mark each page with its folder (dir) and guide (user, admin, shared)."""
    admin, shared = set(ADMIN), set(SHARED)
    slugs = {s for s, _ in pages}
    missing = (admin | shared) - slugs
    _check(not missing, f"guides.py names pages that don't exist: {sorted(missing)}")
    seen = set()
    for slug, p in pages:
        _check(slug not in seen, f"page {slug!r} is defined twice")
        seen.add(slug)
        if slug in admin:
            p["dir"], p["guide"] = "admin", "admin"
        else:
            p["dir"] = "docs"
            p["guide"] = "shared" if slug in shared else "user"
    listed = set()
    for title, items in USER_GROUPS + ADMIN_GROUPS:
        for s in items:
            listed.add(s)
            if not s.startswith("@"):
                _check(s in slugs, f"guides.py: sidebar group {title!r} names unknown page {s!r}")
    _check(slugs <= listed, f"pages in no sidebar group: {sorted(slugs - listed)}")
    return pages
