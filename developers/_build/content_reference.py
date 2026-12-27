"""Reference pages, generated from reference.json.

reference.json is a copy of the depotex repo's
doc/internal-dev-doc/plugins/reference.json, written by `make plugin-reference`
from the code itself (the manifest types, the Go SDK, the host methods, the
slots and services the products offer, the limits). Copy it again after it
changes and rebuild; never edit a reference table by hand. Prose around the
tables is written here.
"""
import json
import pathlib
import re

from engine import CODE, H, NOTE, P, TABLE, UL

REF = json.loads((pathlib.Path(__file__).resolve().parent / "reference.json").read_text(encoding="utf-8"))

PLUGIN_API = REF["pluginApi"]
SDK_VERSION = REF["sdkVersion"]
SDK_MODULE = REF["sdkModule"]
SDK_PACKAGE = REF["sdkPackage"]


def clean(text):
    """One line of Go doc text for a table cell: no line breaks, and no
    pipe characters that would read as cell borders."""
    t = " ".join((text or "").split())
    return t.replace("|", "/")


def go_doc(name, doc):
    """Drop the "Name is" / "Name …" opening Go doc comments start with."""
    d = clean(doc)
    d = re.sub(r"^" + re.escape(name.split(".")[-1]) + r" (is |are )?", "", d)
    return d[:1].upper() + d[1:] if d else ""


def product_label(p):
    return {"platform": "Both", "depotex": "Depotex", "wiki": "Wiki"}.get(p, p)


# --- manifest -----------------------------------------------------------------

def manifest_blocks():
    blocks = [
        P("Every key `plugin.yaml` may hold, with its type and what it means. A server refuses a package whose manifest has a key it doesn't know, a value of the wrong type, or a permission the package doesn't need. How the parts fit together: [Manifest and permissions](manifest.html)."),
        NOTE(f"This page describes plugin API {PLUGIN_API} (SDK {SDK_VERSION}). Put `requires: {{pluginApi: {PLUGIN_API}}}` in a manifest that uses anything listed here, so an older server refuses the package instead of failing at a call."),
    ]
    for t in REF["manifest"]:
        key = t["key"] or "plugin.yaml (top level)"
        blocks.append(H(f"`{key}`" if t["key"] else key))
        if t.get("doc"):
            blocks.append(P(go_doc(t["name"], t["doc"])))
        rows = [[f"`{f['key']}`", f"`{f['type']}`", go_doc(f["key"], f.get("doc", ""))] for f in t["fields"]]
        blocks.append(TABLE(["Key", "Type", "Meaning"], rows))
    return blocks


def permissions_blocks():
    rows = []
    for p in REF["permissions"]:
        rows.append([f"`{p['name']}`", re.sub(r"^Perm[A-Za-z]+ ", "", clean(p["doc"]))])
    return [
        P("The permissions a manifest may ask for. An administrator approves exactly this list when activating the plugin; an upgrade that asks for more goes back to waiting for approval. A host call, hook or slot that needs a permission the plugin wasn't given is refused with `permission_denied`. Which parts need which permission: [Manifest and permissions](manifest.html#permissions)."),
        TABLE(["Permission", "What it allows"], rows),
    ]


# --- Go SDK ----------------------------------------------------------------------

