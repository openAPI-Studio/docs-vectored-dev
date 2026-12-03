"""Plugin API changelog and compatibility."""
from engine import H, NOTE, P, TABLE, UL
from content_reference import PLUGIN_API, SDK_VERSION

# Newest first: (date, plugin API, change). Add a line for every change to
# the plugin contract; raise pkgfile.PluginAPI (depotex repo) when something
# is added, never for a fix.
API_CHANGELOG = [
    ("2026-12-02", 1, "First published plugin API: the manifest (`requires.pluginApi`), events, host calls, services, automation steps, MCP tools and UI slots as described in these docs, including the Wiki's block settings, edit dialogs and blocks with data. Plugin SDK " + SDK_VERSION + " (Go module and UI package) is the first public SDK."),
]

VERSIONS = [
    ("plugin-api-changelog", {
        "label": "Plugin API changelog", "title": "Plugin API changelog", "icon": "history",
        "desc": "Every change to what plugins can use, by plugin API version.",
        "keywords": ["changelog", "plugin api", "versions", "what's new", "sdk"],
        "blocks": [
            P(f"The plugin API is the contract between plugins and the products: the manifest, host calls, host methods, slots and services. Its version goes up by one whenever something is added. This page lists every change; the current version is **{PLUGIN_API}**."),
            TABLE(["Date", "Plugin API", "Change"], [[d, str(v), c] for d, v, c in API_CHANGELOG]),
        ],
    }),
    ("compatibility", {
        "label": "Compatibility", "title": "Compatibility and versions", "icon": "check",
        "desc": "What the plugin API version promises, how SDK versions follow it, and what stays stable.",
        "keywords": ["compatibility", "versions", "pluginApi", "requires", "breaking changes", "deprecation", "semver"],
        "blocks": [
            H("Three version numbers"),
            TABLE(["Number", "Where", "Means"], [
                ["Plugin API", "`requires.pluginApi` in your manifest", f"What a server implements. It goes up by one when something is added. This is {PLUGIN_API}."],
                ["SDK version", "the downloads, `go.mod`, `package.json`", f"`1.<plugin API>.<fix>`: SDK {SDK_VERSION} implements plugin API {PLUGIN_API}."],
                ["Your plugin's version", "`version` in your manifest", "Yours: raise it with every package."],
            ]),
            H("What a server does"),
            UL([
                "A package that asks for a newer plugin API than the server has is refused at upload, with a message saying which version it needs. Nothing fails later at a call.",
                "A package that asks for an older one (or none) is accepted: everything an API version adds stays in later versions.",
                "So set `requires.pluginApi` to the version that added the newest thing you use. The [changelog](plugin-api-changelog.html) says which one that is.",
            ]),
            H("What stays stable"),
            UL([
                "Manifest keys, permissions, host calls, host methods, slots and services are only added. Removing or changing one in a way that breaks plugins needs a new major SDK version, announced here in advance, with the old one kept for at least one release.",
                "Event payloads only grow within an event's version; a field removed or renamed gives the event a new version.",
                "Error codes of host calls are stable: match on `HostError.Code`, never on the message.",
                "Messages, limits' default values and the product's own screens may change in any release.",
            ]),
            NOTE("While Depotex and the Wiki are in early access, the plugin API may still change in ways these rules wouldn't allow after launch. Any such change will be listed in the changelog with what to do."),
        ],
    }),
]
