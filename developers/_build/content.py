"""Plugin developer docs, gathered from the content_*.py modules.

Keep pages in step with the code in the depotex repo: the Go SDK
(libs/go-common/pluginrt/guest), the UI SDK (libs/plugin-ui-sdk), the
platform's plugin package (libs/platform/plugin) and each product's slots,
services and events. Code samples come from ../examples, which are built
against the SDK. Build with `python3 developers/_build/build.py`.
"""
from engine import CARDS, H, NOTE, P, SHOT, UL
from content_basics import BASICS
from content_offered import OFFERED
from content_depotex import DEPOTEX
from content_wiki import WIKI
from content_planner import PLANNER
from content_reference import REFERENCE, PLUGIN_API, SDK_VERSION
from content_versions import VERSIONS

PAGES = BASICS + OFFERED + DEPOTEX + WIKI + PLANNER + REFERENCE + VERSIONS

INTRO = [
    P("Plugins add what a team needs to Depotex and the Wiki without changing the products: rules, links to other tools, blocks for pages, steps for automations, tools for AI apps. They are sandboxed WebAssembly, signed, and approved by an administrator, so they are safe to install on a server everyone depends on."),
    CARDS([
        ("Plugin basics", "What every plugin uses, in both products: the manifest, events, data, screens, services, automation steps, AI tools, packaging.", "what-is-a-plugin.html"),
        ("Quickstart", "Build, sign and install your first plugin in about fifteen minutes.", "quickstart.html"),
        ("Depotex", "Repository and upload rules, vulnerability scanners, AI tools over artifacts.", "depotex.html"),
        ("Wiki", "Blocks for pages, search text, import conversion, automation actions.", "wiki.html"),
        ("Agile Planner", "Screens in spaces and on items, card badges, reports, field types, workflow rules and configuration packs (not released yet).", "planner.html"),
    ]),
    H("Get the SDK"),
    UL([
        f"[Go SDK {SDK_VERSION}](../downloads/plugin-sdk-go-{SDK_VERSION}.zip): the `guest` package, `pluginpack` and an example.",
        f"[UI SDK {SDK_VERSION}](../downloads/vectored-plugin-sdk-{SDK_VERSION}.tgz): `@vectored/plugin-sdk` for screens, with types.",
        f"[Examples](../downloads/plugin-examples-{SDK_VERSION}.zip): every complete plugin from these docs.",
    ]),
    P(f"This is plugin API {PLUGIN_API}. Everything is listed in the [Reference](reference-manifest.html), generated from the code, and changes are in the [Plugin API changelog](plugin-api-changelog.html)."),
    SHOT("diagram-how-a-plugin-runs.png", "How a plugin runs: what calls it, what it reaches through host calls, and its screens in the browser"),
    NOTE("Plugins need a Pro licence or higher in the installation they run in. Depotex and the Wiki are in early access: [contact us for access](/support.html?tool=developers&type=access)."),
]