GROUPS = [
    ("Handlers", ["Handle", "Tool", "Serve", "Action", "Condition"]),
    ("Answers", ["Allow", "Deny", "Modify", "Retry", "Text", "JSON", "ToolError", "Answer", "ServiceError", "Done", "Check", "StepError"]),
    ("Logs, alerts and settings", ["Log", "CreateAlert", "Settings.Bool", "Settings.Int", "Settings.String"]),
    ("Database", ["DBQuery", "DBExec", "DBTx"]),
    ("Key-value store", ["KVGet", "KVSet", "KVDelete", "KVIncr", "KVList"]),
    ("Outbound HTTP", ["Fetch"]),
    ("Automations", ["RaiseTrigger"]),
    ("Product calls", ["ModuleCall"]),
    ("Depotex: artifacts and documentation (AI tools only)", ["SearchArtifacts", "ArtifactVersion", "ArtifactAttachments", "ArtifactSBOM", "ArtifactVulnerabilities", "SearchComponents", "Advisory", "ArtifactDownloadLink", "QuarantineVersion", "ReleaseVersion", "PromoteVersion", "SearchDocs", "GetDoc", "DocSources"]),
    ("Extension points (products that offer them)", ["Extend", "Extended", "ExtensionError"]),
    ("Inbound endpoints (products that offer them)", ["Inbound", "Delivery.Body", "Delivery.Read", "Received", "Continue", "Reject", "RetryDelivery"]),
    ("Scheduled tasks (products that offer them)", ["RunTask", "TaskContinue", "TaskAgain", "TaskDone", "TaskError"]),
    ("Files on items (products that offer them)", ["PutFile", "ListFiles", "GetFile", "ReadFile", "LinkFile", "DeleteFile", "FilesUsage"]),
    ("Errors", ["HostError.Error"]),
]


def go_sdk_blocks():
    funcs = {f["name"]: f for f in REF["guest"]["funcs"]}
    blocks = [
        P(f"The Go SDK is the `guest` package of the module `{SDK_MODULE}` ([download](../downloads/plugin-sdk-go-{SDK_VERSION}.zip)). It builds with the standard Go toolchain for `GOOS=wasip1 GOARCH=wasm`. Import it as `{SDK_MODULE}/guest`."),
        CODE("GOOS=wasip1 GOARCH=wasm go build -buildmode=c-shared -o plugin.wasm .\n# or let pluginpack build, then zip and sign:\npluginpack pack -dir . -key signing.key -out my-plugin.zip"),
        P("Register handlers in `init`; `main` stays empty. Every call runs in a fresh or reset instance, so package variables don't carry anything from one call to the next: keep state with the database or key-value calls."),
    ]
    placed = set()
    for title, names in GROUPS:
        rows = []
        for n in names:
            f = funcs.get(n)
            if not f:
                continue
            placed.add(n)
            rows.append([f"`{clean(f['decl']).replace('func ', '', 1)}`", go_doc(n, f.get("doc", ""))])
        if rows:
            blocks += [H(title), TABLE(["Function", "What it does"], rows)]
    rest = [f for n, f in funcs.items() if n not in placed]
    if rest:
        blocks += [H("Other functions"), TABLE(["Function", "What it does"], [[f"`{clean(f['decl']).replace('func ', '', 1)}`", go_doc(f["name"], f.get("doc", ""))] for f in rest])]
    blocks.append(H("Types"))
    blocks.append(P("The types handlers receive and return, as declared in the SDK."))
    for t in REF["guest"]["types"]:
        if t.get("doc"):
            blocks.append(P(f"**{t['name']}**: {go_doc(t['name'], t['doc'])}"))
        blocks.append(CODE(t["decl"]))
    return blocks


# --- UI SDK and host methods ------------------------------------------------------

