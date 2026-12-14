"""The sidebar: one group per parent of the section.

Every page lives in developers/docs/; the groups are the parents a reader
sees (Plugin basics for both products, Depotex, Wiki, Reference). A page in
no group, or a group naming a missing page, stops the build.
"""

GROUPS = [
    ("Plugin basics", ["what-is-a-plugin", "quickstart", "set-up", "how-a-plugin-runs", "manifest", "events",
                       "data-and-network", "settings-and-secrets", "screens", "services", "automation-steps",
                       "ai-tools", "extend-a-product", "inbound-endpoints", "scheduled-tasks",
                       "files-on-items", "package-sign-ship", "test-and-debug", "limits-and-clusters"]),
    ("Depotex", ["depotex", "depotex-events", "depotex-tutorial-repo-rules", "depotex-tutorial-ai-tool",
                 "depotex-tutorial-scanner"]),
    ("Wiki", ["wiki", "wiki-first-block", "wiki-blocks", "wiki-block-settings", "wiki-block-data",
              "wiki-tutorial-kudos", "wiki-imports", "wiki-other-places",
              "wiki-tutorial-automation-action", "wiki-events"]),
    ("Agile Planner", ["planner"]),
    ("Reference", ["reference-manifest", "reference-permissions", "reference-go-sdk", "reference-ui-sdk",
                   "reference-slots-services", "reference-host-calls", "reference-limits",
                   "plugin-api-changelog", "compatibility"]),
]


def place(pages):
    slugs = [s for s, _ in pages]
    dupes = {s for s in slugs if slugs.count(s) > 1}
    if dupes:
        raise SystemExit(f"pages defined twice: {sorted(dupes)}")
    listed = [s for _, items in GROUPS for s in items]
    missing = set(listed) - set(slugs)
    if missing:
        raise SystemExit(f"guides.py names pages that don't exist: {sorted(missing)}")
    unplaced = set(slugs) - set(listed)
    if unplaced:
        raise SystemExit(f"pages in no sidebar group: {sorted(unplaced)}")
    for _, p in pages:
        p["dir"], p["guide"] = "docs", "developers"
    # Pages render in sidebar order, so the build reads like the sidebar.
    order = {s: i for i, s in enumerate(listed)}
    pages.sort(key=lambda sp: order[sp[0]])
    return pages