def host_methods_blocks():
    rows = []
    for m in REF["hostMethods"]:
        rows.append([f"`{m['name']}`", clean(m.get("where", "")), f"`{clean(m['params'])}`" if m.get("params") else "", clean(m.get("doc", ""))])
    return [
        P(f"A plugin's screens are pages in a sandboxed frame. They talk to the product only through the UI SDK (`{SDK_PACKAGE}`, [download](../downloads/vectored-plugin-sdk-{SDK_VERSION}.tgz); `pluginpack` also copies `sdk.js` into every package's `ui/` folder): `connect()` once, then `dx.request(method, params)` for the host methods below. Each method checks the person viewing the frame, as the matching screen of the product would."),
        CODE("import { connect } from './sdk.js';\n\nconst dx = await connect();          // theme, language and size are handled for you\nawait dx.notify('Saved', 'success');\nconst info = await dx.request('endpoint.info');"),
        H("Host methods"),
        P("**Where** says which frames get a method: every frame, frames of one slot, or frames of plugins given a permission. A frame that calls a method it doesn't get is answered `method_not_found`."),
        TABLE(["Method", "Where", "Params", "What it does"], rows),
        H("Errors"),
        P("A failed request rejects with a `PluginError` whose `code` is one of these."),
        TABLE(["Code", "Meaning"], [
            ["`method_not_found`", "The host has no such method for this frame."],
            ["`invalid_params`", "The params don't match what the method takes."],
            ["`too_many_requests`", "The frame sent too many requests; wait and try again."],
            ["`handler_failed`", "The host failed to answer; the product logged why."],
            ["`timeout`", "No answer in time (15 seconds unless the call gives `timeoutMs`)."],
            ["`forbidden`", "The person viewing the frame may not do this."],
            ["`rejected`", "The host refused, with a stable reason as the message, such as `not_found` or `declined`."],
        ]),
        H("The client"),
        P("What `connect()` resolves to:"),
        TABLE(["Member", "What it is"], [
            ["`pluginId`, `slot`", "Your plugin and the slot this frame was opened for."],
            ["`context`", "What the host tells this slot, such as a wiki block's `mode` and `params` or the blog sidebar's `space` and `month`. Never secret."],
            ["`theme`, `locale`, `dir`", "The person's theme, language and writing direction, already applied to `<html>`."],
            ["`pickLocale(available, fallback)`", "The best of your own catalogs for the person's language."],
            ["`request(method, params, {timeoutMs})`", "Calls a host method."],
            ["`notify(message, level)`", "Shows a notification in the product (`info`, `success`, `warning`, `error`)."],
            ["`onThemeChange(fn)`, `onLocaleChange(fn)`", "Called after the person changes theme or language."],
            ["`resize(height)`", "Reports the height now; the SDK does it for you as the page changes."],
        ]),
        P("`kit.js` (`@vectored/plugin-sdk/kit`) adds small helpers built on the client: `h` and `render` to build elements, `messages` for catalogs with plurals, `date` and `list` in the person's language, form parts (`button`, `field`, `input`, `select`, `choice`, `alert`) and display parts (`badge` in every tone, `table`, `empty`, `progress`) styled with the product's tokens. Their types ship in `kit.d.ts`."),
    ]


# --- slots and services -------------------------------------------------------------

def slots_blocks():
    slot_rows = [[f"`{s['name']}`", product_label(s["product"]), go_doc(s["name"], s.get("doc", ""))] for s in REF["slots"]]
    svc_rows = [[f"`{s['name']}`", product_label(s["product"]), clean(s.get("doc", ""))] for s in REF["services"]]
    mod_rows = [[f"`{m['name']}`", product_label(m["product"]), "Changes data" if m.get("write") else "Reads"] for m in REF["moduleHostCalls"]]
    return [
        P("Where a plugin can add a screen (slots), what a product can ask a plugin to answer (services), and the product-specific host calls a plugin can make. **Product** says which product offers it; **Both** means the platform, so Depotex and the Wiki both have it."),
        H("Slots"),
        P("Declared under `ui.slots` in the manifest, each with an `entry` page in the package's `ui/` folder. See [Screens](screens.html)."),
        TABLE(["Slot", "Product", "Where it is drawn"], slot_rows),
        H("Services"),
        P("Listed under `provides`, with the `services:provide` permission, and answered with `guest.Serve`. See [Services](services.html)."),
        TABLE(["Service", "Product", "What the plugin is asked"], svc_rows),
        H("Product host calls"),
        P("Calls a product adds on top of the platform's, made with `guest.ModuleCall(op, args)` from an AI tool call, with the permissions that product documents."),
        TABLE(["Call", "Product", "Kind"], mod_rows),
    ] + declarative_blocks()


# --- declarative data ---------------------------------------------------------------

def schema_limits(prop):
    """One schema property as a short line: its type and the limits it has."""
    parts = []
    t = prop.get("type")
    if t:
        parts.append("/".join(t) if isinstance(t, list) else t)
    if "enum" in prop:
        parts.append("one of " + ", ".join(f"`{e}`" for e in prop["enum"]))
    for key, word in (("minLength", "at least {} characters"), ("maxLength", "at most {} characters"),
                      ("minItems", "at least {} items"), ("maxItems", "at most {} items"),
                      ("minimum", "at least {}"), ("maximum", "at most {}"), ("format", "format {}")):
        if key in prop:
            parts.append(word.format(prop[key]))
    if prop.get("type") == "array" and isinstance(prop.get("items"), dict):
        inner = prop["items"]
        if "properties" in inner:
            parts.append("items: " + "; ".join(f"`{k}` " + schema_limits(v) for k, v in inner["properties"].items()))
        else:
            parts.append("items: " + schema_limits(inner))
    return ", ".join(parts)


def declarative_blocks():
    r = REF.get("renderers")
    if not r:
        return []
    blocks = [
        H("Declarative data"),
        P("The shapes a product draws for a plugin at its declarative extension points, with its own components (products that offer extension points only). Data that doesn't fit exactly is a failed answer. How to use them: [Extend a product](extend-a-product.html#return-data-the-product-draws)."),
    ]
    for d in r.get("list", []):
        blocks.append(P(f"**`{d['name']}`**: {clean(d.get('doc', ''))}"))
        props = (d.get("schema") or {}).get("properties") or {}
        req = set((d.get("schema") or {}).get("required") or [])
        if props:
            blocks.append(TABLE(["Field", "Required", "Type and limits"],
                                [[f"`{k}`", "yes" if k in req else "", schema_limits(v)] for k, v in props.items()]))
    f = r.get("form")
    if f:
        labels = {"maxDepth": "levels of nested groups", "maxEnum": "characters in a text option", "maxHelp": "characters of help text",
                  "maxLabel": "characters of a label", "maxOptions": "options of a choice", "maxProperties": "fields"}
        rows = [[f"`{k}`", f"at most {v} {labels.get(k, '')}".strip()] for k, v in f.items() if k != "widgets"]
        if f.get("widgets"):
            rows.append(["`widgets`", ", ".join(f"`{w}`" for w in f["widgets"])])
        blocks += [P("**Settings forms**: the limits a form's JSON schema is checked against."), TABLE(["Limit", "Value"], rows)]
    return blocks


# --- host calls ---------------------------------------------------------------------

OPS = {
    "db.query": ("db:own", "One SQL statement in the plugin's own schema (`DBQuery`, `DBExec`)."),
    "db.tx": ("db:own", "Several statements in one transaction (`DBTx`)."),
    "db.usage": ("db:own", "The size of the plugin's database now and its quota (`DBUsage`, plugin API 10)."),
    "kv.get": ("kv:own", "Read a key (`KVGet`)."),
    "kv.set": ("kv:own", "Write a key with an expiry (`KVSet`)."),
    "kv.delete": ("kv:own", "Remove a key (`KVDelete`)."),
    "kv.incr": ("kv:own", "Add to a counter (`KVIncr`)."),
    "kv.list": ("kv:own", "List keys by prefix (`KVList`)."),
    "http.fetch": ("net:outbound", "HTTPS to a host on `network.outbound` (`Fetch`)."),
    "automation.trigger": ("automation:triggers", "Start the automations waiting for one of the plugin's triggers (`RaiseTrigger`)."),
    "artifacts.search": ("artifacts:read", "Depotex: find versions the caller can see (`SearchArtifacts`)."),
    "artifacts.version": ("artifacts:read", "Depotex: one version's details (`ArtifactVersion`)."),
    "artifacts.attachments": ("artifacts:read", "Depotex: a version's files (`ArtifactAttachments`)."),
    "artifacts.sbom": ("artifacts:read", "Depotex: a version's SBOMs and components (`ArtifactSBOM`)."),
    "artifacts.vulnerabilities": ("artifacts:read", "Depotex: what is known about a version's components (`ArtifactVulnerabilities`)."),
    "artifacts.components": ("artifacts:read", "Depotex: find a component across SBOMs (`SearchComponents`)."),
    "artifacts.advisory": ("artifacts:read", "Depotex: what an advisory affects (`Advisory`)."),
    "artifacts.download_link": ("artifacts:read", "Depotex: a short-lived download link for the caller (`ArtifactDownloadLink`)."),
    "artifacts.quarantine": ("artifacts:write", "Depotex: quarantine a version, from a write tool (`QuarantineVersion`)."),
    "artifacts.release": ("artifacts:write", "Depotex: release a version, from a write tool (`ReleaseVersion`)."),
    "artifacts.promote": ("artifacts:write", "Depotex: promote a version, from a write tool (`PromoteVersion`)."),
    "docs.search": ("docs:search", "Depotex: search documentation inside artifacts (`SearchDocs`)."),
    "docs.get": ("docs:search", "Depotex: read one document (`GetDoc`)."),
    "docs.sources": ("docs:search", "Depotex: which artifacts carry documentation (`DocSources`)."),
    "files.put": ("files:items", "Products that offer it: store a file on an item (`PutFile`)."),
    "files.list": ("files:items", "Products that offer it: list the plugin's files on an item (`ListFiles`)."),
    "files.get": ("files:items", "Products that offer it: one file's details (`GetFile`)."),
    "files.read": ("files:items", "Products that offer it: read part of a file (`ReadFile`)."),
    "files.link": ("files:items", "Products that offer it: a five-minute link for the person the call is for (`LinkFile`)."),
    "files.delete": ("files:items", "Products that offer it: delete a file (`DeleteFile`)."),
    "files.usage": ("files:items", "Products that offer it: the plugin's files against its quota (`FilesUsage`)."),
    "inbound.read": ("inbound:receive", "Products that offer it: read part of a delivery's body (`Delivery.Read`)."),
    "viewer.can": ("rbac.permissions", "Products that keep roles as data: whether the person calling a tool holds one of the plugin's own permissions."),
}

CODES = {
    "permission_denied": "The plugin wasn't given the permission the call needs, or the call isn't allowed here (an artifact call outside an AI tool call).",
    "not_found": "What the call names doesn't exist, or the caller can't see it.",
    "invalid": "The request is malformed: a bad key, SQL that isn't one statement, a payload key that isn't declared.",
    "too_large": "A value, request or answer is over its limit.",
    "unavailable": "The store behind the call is down (Redis in a cluster, the database). Retry later.",
    "rate_limited": "Over a calls-per-second or per-minute budget.",
    "quota_exceeded": "The plugin's database is over its quota: only deletes run until it shrinks.",
    "kv_full": "The plugin already has its `maxKeys` keys.",
    "not_allowed": "The URL isn't on the outbound list, or resolves to a private address.",
    "timeout": "The call ran out of time (statement timeout, request timeout).",
    "sql_error": "Postgres refused the statement; the message says why.",
    "failed": "Something else failed; the product logged it.",
}


def host_calls_blocks():
    rows = [[f"`{op}`", f"`{OPS.get(op, ('', ''))[0]}`", OPS.get(op, ("", ""))[1]] for op in REF["hostCallOps"]]
    codes = [[f"`{c}`", CODES.get(c, "")] for c in REF["hostCallErrorCodes"]]
    return [
        P("Host calls are how a plugin reaches anything outside its sandbox. The Go SDK wraps each one in a function; plugins in other languages send the JSON request themselves through the `depotex.call` import (see [How a plugin runs](how-a-plugin-runs.html#the-abi))."),
        H("Calls"),
        TABLE(["Call", "Permission", "What it does"], rows),
        H("Errors"),
        P("A refused or failed call returns a `*guest.HostError` with one of these codes. Check it with `errors.As`."),
        CODE("var he *guest.HostError\nif errors.As(err, &he) && he.Code == \"rate_limited\" {\n\treturn guest.Retry(err) // an after-event is delivered again later\n}"),
        TABLE(["Code", "Meaning"], codes),
    ]


# --- limits ---------------------------------------------------------------------------

def limits_blocks():
    rows = []
    for l in REF["limits"]:
        doc = clean(l["doc"])
        doc = re.sub(r"^" + re.escape(l["env"]) + r",? ?", "", doc)
        rows.append([f"`{l['env']}`", doc])
    return [
        P("Every limit a plugin runs under is set by the installation. A manifest can ask for less (or, under `resources` and `storage`, for more up to these caps); the plugin's page in **Settings → Plugins** shows the values it actually runs with, and administrators can lower some of them there. Operators set these environment variables on each server; the values below are the defaults."),
        NOTE("Plan for the defaults: most installations never change them."),
        TABLE(["Variable", "Default and meaning"], rows),
    ]


REFERENCE = [
    ("reference-manifest", {
        "label": "Manifest keys", "title": "Manifest reference", "icon": "file",
        "desc": "Every key plugin.yaml may hold, with its type and meaning.",
        "keywords": ["plugin.yaml", "manifest", "keys", "schema", "yaml"],
        "blocks": manifest_blocks(),
    }),
    ("reference-permissions", {
        "label": "Permissions", "title": "Permissions reference", "icon": "shield",
        "desc": "The permissions a plugin can ask for and what each one allows.",
        "keywords": ["permissions", "approve", "events:intercept", "db:own", "net:outbound", "mcp:serve"],
        "blocks": permissions_blocks(),
    }),
    ("reference-go-sdk", {
        "label": "Go SDK", "title": "Go SDK reference", "icon": "terminal",
        "desc": "Every function and type of the guest package.",
        "keywords": ["guest", "go", "sdk", "functions", "types", "DBQuery", "Fetch", "Handle", "Tool"],
        "blocks": go_sdk_blocks(),
    }),
    ("reference-ui-sdk", {
        "label": "UI SDK and host methods", "title": "UI SDK and host methods", "icon": "grid",
        "desc": "The client a plugin's screens use, and every host method they can call.",
        "keywords": ["ui sdk", "connect", "dx.request", "host methods", "iframe", "postMessage", "kit"],
        "blocks": host_methods_blocks(),
    }),
    ("reference-slots-services", {
        "label": "Slots and services", "title": "Slots, services and product calls", "icon": "list",
        "desc": "Where plugins add screens, what products ask plugins to answer, and product-specific calls.",
        "keywords": ["slots", "services", "content.macro", "nav.page", "sbom.scan", "wiki_pages.macro_render", "declarative", "badge", "chart", "renderers"],
        "blocks": slots_blocks(),
    }),
    ("reference-host-calls", {
        "label": "Host calls and errors", "title": "Host calls and errors", "icon": "link",
        "desc": "Every host call, the permission it needs, and the error codes it can return.",
        "keywords": ["host calls", "errors", "HostError", "permission_denied", "rate_limited", "kv", "db", "fetch"],
        "blocks": host_calls_blocks(),
    }),
    ("reference-limits", {
        "label": "Limits", "title": "Limits reference", "icon": "sliders",
        "desc": "The installation's caps on memory, time, calls, storage and network, with their defaults.",
        "keywords": ["limits", "PLUGIN_", "environment", "timeout", "memory", "quota"],
        "blocks": limits_blocks(),
    }),
]
