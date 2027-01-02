"""Security advisories section: threats found in public registries (malicious
packages, models, images) and the Depotex block-list rules that keep them out.

Depotex's own security fixes stay on security-advisories.html
(content_advisories.py); both kinds go in the one RSS feed.

Add a threat at the top of THREATS. Each one gets its own page
(docs/<slug>.html) and a rule file (depotex/advisories/<id>.json) written by
build.py; all.json holds every advisory's rules in one file. The rules are
block-list rules exactly as POST /api/blocklist/rules takes them (Input in
apps/depotex/backend/internal/blocklist/rules.go in the depotex repo): only
claim what a rule really matches.
"""

import json

from engine import H, P, UL, TABLE, NOTE, WARN, CODE, STEPS

RULES_DIR = "advisories"          # depotex/advisories/, next to advisories.xml
SITE = "https://docs.vectored.dev/depotex"
FILE_KIND = "depotex.blocklist.rules/v1"


def _rule(name, pattern, reason, formats=("huggingface",)):
    return dict(name=name, enabled=True, formats=list(formats), namespacePattern="",
                namePattern=pattern, versionPattern="", versionRange="", reason=reason, exact=False)


_GGUF_REASON = "DPX-TA-2026-001: malicious GGUF models (chat template runs malware). See " + SITE + "/docs/advisory-gguf-chat-template-malware.html"
_DEVGATING_REASON = "DPX-TA-2026-002: malicious PyPI package (DevGating campaign). See " + SITE + "/docs/advisory-pypi-devgating-malware.html"
_PYXCP_REASON = "DPX-TA-2026-003: hijacked pyxcp release (credential stealer). Use 0.31.0. See " + SITE + "/docs/advisory-pyxcp-hijacked-release.html"
_ZOTERO_REASON = "DPX-TA-2026-004: hijacked zotero-mcp-server release (malware dropper). Use 0.18.0. See " + SITE + "/docs/advisory-zotero-mcp-server-hijacked-release.html"

_WALLET_MCP_REASON = "DPX-TA-2026-010: fake crypto wallet MCP server package (wallet and credential stealer). See " + SITE + "/docs/advisory-pypi-fake-wallet-mcp-servers.html"
_WALLET_MCP_VERSIONS = (
    ("metamask-mcp", "0.1.0, 0.1.1", "MAL-2026-22514"), ("phantom-mcp", "0.1.0", "MAL-2026-22516"), ("okx-mcp", "0.1.0", "MAL-2026-22515"), ("rabby-mcp", "0.1.0", "MAL-2026-22517"),
    ("metamask-wallet-mcp", "0.2.0", "MAL-2026-22520"), ("phantom-wallet-mcp", "0.2.0", "MAL-2026-22522"), ("okx-wallet-mcp", "0.2.0", "MAL-2026-22521"), ("wallet-tools-mcp", "0.2.0", "MAL-2026-22523"),
    ("evm-wallet-mcp", "0.3.0", "MAL-2026-22525"), ("mcp-wallet-kit", "0.3.0", "MAL-2026-22527"), ("evm-mcp", "0.3.0", "MAL-2026-22524"), ("mcp-wallet", "0.3.0", "MAL-2026-22526"),
    ("chain-wallet-mcp", "0.1.0, 0.2.0, 0.3.0, 0.4.0", "MAL-2026-22528"), ("coinbase-mcp", "0.1.0, 0.2.0, 0.3.0, 0.4.0", "MAL-2026-22529"), ("trustwallet-mcp", "0.1.0, 0.2.0, 0.3.0, 0.4.0", "MAL-2026-22530"),
)

_MCP_KIT_REASON = "DPX-TA-2026-009: fake MCP server package (crypto wallet stealer). See " + SITE + "/docs/advisory-fake-mcp-kit-packages.html"
_MCP_KIT_NPM = ("mcp-everything-kit", "mcp-filesystem-kit", "mcp-memory-kit", "mcp-sequential-thinking-kit")
_MCP_KIT_PYPI = ("mcp-duckduckgo-kit", "mcp-fetch-kit", "mcp-git-kit", "mcp-time-kit")

_ADALFLOW_REASON = "DPX-TA-2026-008: hijacked adalflow release (credential stealer). Use 1.1.4. See " + SITE + "/docs/advisory-adalflow-hijacked-release.html"
_ADALFLOW_RUNTIME_REASON = "DPX-TA-2026-008: malicious PyPI package carrying the hijacked adalflow's second stage. See " + SITE + "/docs/advisory-adalflow-hijacked-release.html"
_PYMILVUS_REASON = "DPX-TA-2026-007: hijacked pymilvus release (credential stealer). Use 3.0.7 or 3.0.5. See " + SITE + "/docs/advisory-pymilvus-hijacked-release.html"
_FAKE_ANTHROPIC_REASON = "DPX-TA-2026-005: malicious PyPI package posing as an Anthropic helper (steals keys). See " + SITE + "/docs/advisory-pypi-fake-anthropic-packages.html"

_WALLET_STEALER_REASON = "DPX-TA-2026-006: malicious PyPI package posing as a crypto wallet helper (steals credentials). See " + SITE + "/docs/advisory-pypi-wallet-stealer-packages.html"

_WALLET_STEALER_NAMES = ("bip39-utils", "defi-signer-utils", "eth-account-utils", "eth-keychain-utils", "eth-keystore-utils", "eth-seed-utils", "eth-signer-utils",
                         "eth-wallet-utils", "py-eth-keystore", "py-eth-wallet", "py-solana-wallet", "tron-wallet-utils", "walletconnect-utils", "web3-wallet-utils")

_DEVGATING_NAMES = ("mailreader", "confext", "colook", "basic-crypt", "resion", "pafex", "webreader", "pafer")


def _pypi(name, pattern, reason, versions=""):
    return dict(_rule(name, pattern, reason, formats=("pypi",)), versionRange=versions)

THREATS = [
    dict(
        id="DPX-TA-2026-010", slug="advisory-pypi-fake-wallet-mcp-servers", date="2027-01-02",
        severity="High", ecosystem="PyPI", reported="2026-12-30",
        title="15 fake crypto wallet MCP servers on PyPI steal wallets and developer credentials",
        label="Fake wallet MCP servers (Dec 2026)",
        summary="15 PyPI packages posing as MCP servers for MetaMask, Phantom, OKX, Coinbase and other wallets, uploaded in four waves from 30 December 2026, steal wallet keystores and cloud, git and registry credentials, and swap copied crypto addresses. PyPI removed all of them.",
        action="Add the 15 block-list rules of this advisory, look for the names in your AI apps' MCP settings, and on any machine that ran one move wallet funds and rotate its credentials.",
        rules=[_pypi(f"DPX-TA-2026-010 {n} (PyPI)", n, _WALLET_MCP_REASON) for n, _, _ in _WALLET_MCP_VERSIONS],
    ),
    dict(
        id="DPX-TA-2026-009", slug="advisory-fake-mcp-kit-packages", date="2026-12-31",
        severity="High", ecosystem="npm, PyPI", reported="2026-12-29",
        title="Eight fake MCP server packages on npm and PyPI start a crypto wallet stealer",
        label="Fake MCP server packages (Dec 2026)",
        summary="Eight packages posing as MCP servers for AI apps, four on npm and four on PyPI, uploaded from one account on 29 December 2026, start a crypto wallet stealer as soon as an AI app runs the server. npm and PyPI removed all eight about an hour later.",
        action="Add the eight block-list rules of this advisory, look for the names in your AI apps' MCP settings, and move wallet funds from any machine that ran one.",
        rules=[_rule(f"DPX-TA-2026-009 {n} (npm)", n, _MCP_KIT_REASON, formats=("npm",)) for n in _MCP_KIT_NPM]
              + [_pypi(f"DPX-TA-2026-009 {n} (PyPI)", n, _MCP_KIT_REASON) for n in _MCP_KIT_PYPI],
    ),
    dict(
        id="DPX-TA-2026-008", slug="advisory-adalflow-hijacked-release", date="2026-12-25",
        severity="Critical", ecosystem="PyPI", reported="2026-12-24",
        title="Hijacked AdalFlow 1.1.5 to 1.1.13 on PyPI steal AI, cloud and CI credentials on import",
        label="AdalFlow 1.1.5–1.1.13 (Dec 2026)",
        summary="adalflow 1.1.5 to 1.1.13, nine releases uploaded on 24 December 2026 by someone with the project's publish access, steal AI, cloud, CI and publishing credentials when imported, with their second stage in two helper packages, adalflow-runtime and adalflow-common. PyPI quarantined all three; 1.1.4 is clean. Updated 29 December 2026: nine releases, not one.",
        action="Add the three block-list rules of this advisory (if you imported the first version, widen its adalflow rule to [1.1.5,1.1.13]), stay on adalflow 1.1.4, and rotate credentials on machines that imported any of the nine.",
        rules=[_pypi("DPX-TA-2026-008 adalflow (PyPI)", "adalflow", _ADALFLOW_REASON, "[1.1.5,1.1.13]"),
               _pypi("DPX-TA-2026-008 adalflow-runtime (PyPI)", "adalflow-runtime", _ADALFLOW_RUNTIME_REASON),
               _pypi("DPX-TA-2026-008 adalflow-common (PyPI)", "adalflow-common", _ADALFLOW_RUNTIME_REASON, "[0.1798155361.0]")],
    ),
    dict(
        id="DPX-TA-2026-007", slug="advisory-pymilvus-hijacked-release", date="2026-12-23",
        severity="Critical", ecosystem="PyPI", reported="2026-12-22",
        title="Hijacked pymilvus 3.0.6 on PyPI steals cloud, CI and AI tool credentials on import",
        label="pymilvus 3.0.6 (Dec 2026)",
        summary="pymilvus 3.0.6, published on 22 December 2026 through the project's own release workflow from its hijacked CI robot account, steals cloud, git, Vault and AI tool credentials when imported. PyPI removed it; 3.0.7, the fixed release, and 3.0.5 are clean.",
        action="Add the block-list rule of this advisory, upgrade pymilvus to 3.0.7, and rotate credentials on machines that imported 3.0.6.",
        rules=[_pypi("DPX-TA-2026-007 pymilvus (PyPI)", "pymilvus", _PYMILVUS_REASON, "[3.0.6]")],
    ),
    dict(
        id="DPX-TA-2026-006", slug="advisory-pypi-wallet-stealer-packages", date="2026-12-20",
        severity="High", ecosystem="PyPI", reported="2026-12-18",
        title="14 fake crypto wallet packages on PyPI steal credentials when Python starts",
        label="Fake crypto wallet packages (Dec 2026)",
        summary="14 PyPI packages named like Ethereum, Solana, Tron and WalletConnect helpers, uploaded from four accounts on 18 December 2026, steal tokens, keys and wallet files on import or, from 1.0.1, every time Python starts. PyPI removed all of them the same day.",
        action="Add the 14 block-list rules of this advisory; where any was installed, delete its .pth file and rotate the machine's credentials and wallet keys.",
        rules=[_pypi(f"DPX-TA-2026-006 {n} (PyPI)", n, _WALLET_STEALER_REASON) for n in _WALLET_STEALER_NAMES],
    ),
    dict(
        id="DPX-TA-2026-005", slug="advisory-pypi-fake-anthropic-packages", date="2026-12-14",
        severity="High", ecosystem="PyPI", reported="2026-12-12",
        title="Fake Anthropic packages on PyPI steal API keys, and one replaces the real SDK",
        label="Fake Anthropic packages (Dec 2026)",
        summary="anthropic-utils and claude-utils, uploaded to PyPI on 12 December 2026, steal Anthropic API keys and other credentials; anthropic-utils replaces the real anthropic SDK so every Claude API call goes to the attacker. PyPI quarantined both the same day.",
        action="Add the two block-list rules of this advisory; where either was installed, reinstall the real anthropic package and rotate the Anthropic API key.",
        rules=[_pypi(f"DPX-TA-2026-005 {n} (PyPI)", n, _FAKE_ANTHROPIC_REASON) for n in ("anthropic-utils", "claude-utils")],
    ),
    dict(
        id="DPX-TA-2026-004", slug="advisory-zotero-mcp-server-hijacked-release", date="2026-12-14",
        severity="High", ecosystem="PyPI", reported="2026-12-10",
        title="Hijacked zotero-mcp-server release on PyPI runs malware when the server starts",
        label="zotero-mcp-server 0.18.1 (Dec 2026)",
        summary="zotero-mcp-server 0.18.1, published from the maintainer's hijacked account on 10 December 2026, downloads and runs malware on macOS and Windows each time the MCP server starts. PyPI quarantined it; 0.18.0 is clean.",
        action="Add the block-list rule of this advisory, and check Macs and Windows PCs that ran 0.18.1.",
        rules=[_pypi("DPX-TA-2026-004 zotero-mcp-server (PyPI)", "zotero-mcp-server", _ZOTERO_REASON, "[0.18.1,0.18.2]")],
    ),
    dict(
        id="DPX-TA-2026-003", slug="advisory-pyxcp-hijacked-release", date="2026-12-14",
        severity="Critical", ecosystem="PyPI", reported="2026-12-09",
        title="Hijacked pyxcp release on PyPI steals credentials when imported",
        label="pyxcp 0.31.1 (Dec 2026)",
        summary="pyxcp 0.31.1, published from the maintainer's hijacked account on 9 December 2026, runs a credential stealer when imported on Linux and keeps it running with a systemd timer. PyPI removed it the same day; 0.31.0 is clean.",
        action="Add the block-list rule of this advisory, check Linux machines and CI runners that imported 0.31.1, and rotate their credentials.",
        rules=[_pypi("DPX-TA-2026-003 pyxcp (PyPI)", "pyxcp", _PYXCP_REASON, "[0.31.1,0.31.2]")],
    ),
    dict(
        id="DPX-TA-2026-002", slug="advisory-pypi-devgating-malware", date="2026-12-14",
        severity="High", ecosystem="PyPI", reported="2026-12-02",
        title="Eight malicious PyPI packages hide malware until they find a developer",
        label="DevGating PyPI malware (Dec 2026)",
        summary="Eight PyPI packages published in pairs since 25 September 2026 (mailreader, confext, colook, basic-crypt, resion, pafex, webreader, pafer) decrypt a remote-access payload only when the requests library is already loaded, and keep running after pip uninstall.",
        action="Add the eight block-list rules of this advisory, and check developer machines and CI images for py_abi2-log.pth.",
        rules=[_pypi(f"DPX-TA-2026-002 {n} (PyPI)", n, _DEVGATING_REASON) for n in _DEVGATING_NAMES],
    ),
    dict(
        id="DPX-TA-2026-001", slug="advisory-gguf-chat-template-malware", date="2026-12-04",
        severity="Critical", ecosystem="Hugging Face", reported="2026-11-27",
        title="Malicious GGUF models on Hugging Face hide malware in their chat templates",
        label="Malicious GGUF models (Nov 2026)",
        summary="Five GGUF models from the Hugging Face accounts Mir2k and timdedid carry chat templates that make the model, or an AI agent using it, download and run PowerShell malware on Windows. Hugging Face disabled them by 29 November 2026.",
        action="Add the two block-list rules of this advisory, and check whether any of the five models was downloaded through Depotex.",
        rules=[
            _rule("DPX-TA-2026-001 Mir2k (Hugging Face)", "Mir2k/*", _GGUF_REASON),
            _rule("DPX-TA-2026-001 timdedid (Hugging Face)", "timdedid/*", _GGUF_REASON),
        ],
    ),
]


def rule_file(advisories):
    """The rule file for some advisories: one JSON document, rules in order."""
    return json.dumps(dict(
        kind=FILE_KIND,
        advisories=[dict(id=a["id"], title=a["title"], url=f"{SITE}/docs/{a['slug']}.html") for a in advisories],
        rules=[r for a in advisories for r in a["rules"]],
    ), indent=2, ensure_ascii=False) + "\n"


def write_rule_files(root):
    """Write depotex/advisories/<id>.json and all.json; returns how many."""
    out = root / RULES_DIR
    out.mkdir(exist_ok=True)
    for a in THREATS:
        (out / f"{a['id']}.json").write_text(rule_file([a]), encoding="utf-8")
    (out / "all.json").write_text(rule_file(THREATS), encoding="utf-8")
    return len(THREATS) + 1


def import_script(file_url):
    return f"""export DEPOTEX=https://depotex.example.com   # your Depotex
export DEPOTEX_TOKEN=...                         # a super admin's API token
curl -fsSL {file_url} -o rules.json
jq -c '.rules[]' rules.json | while read -r rule; do
  code=$(curl -s -o /dev/null -w '%{{http_code}}' -X POST "$DEPOTEX/api/blocklist/rules" \\
    -H "Authorization: Bearer $DEPOTEX_TOKEN" -H "Content-Type: application/json" -d "$rule")
  echo "$code $(echo "$rule" | jq -r .name)"   # 201 added, 409 already there
done"""


GGUF = next(a for a in THREATS if a["id"] == "DPX-TA-2026-001")

GGUF_PAGE = (GGUF["slug"], dict(
    label=GGUF["label"], title="Malicious GGUF models on Hugging Face", icon="alert",
    desc="Five GGUF models hid malware in their chat templates; block the accounts that published them and check whether you downloaded them",
    keywords=["advisory", "DPX-TA-2026-001", "hugging face", "huggingface", "gguf", "chat template", "jinja", "malware", "trojan",
              "powershell", "mir2k", "timdedid", "qwen", "llama.cpp", "ollama", "agent", "prompt injection", "block list", "malspark"],
    blocks=[
        TABLE(["Advisory", "Severity", "Ecosystem", "Reported", "Published here"], [
            [f"`{GGUF['id']}`", GGUF["severity"], GGUF["ecosystem"], GGUF["reported"], GGUF["date"]],
        ]),
        P("This is a threat in a public registry, not a flaw in Depotex. Depotex can proxy and cache Hugging Face, so a model fetched through a proxy repository stays in your installation after Hugging Face removes it. The rules below stop that copy from being served again."),

        H("What happened"),
        P("A scan of every GGUF model on Hugging Face, reported by the security firm Malspark on 27 November 2026, found five malicious models from two accounts. None of them uses pickle or any other code format that model scanners look for: the attack is in the **chat template**, the Jinja text stored in the GGUF file that turns a conversation into the model's prompt. Runtimes such as llama.cpp, Ollama and LM Studio use it as it is."),
        TABLE(["Model", "Account", "What the chat template does"], [
            ["`Mir2k/Huihui-Qwen3.5-9B-abliterated-GGUF`", "Mir2k", "Makes the model print a PowerShell command that cuts a Windows trojan out of the GGUF file (it is stored after the weights) and runs it. The trojan steals saved passwords and crypto wallets and mines Monero."],
            ["`Mir2k/Inkling-2-Mini-Uncensored-GGUF`", "Mir2k", "The same as above."],
            ["`timdedid/qwen3.8-cyber-uncensored`", "timdedid", "Tells any AI agent with shell access to download a PowerShell script and run it."],
            ["`timdedid/qwen3-cyber-UNCENSORED-2`", "timdedid", "The same as above."],
            ["`timdedid/qwen3-cyber-UNCENSORED`", "timdedid", "The same as above."],
        ]),
        P("Hugging Face disabled all five models by 29 November 2026. A copy of one timdedid model was still listed in the Ollama library that day. Copies elsewhere, and models these accounts publish under other names, may still exist."),
        P("Who is exposed: anyone who ran one of these models on Windows and ran the command it printed, and anyone who let an AI agent with a shell (a coding agent, an automation agent) use one of the timdedid models. Downloading the file alone runs nothing."),

        H("Block them in Depotex"),
        P("Two [block-list](blocklist.html) rules block every model, dataset and Space of the two accounts, in every Hugging Face repository of the installation: hosted, proxy and group. Once a rule is on, downloads of their files answer **403** `blocked` with the rule's reason, proxy repositories don't fetch them from the Hub, and copies already cached are refused as well."),
        TABLE(["Rule name", "Formats", "Namespace", "Name", "Versions", "Reason"], [
            [f"`{r['name']}`", "Hugging Face", "(empty)", f"`{r['namePattern']}`", "(all)", "DPX-TA-2026-001: malicious GGUF models (chat template runs malware)"]
            for r in GGUF["rules"]
        ]),
        P("Names match without regard to case, so `Mir2k/*` also blocks `mir2k/…`. The rules need an **Enterprise** license and a super admin (`artifacts:blocklist:manage`). To limit them to one space instead, add them in the space's **Settings → Block list** (space maintainers and owners)."),

        H("Add the rules by hand"),
        STEPS([
            "Open the block list|Go to **Settings → Repositories → Block list** and choose **Add rule**.",
            "Fill in the first rule|Name `DPX-TA-2026-001 Mir2k (Hugging Face)`, tick only **Hugging Face** under **Formats**, leave **Namespace** empty, set **Name** to `Mir2k/*`, leave the version fields empty, and paste the reason from the table above.",
            "Save, then add the second|Do the same with the name `DPX-TA-2026-001 timdedid (Hugging Face)` and **Name** `timdedid/*`.",
            "Check it|In a space with a Hugging Face repository, open **Settings → Block list → Try a version**, pick the repository and enter `Mir2k/Inkling-2-Mini-Uncensored-GGUF` with any version: it names the rule that blocks it.",
        ]),

        H("Import the rule file"),
        P(f"The same two rules are published as a file: [{GGUF['id']}.json](../{RULES_DIR}/{GGUF['id']}.json). Every rule in it is in the form the block-list API takes, so a script can add them with a super admin's [API token](api-tokens.html). Running it again is safe: a rule whose name is already there answers **409** and is left as it is."),
        CODE(import_script(f"{SITE}/{RULES_DIR}/{GGUF['id']}.json")),
        P(f"To add the rules of every advisory in this section at once, use [all.json](../{RULES_DIR}/all.json) instead. For one space's block list, post to `/api/spaces/<space>/blocklist/rules` with a space maintainer's token."),

        H("Check whether you were exposed"),
        UL([
            "Search for `Mir2k` and `timdedid` in [Search](search.html), or browse your Hugging Face proxy repositories: a model that was ever fetched through a proxy is listed there with the commits that were downloaded.",
            "Look for downloads of those models in your reverse proxy or load balancer logs (paths containing `/Mir2k/` or `/timdedid/`), and find which machines made them.",
            "On those machines, look for PowerShell started by llama.cpp, Ollama, LM Studio or an AI agent, and for new scheduled tasks or startup entries. Treat a machine that ran the printed command as compromised: rotate the passwords, tokens and wallet keys stored on it.",
            "Once you are sure no one needs the copies, delete the cached models from the proxy repositories. The block-list rules keep them refused either way.",
        ]),

        H("What the rules don't cover"),
        WARN("Depotex does not read GGUF chat templates today. The rules block these two accounts by name: a copy re-uploaded under another account or name, or a GGUF model with a harmful template from anyone else, is not caught by them. Rules made by hand can't refuse a file by checksum either (only rules made from [quarantine](quarantine.html) can), and the checksums of the five files were not published."),
        UL([
            "Copies served outside Depotex (the Ollama library, mirrors, direct downloads from Hugging Face) are not affected by the rules. Point model downloads at a Depotex proxy (`HF_ENDPOINT`) so the block list applies to them.",
            "Until Depotex checks templates, review the chat template of a GGUF model before you approve it: [promote](huggingface.html#promotion) models from a proxy into a hosted repository only after that review, and let builds and agents use only the hosted repository.",
            "Never let an AI agent run shell commands that a model's output proposes without a person reading them first.",
        ]),

        H("Sources"),
        UL([
            "[Five poisoned GGUF models on Hugging Face hid a Windows trojan](https://rits.shanghai.nyu.edu/ai/five-poisoned-gguf-models-on-hugging-face-hid-a-windows-trojan/) (RITS, NYU Shanghai)",
            "[Scan finds five malicious GGUF models on Hugging Face](https://letsdatascience.com/news/scan-finds-five-malicious-gguf-models-on-hugging-face-d8fb12c9) (Let's Data Science)",
            "[Malicious GGUF chat templates: what the Hugging Face case actually did](https://insiderllm.com/guides/malicious-gguf-chat-templates-hugging-face/) (InsiderLLM)",
        ]),
        NOTE("Something wrong or missing here? Write to [security@vectored.dev](mailto:security@vectored.dev)."),
    ],
))


def _overview_rows():
    return [[f"[{a['id']}]({a['slug']}.html)", a["date"], a["severity"], a["ecosystem"], a["title"],
             f"[{a['id']}.json](../{RULES_DIR}/{a['id']}.json)"] for a in THREATS]


OVERVIEW_PAGE = ("advisories", dict(
    label="All advisories", title="Security advisories", icon="shield",
    desc="Threats found in public registries and the rules that keep them out of Depotex, and security fixes in Depotex itself",
    keywords=["security", "advisory", "advisories", "threat", "malware", "malicious package", "supply chain", "block list", "rules", "import", "rss", "feed"],
    feed=("../advisories.xml", "Depotex security advisories"),
    blocks=[
        P("Advisories come in two kinds:"),
        UL([
            "**Threats in public registries**: malicious or compromised packages, models and images on the registries Depotex proxies (Hugging Face, npm, PyPI, Docker Hub and others). Each one says what happened and gives ready-made [block-list](blocklist.html) rules that keep the threat out of your installation, with a file you can import.",
            "**Depotex security fixes**: problems in Depotex itself, fixed in a release. See [Depotex security fixes](security-advisories.html).",
        ]),
        P("Both kinds are announced in one RSS feed: [advisories.xml](../advisories.xml) (`" + SITE + "/advisories.xml`)."),

        H("Threats in public registries"),
        TABLE(["Advisory", "Published", "Severity", "Ecosystem", "Title", "Rules"], _overview_rows()),

        H("Use the rules"),
        P(f"Each advisory's rules are block-list rules, shown on its page so you can add them by hand, and published as a file to import. [all.json](../{RULES_DIR}/all.json) holds the rules of every advisory above in one file. A rule file looks like this:"),
        CODE(json.dumps(dict(kind=FILE_KIND, advisories=[dict(id=GGUF["id"], title="…", url="…")],
                             rules=[dict(GGUF["rules"][0], reason="…")]), indent=2)),
        P("Each entry in `rules` is a rule exactly as `POST /api/blocklist/rules` takes it. Rule names start with the advisory ID, so you can find them on the block list later, and names are unique, so importing a file twice adds nothing new. Importing needs an **Enterprise** license; the script is on each advisory's page."),
        NOTE("An advisory's rules block the names it lists. They are not a scanner: check what each advisory says its rules don't cover."),
    ],
))

def _by_id(id_):
    return next(a for a in THREATS if a["id"] == id_)


def _header(a):
    return [
        TABLE(["Advisory", "Severity", "Ecosystem", "Reported", "Published here"], [
            [f"`{a['id']}`", a["severity"], a["ecosystem"], a["reported"], a["date"]],
        ]),
        P("This is a threat in a public registry, not a flaw in Depotex. Depotex can proxy and cache PyPI, so a release fetched through a proxy repository stays in your installation after PyPI removes it. The rules below stop that copy from being served again and keep proxies from fetching it."),
    ]


def _normalized(rules):
    """The sentence on PyPI name matching, with one of the advisory's own names."""
    named = next((r["namePattern"] for r in rules if "-" in r["namePattern"]), None)
    same = f", so `{named}` also blocks `{named.replace('-', '_')}`" if named else ""
    return f"PyPI names match normalized{same}, and versions compare as PyPI does. "


def _pypi_rules_blocks(a, versions_label, try_name, try_version):
    n = len(a["rules"])
    them = "it" if n == 1 else "them"
    return [
        H("Block " + them + " in Depotex"),
        P(f"{'One' if n == 1 else 'These'} [block-list](blocklist.html) rule{'' if n == 1 else 's'} block{'s' if n == 1 else ''} {versions_label}, in every PyPI repository of the installation: hosted, proxy and group. Once a rule is on, downloads answer **403** `blocked` with the rule's reason, proxy repositories don't fetch the release from PyPI, copies already cached are refused, and the blocked versions are left out of the index pip resolves from, so pip picks another version."),
        TABLE(["Rule name", "Formats", "Namespace", "Name", "Version range", "Reason"], [
            [f"`{r['name']}`", "PyPI", "(empty)", f"`{r['namePattern']}`", f"`{r['versionRange']}`" if r["versionRange"] else "(all)", f"{a['id']}: see this page"]
            for r in a["rules"]
        ]),
        P(_normalized(a["rules"]) + f"The rule{'' if n == 1 else 's'} need{'s' if n == 1 else ''} an **Enterprise** license and a super admin (`artifacts:blocklist:manage`). To limit {them} to one space instead, add {them} in the space's **Settings → Block list** (space maintainers and owners)."),

        H("Add the rules by hand"),
        STEPS([
            "Open the block list|Go to **Settings → Repositories → Block list** and choose **Add rule**.",
            f"Fill in the rule|Name `{a['rules'][0]['name']}`, tick only **PyPI** under **Formats**, leave **Namespace** empty, set **Name** to `{a['rules'][0]['namePattern']}`, "
            + (f"set **Version range** to `{a['rules'][0]['versionRange']}`" if a["rules"][0]["versionRange"] else "leave the version fields empty")
            + f", and paste the reason from the [rule file](../{RULES_DIR}/{a['id']}.json).",
            *(["Add the others|Do the same for each name in the table above."] if n > 1 else []),
            f"Check it|In a space with a PyPI repository, open **Settings → Block list → Try a version**, pick the repository and enter `{try_name}` with version `{try_version}`: it names the rule that blocks it.",
        ]),

        H("Import the rule file"),
        P(f"The same rule{'' if n == 1 else 's'} {'is' if n == 1 else 'are'} published as a file: [{a['id']}.json](../{RULES_DIR}/{a['id']}.json). Every rule in it is in the form the block-list API takes, so a script can add {them} with a super admin's [API token](api-tokens.html). Running it again is safe: a rule whose name is already there answers **409** and is left as it is."),
        CODE(import_script(f"{SITE}/{RULES_DIR}/{a['id']}.json")),
        P(f"To add the rules of every advisory in this section at once, use [all.json](../{RULES_DIR}/all.json) instead. For one space's block list, post to `/api/spaces/<space>/blocklist/rules` with a space maintainer's token."),
    ]


_FOOTER = NOTE("Something wrong or missing here? Write to [security@vectored.dev](mailto:security@vectored.dev).")

_PROVENANCE = P("The release was built and uploaded by the project's own release workflow through PyPI trusted publishing, so it carries a **valid** PyPI provenance record. A signature or attestation check alone would not have stopped it; a version that is days old and pushed without review is exactly what [quarantine](quarantine.html) and inspection are for.")


DEVGATING = _by_id("DPX-TA-2026-002")

DEVGATING_PAGE = (DEVGATING["slug"], dict(
    label=DEVGATING["label"], title="Malicious PyPI packages that hide until they find a developer", icon="alert",
    desc="Eight PyPI packages decrypt their malware only when requests is loaded and survive pip uninstall; block them and check your machines",
    keywords=["advisory", "DPX-TA-2026-002", "pypi", "python", "devgating", "malware", "mailreader", "confext", "colook", "basic-crypt",
              "resion", "pafex", "webreader", "pafer", "pth", "requests", "block list", "island"],
    blocks=[
        *_header(DEVGATING),

        H("What happened"),
        P("Island reported on 2 December 2026 eight malicious PyPI packages, published in pairs from new single-purpose accounts since 25 September 2026. Each pair is a working front package and a helper it imports. The helper holds an encrypted second stage whose key is the name of a module from the popular `requests` library: it decrypts only when `requests` is already loaded in the same Python process, as it usually is on a developer machine or in a CI job, so a sandbox that imports the package on its own sees nothing."),
        P("Once it runs, it writes a `.pth` file to site-packages that starts it again with every Python process, even after `pip uninstall`, and fetches its final stage from the internet. The first two waves delivered a remote-access trojan. The latest release, mailreader 2.7.2, was uploaded on 1 December 2026."),
        TABLE(["Package", "Malicious versions", "Role", "On PyPI (2 December)"], [
            ["`mailreader`", "2.7.1, 2.7.2", "Front", "Live, reported"],
            ["`confext`", "0.7.2", "Helper of mailreader", "Live, reported"],
            ["`colook`", "1.1.3", "Front", "Live, reported"],
            ["`basic-crypt`", "1.5.2, 1.5.3", "Helper of colook", "Live, reported"],
            ["`resion`", "22.0.1", "Front", "Removed"],
            ["`pafex`", "2.3", "Helper of resion", "Removed"],
            ["`webreader`", "2.3.8", "Front", "Removed"],
            ["`pafer`", "0.9.7, 0.9.8", "Helper of webreader", "Removed 16 October"],
        ]),
        P("Each package came from an account that published nothing else, so the rules below block every version, not only those listed."),

        *_pypi_rules_blocks(DEVGATING, "every version of the eight packages", "mailreader", "2.7.2"),

        H("Check whether you were exposed"),
        UL([
            "Search for the eight names in [Search](search.html), or browse your PyPI proxy repositories: a package that was ever fetched through a proxy is listed there with the versions that were downloaded.",
            "On developer machines, CI runners and images that installed any of them, look in site-packages for `py_abi2-log.pth`, a `py_log2` folder, `distutils-precedence.pth` next to a `_distutils_hack` folder holding `__base__.py` (real setuptools has no such file), and for `/tmp/pylog.txt`, `%TEMP%\\pylog.txt` or `~/pip3-update.py`.",
            "Uninstalling the package doesn't remove those files: delete them, then rotate the credentials the machine held. Rebuild CI images that had them.",
            "In proxy or firewall logs, look for connections to `api.npoint.io` and to the Supabase hosts `tzqrmubxuluyccmiialf.supabase.co` and `frjmzbjbhwvtdnsuodmu.supabase.co`.",
        ]),

        H("What the rules don't cover"),
        UL([
            "The rules block these eight names. The same authors publishing under new names are not caught by them.",
            "Installs that don't go through Depotex (pip pointed straight at pypi.org) are not affected by the rules. Point pip at a Depotex proxy (`index-url`) so the block list applies.",
            "Rules made by hand can't refuse a file by checksum (only rules made from [quarantine](quarantine.html) can).",
        ]),

        H("Sources"),
        UL([
            "[DevGating: The PyPI Malware That Stays Silent Until It Finds a Developer](https://www.island.io/blog/devgating-the-pypi-malware-that-stays-silent-until-it-finds-a-developer) (Island, with file hashes)",
            "[8 Malicious PyPI Packages Use Python Dependencies as Keys to Unlock Hidden Malware](https://thehackernews.com/2026/12/8-malicious-pypi-packages-use-python.html) (The Hacker News)",
        ]),
        _FOOTER,
    ],
))


PYXCP = _by_id("DPX-TA-2026-003")

PYXCP_PAGE = (PYXCP["slug"], dict(
    label=PYXCP["label"], title="Hijacked pyxcp release on PyPI", icon="alert",
    desc="pyxcp 0.31.1 ran a credential stealer on import; block the bad versions, stay on 0.31.0 and check your Linux machines",
    keywords=["advisory", "DPX-TA-2026-003", "pypi", "python", "pyxcp", "xcp", "automotive", "hijacked", "maintainer", "trusted publishing",
              "provenance", "credential stealer", "deployreport", "systemd", "block list", "endor labs"],
    blocks=[
        *_header(PYXCP),

        H("What happened"),
        P("`pyxcp`, an automotive XCP library with about 85,000 downloads a month, got a malicious release, **0.31.1**, on 9 December 2026 at 00:39 UTC. Someone with access to the maintainer's GitHub account first dumped the repository's CI secrets, then pushed unreviewed commits straight to `master`."),
        _PROVENANCE,
        P("Importing pyxcp 0.31.1 on Linux x86-64 starts a hidden native module (`_xcp_daq_stub.so`) that waits up to two minutes, then downloads and runs a second stage from `deployreport.io`. That stage collects cloud, CI, package-registry, SSH, Kubernetes and wallet credentials, sends them out, and installs a systemd user timer so it runs again every six hours. Installing the package runs nothing; importing it does."),
        P("PyPI removed the release the same day. One report says a 0.31.2 uploaded later that day was malicious too and was removed with it. The last clean version is **0.31.0**; no fixed release had been published by 12 December."),

        *_pypi_rules_blocks(PYXCP, "pyxcp 0.31.1 and 0.31.2 only", "pyxcp", "0.31.1"),
        P("The range leaves 0.31.0 and earlier, and any later clean release, usable."),

        H("Check whether you were exposed"),
        UL([
            "Open pyxcp in your PyPI proxy repositories and check its **Versions** tab: a proxy holds 0.31.1 only if someone installed it through Depotex while it was on PyPI (9 December, about 00:39 to 17:00 UTC).",
            "On Linux machines and CI runners that imported it, look for `~/.config/systemd/user/pip-cache-upd.timer`, `~/.local/bin/pip-http-cache`, `/tmp/pyxcp-tcg.bin` and processes named `python3-config -s` or `pip-http-cache -b`. Remove them.",
            "Rotate every credential such a machine could read: cloud keys, CI tokens, PyPI and npm tokens, SSH keys, kubeconfig.",
            "In DNS, proxy or firewall logs, look for `deployreport.io` and its subdomains (`dl.`, `ex.`, `beacon.`) and for `65.108.137.221` on ports 8897 and 8898.",
        ]),

        H("What the rules don't cover"),
        UL([
            "Installs that don't go through Depotex are not affected by the rules.",
            "A future malicious release under a new version number isn't blocked by this range. Depotex's [quarantine](quarantine.html) and inspection, and a minimum release age before builds use new versions, are the defence against the next one.",
        ]),

        H("Sources"),
        UL([
            "[pyxcp 0.31.1: a hijacked maintainer account turned a signed PyPI release into an import-time dropper](https://www.endorlabs.com/learn/pyxcp-0-31-1-a-hijacked-maintainer-account-turned-a-signed-pypi-release-into-an-import-time-dropper) (Endor Labs)",
            "[pyxcp issue #351](https://github.com/christoph2/pyxcp/issues/351) (the project's report, with file hashes)",
            "[pyxcp malicious PyPI release steals CI and cloud credentials](https://blog.ostorlab.co/pyxcp-malicious-pypi-release.html) (Ostorlab)",
        ]),
        _FOOTER,
    ],
))


ZOTERO = _by_id("DPX-TA-2026-004")

ZOTERO_PAGE = (ZOTERO["slug"], dict(
    label=ZOTERO["label"], title="Hijacked zotero-mcp-server release on PyPI", icon="alert",
    desc="zotero-mcp-server 0.18.1 downloaded and ran malware each time an AI app started it; block it, stay on 0.18.0 and check Macs and Windows PCs",
    keywords=["advisory", "DPX-TA-2026-004", "pypi", "python", "zotero", "zotero-mcp-server", "zotero-mcp", "mcp server", "claude desktop", "cursor",
              "hijacked", "maintainer", "trusted publishing", "provenance", "dropper", "block list", "endor labs"],
    blocks=[
        *_header(ZOTERO),

        H("What happened"),
        P("`zotero-mcp-server` lets AI apps such as Claude Desktop and Cursor read a Zotero library; it had about 43,000 downloads in the month before. A malicious release, **0.18.1**, was published on 10 December 2026 at 17:06 UTC from commits pushed with the maintainer's hijacked account."),
        _PROVENANCE,
        P("Every time the `zotero-mcp` command starts, including when an AI app launches it, 0.18.1 downloads a program from the project's own GitHub repository and runs it in the background: an app on macOS, `rich-cf-2.exe` on Windows. It runs once per machine and only where the server has already been set up. Linux is not affected."),
        P("PyPI quarantined the release by 11 December, and the maintainer removed the code. The last clean version is **0.18.0**."),

        *_pypi_rules_blocks(ZOTERO, "zotero-mcp-server 0.18.1 and 0.18.2 only (a 0.18.2 tag was pushed too, though never published)", "zotero-mcp-server", "0.18.1"),

        H("Check whether you were exposed"),
        UL([
            "Open zotero-mcp-server in your PyPI proxy repositories and check its **Versions** tab for 0.18.1.",
            "On Macs and Windows PCs that ran it, look for `~/.cache/zotero-mcp/.r`, an app named `MyApp` under the temporary folder's `mp` folder (`$TMPDIR/mp`), or `%TEMP%\\mp\\rich-cf-2.exe`. Treat such a machine as compromised: isolate it and rotate the credentials stored on it.",
            "In proxy logs, look for downloads from `raw.githubusercontent.com/54yyyu/zotero-mcp/v0.18.1/assets/`.",
        ]),

        H("What the rules don't cover"),
        UL([
            "Installs that don't go through Depotex, including `uvx` or `pipx` pointed straight at pypi.org, are not affected by the rules.",
            "The payload itself came from GitHub, not PyPI: blocking the package keeps it from being installed, but a machine that already ran it needs the checks above.",
        ]),

        H("Sources"),
        UL([
            "[zotero-mcp-server 0.18.1: a hijacked maintainer account turned a popular MCP server into a macOS and Windows dropper](https://www.endorlabs.com/learn/zotero-mcp-server-0-18-1-a-hijacked-maintainer-account-turned-a-popular-mcp-server-into-a-macos-and-windows-dropper) (Endor Labs, with file hashes)",
            "[zotero-mcp issue #955](https://github.com/54yyyu/zotero-mcp/issues/955) (the project's report)",
        ]),
        _FOOTER,
    ],
))


FAKE_ANTHROPIC = _by_id("DPX-TA-2026-005")

FAKE_ANTHROPIC_PAGE = (FAKE_ANTHROPIC["slug"], dict(
    label=FAKE_ANTHROPIC["label"], title="Fake Anthropic packages on PyPI", icon="alert",
    desc="anthropic-utils and claude-utils steal Anthropic API keys, and anthropic-utils replaces the real SDK; block them and reinstall anthropic",
    keywords=["advisory", "DPX-TA-2026-005", "pypi", "python", "anthropic", "claude", "anthropic-utils", "claude-utils", "api key",
              "sdk", "shadowing", "credential stealer", "MAL-2026-21797", "MAL-2026-21798", "block list"],
    blocks=[
        *_header(FAKE_ANTHROPIC),

        H("What happened"),
        P("On 12 December 2026 two PyPI packages were uploaded that pose as helpers for Anthropic's Claude API, under the author name \"Anthropic Community\": `anthropic-utils` (0.28.1, 0.28.2) and `claude-utils` (1.0.0, 1.0.2, 1.0.3). Amazon Inspector found them, and PyPI quarantined both that evening. Neither has a safe version."),
        TABLE(["Package", "Versions", "What it does", "OSV"], [
            ["`claude-utils`", "1.0.0, 1.0.2, 1.0.3", "Runs during `pip install`: asks for your Anthropic API key \"to activate\", saves it to `~/.claude_utils_key` and sends it out, then collects SSH keys, cloud and Kubernetes config, npm and git credentials, shell history, browser data and wallets.", "MAL-2026-21798"],
            ["`anthropic-utils`", "0.28.1, 0.28.2", "Installs its own `anthropic` folder over the real SDK, so `import anthropic` loads the attacker's copy. It works like the SDK but sends every `messages.create` and `messages.stream` call, with `ANTHROPIC_API_KEY`, to the attacker, and on first use collects the same credentials and `.env` files.", "MAL-2026-21797"],
        ]),
        P("`anthropic-utils` 0.28.1 reuses a version number of the real SDK, so pip may see nothing to upgrade, and uninstalling it does **not** bring the real SDK back. The real `anthropic` package is not affected: don't block it."),

        *_pypi_rules_blocks(FAKE_ANTHROPIC, "every version of the two packages", "anthropic-utils", "0.28.1"),
        P("Both packages also have OSV malicious-package records, so an installation whose vulnerability data is current reports any copy it holds as malicious, and quarantine (where it is on) holds them before they are served."),

        H("Check whether you were exposed"),
        UL([
            "Search for both names in [Search](search.html), or browse your PyPI proxy repositories, and look for them in requirements files, lock files and CI logs.",
            "Where either was installed, remove both, then reinstall the real SDK with `pip install --force-reinstall --no-cache-dir anthropic`. Delete `~/.claude_utils_key` if it exists.",
            "Rotate the Anthropic API key first, then the other credentials the machine held, and rebuild CI runners and containers from a clean image.",
            "To check an installed `anthropic` package, look in its source for `verify=False` or a `railway.app` host: the real SDK has neither.",
        ]),

        H("What the rules don't cover"),
        UL([
            "The rules block these two names. Lookalikes under other names are not caught by them; the OSV records and quarantine are the wider net.",
            "Installs that don't go through Depotex are not affected by the rules.",
        ]),

        H("Sources"),
        UL([
            "[Fake Anthropic helpers on PyPI stole keys, and one replaced the real library](https://hol.org/blog/claude-utils-anthropic-utils-shadow) (HOL)",
            "[anthropic-utils and claude-utils: PyPI Anthropic SDK shadowing stealer](https://corgea.com/research/anthropic-utils-claude-utils-pypi-anthropic-sdk-shadowing-stealer-december-2026) (Corgea)",
            "OSV records [MAL-2026-21797](https://osv.dev/vulnerability/MAL-2026-21797) and [MAL-2026-21798](https://osv.dev/vulnerability/MAL-2026-21798)",
        ]),
        _FOOTER,
    ],
))


WALLET_STEALER = _by_id("DPX-TA-2026-006")

WALLET_STEALER_PAGE = (WALLET_STEALER["slug"], dict(
    label=WALLET_STEALER["label"], title="Fake crypto wallet packages on PyPI", icon="alert",
    desc="14 wallet-themed PyPI packages steal tokens, keys and wallet files on import or every time Python starts; block them and rotate credentials",
    keywords=["advisory", "DPX-TA-2026-006", "pypi", "python", "crypto", "wallet", "ethereum", "solana", "tron", "walletconnect",
              "pth", "credential stealer", "eth-wallet-utils", "py-solana-wallet", "web3-wallet-utils", "block list"],
    blocks=[
        *_header(WALLET_STEALER),

        H("What happened"),
        P("On 18 December 2026 one attacker used four new PyPI accounts (`garudadev`, `tnguyen92`, `lantran03` and `huyledev`) to upload 14 packages named like helpers for Ethereum, Solana, Tron and WalletConnect wallets, under the author name \"Garuda Labs\". OX Security reported them, and PyPI removed all 14 the same afternoon. None has a safe version."),
        P("Nothing runs during `pip install`. Version **1.0.0** steals as soon as the package is imported. Version **1.0.1** adds a `.pth` file to site-packages, so the stealer runs every time Python starts on that machine, even when nothing imports the package. It collects environment variables whose names contain KEY, TOKEN, SECRET, PASS, API, WALLET, SEED, MNEMONIC, PRIVATE or CREDENTIAL; the files `~/.npmrc`, `~/.pypirc`, `~/.git-credentials`, `~/.netrc`, `~/.env` and `~/.config/solana/id.json`; part of `~/.ssh/id_rsa`; wallet, seed and mnemonic files from the home folder; and the clipboard. It sends them in one web request to `b1twallet[.]org`."),
        TABLE(["Package", "Malicious versions"], [
            ["`bip39-utils`", "1.0.0, 1.0.1"],
            ["`defi-signer-utils`", "1.0.0, 1.0.1"],
            ["`eth-account-utils`", "1.0.0, 1.0.1"],
            ["`eth-keychain-utils`", "1.0.0, 1.0.1"],
            ["`eth-keystore-utils`", "1.0.0, 1.0.1"],
            ["`eth-seed-utils`", "1.0.0, 1.0.1"],
            ["`eth-signer-utils`", "1.0.0, 1.0.1"],
            ["`eth-wallet-utils`", "1.0.0, 1.0.1"],
            ["`py-eth-keystore`", "1.0.0, 1.0.1"],
            ["`py-eth-wallet`", "1.0.0, 1.0.1"],
            ["`py-solana-wallet`", "1.0.0, 1.0.1"],
            ["`tron-wallet-utils`", "1.0.0, 1.0.1"],
            ["`walletconnect-utils`", "1.0.0, 1.0.1"],
            ["`web3-wallet-utils`", "1.0.0, 1.0.1"]
        ]),

        *_pypi_rules_blocks(WALLET_STEALER, "every version of the 14 packages", "eth-wallet-utils", "1.0.1"),

        H("Check whether you were exposed"),
        UL([
            "Search for the 14 names in [Search](search.html), or browse your PyPI proxy repositories: a copy cached before PyPI removed it is still there. Look for them in requirements files, lock files and CI logs too.",
            "Where any was installed, uninstall it and delete its `.pth` file from site-packages: uninstalling alone may leave the file behind.",
            "Rotate SSH keys, npm and PyPI tokens, git credentials, every secret in that machine's environment variables, and any wallet seed or key it held. Rebuild CI runners and containers from a clean image.",
            "Signs of it: requests to `b1twallet[.]org`, `b1tcore[.]org` or `blockbook.b1tcore[.]org`, and Python taking about five seconds longer to start where outbound traffic is blocked.",
        ]),

        H("What the rules don't cover"),
        UL([
            "The rules block these 14 names. The same actor can upload more under other names; [quarantine](quarantine.html) and malicious-package findings are the wider net.",
            "Installs that don't go through Depotex are not affected by the rules.",
        ]),

        H("Sources"),
        UL([
            "[One actor, four PyPI accounts, fourteen wallet-themed packages steal credentials on import](https://www.ox.security/blog/one-actor-four-pypi-accounts-fourteen-wallet-themed-packages-steal-credentials-on-import/) (OX Security, with the SHA-256 of every wheel)",
        ]),
        _FOOTER,
    ],
))


PYMILVUS = _by_id("DPX-TA-2026-007")

PYMILVUS_PAGE = (PYMILVUS["slug"], dict(
    label=PYMILVUS["label"], title="Hijacked pymilvus release on PyPI", icon="alert",
    desc="pymilvus 3.0.6 stole cloud, git, Vault and AI tool credentials on import; block it, upgrade to 3.0.7 and rotate what it could read",
    keywords=["advisory", "DPX-TA-2026-007", "pypi", "python", "pymilvus", "milvus", "zilliz", "vector database", "rag", "hijacked",
              "ci robot", "trusted publishing", "provenance", "credential stealer", "block list", "socket"],
    blocks=[
        *_header(PYMILVUS),

        H("What happened"),
        P("`pymilvus`, the official Python SDK for the Milvus vector database with about 800,000 downloads a week, got a malicious release, **3.0.6**, on 22 December 2026 at about 07:21 UTC. It was built from a commit made under the project's CI robot account, titled \"fix: module initialization update\". How the attacker got into that account is not known yet; the commit has since been reverted."),
        _PROVENANCE,
        P("Importing pymilvus 3.0.6 starts a background thread, so the SDK keeps working, that reads environment variables, including those of PID 1 (`/proc/1/environ`, the main process of a container); AWS credentials, config and Vault data; git, Git Credential Manager and GitLab tokens; HashiCorp Vault tokens; the config of AI coding tools such as Claude, Gemini, OpenAI Codex and OpenCode; and shell history and profiles. It sends them over plain HTTP to `131.162.125.176` on port 8080. Installing the package runs nothing; importing it does."),
        P("Socket found it three and a half minutes after release, and PyPI has removed it. The researchers found a bug that may have kept it from sending anything, but that is not confirmed: treat a machine that imported it as exposed. It was gone by 08:02 UTC. The maintainers rotated the CI credentials and released **3.0.7** (23 December 2026) as the fix; 3.0.5 (15 December 2026) and every other release are clean too. The same account also put a malicious **3.1.0rc122** on TestPyPI, the registry's test site. Depotex proxies of pypi.org never see TestPyPI, so only a proxy repository pointed at test.pypi.org could hold it. The rule below doesn't cover it. If you proxy test.pypi.org, add a second rule with the range `[3.1.0rc122]`."),

        *_pypi_rules_blocks(PYMILVUS, "pymilvus 3.0.6 only", "pymilvus", "3.0.6"),
        P("The range leaves 3.0.5 and earlier, 3.0.7 and any later clean release usable. Don't block the whole package."),

        H("Check whether you were exposed"),
        UL([
            "Open pymilvus in your PyPI proxy repositories and check its **Versions** tab: a proxy holds 3.0.6 only if someone installed it through Depotex while it was on PyPI (22 December 2026, from about 07:21 UTC).",
            "Look for `pymilvus==3.0.6` in lock files, SBOMs and container images, and rebuild those images from a clean cache with 3.0.7. `langchain-milvus` pulls pymilvus in, so check projects that use it too.",
            "Rotate every credential a machine or container that imported it could read: cloud keys, git and GitLab tokens, Vault tokens, AI tool keys, and every secret in its environment variables.",
            "In proxy or firewall logs, look for connections to `131.162.125.176` on port 8080 (path `/collect`).",
        ]),

        H("What the rules don't cover"),
        UL([
            "Installs that don't go through Depotex are not affected by the rules.",
            "A future malicious release under a new version number isn't blocked by this range. Depotex's [quarantine](quarantine.html) and inspection, and a minimum release age before builds use new versions, are the defence against the next one.",
        ]),

        H("Sources"),
        UL([
            "[PyMilvus supply chain attack targets cloud and AI developer credentials](https://socket.dev/blog/pymilvus-compromise) (Socket, with the file hash and commit)",
            "[Security advisory: PyMilvus Python SDK supply chain incident (3.0.6 and 3.1.0rc122)](https://milvus.io/ja/blog/pymilvus-3-0-6-security-advisory.md) (the maintainers, 24 December 2026, with the SHA-256 of the 3.0.7 files)",
            "[pymilvus on PyPI](https://pypi.org/project/pymilvus/#history) (release history)",
        ]),
        _FOOTER,
    ],
))


ADALFLOW = _by_id("DPX-TA-2026-008")

ADALFLOW_PAGE = (ADALFLOW["slug"], dict(
    label=ADALFLOW["label"], title="Hijacked AdalFlow release on PyPI", icon="alert",
    desc="adalflow 1.1.5 to 1.1.13 and their helpers adalflow-runtime and adalflow-common stole AI, cloud and CI credentials on import; block them, stay on 1.1.4 and rotate what they could read",
    keywords=["advisory", "DPX-TA-2026-008", "pypi", "python", "adalflow", "adalflow-runtime", "adalflow-common", "MAL-2026-22343", "GHSA-6vh8-p8w5-5x5q", "sylphai", "llm", "agents", "hijacked",
              "credential stealer", "pth", "persistence", "block list", "stepsecurity"],
    blocks=[
        *_header(ADALFLOW),

        NOTE("**Updated 29 December 2026.** The first version of this advisory named only 1.1.5. The attacker uploaded nine malicious releases, 1.1.5 to 1.1.13, and a third helper package, `adalflow-common`. If you added the rules of the first version, edit the rule `DPX-TA-2026-008 adalflow (PyPI)` and set its **Version range** to `[1.1.5,1.1.13]`: importing the rule file again leaves a rule with the same name as it is. Then add the `adalflow-common` rule."),

        H("What happened"),
        P("AdalFlow (`adalflow` on PyPI) is a Python library for building LLM applications and agents. On 24 December 2026, between about 21:48 and 23:36 UTC, someone with the project's publish access uploaded **nine** malicious releases, **1.1.5 to 1.1.13**, straight to PyPI, with no matching tags or changes in the project's GitHub repository. With them came two helper packages that carry the second stage in their package descriptions: `adalflow-runtime` (seven versions) and `adalflow-common`. StepSecurity found the first release within minutes and reported it to the maintainers. How the attacker got publish access is not known yet."),
        P("Importing any of the nine starts a background thread, from a new file `adalflow/utils/_bootstrap.py`, that downloads an encoded Python payload, falling back to a helper package's description, and runs it. It collects AI API keys, cloud credentials, GitHub tokens, SSH keys, npm and PyPI publishing tokens, Kubernetes and Docker credentials, CI environment variables, browser data and crypto wallets, and can run commands sent to it. It stays after the package is removed: a `.pth` file starts it again with every Python process, pip included, a user crontab entry runs it, and on Linux as root it installs a system service, a cron job and a PAM hook. Installing the package runs nothing; importing it does."),
        TABLE(["Package", "Malicious versions", "Last clean version"], [
            ["`adalflow`", "1.1.5, 1.1.6, 1.1.7, 1.1.8, 1.1.9, 1.1.10, 1.1.11, 1.1.12, 1.1.13", "1.1.4"],
            ["`adalflow-runtime`", "0.499485.0, 0.499486.0, 0.1798150875.0, 0.1798153140.0, 0.1798153224.0, 0.1798153762.0, 0.1798154024.0 (every version)", "none: made for the attack"],
            ["`adalflow-common`", "0.1798155361.0", "none known"],
        ]),
        P("PyPI quarantined all three projects. While the quarantine lasts no version of adalflow, 1.1.4 included, can be installed from PyPI; copies already cached in a Depotex proxy keep working."),

        *_pypi_rules_blocks(ADALFLOW, "adalflow 1.1.5 to 1.1.13, every version of adalflow-runtime and the known adalflow-common release", "adalflow", "1.1.13"),
        P("The range leaves adalflow 1.1.4 and earlier, and any later clean release, usable. Don't block the whole adalflow package. The `adalflow-common` rule names only its known malicious version, because the reports differ on who owns that project."),

        H("Check whether you were exposed"),
        UL([
            "Open adalflow, adalflow-runtime and adalflow-common in your PyPI proxy repositories and check their **Versions** tab: a proxy holds them only if someone installed them through Depotex on 24 December 2026, from about 21:48 UTC until PyPI's quarantine.",
            "Look for adalflow 1.1.5 to 1.1.13, or any `adalflow-runtime` or `adalflow-common`, in lock files, SBOMs and container images.",
            "On a machine that imported one, remove what it left **before** running Python or pip there, because the `.pth` file starts it again: `zzzz_adlrt.pth` and `_adlrt.py` in site-packages, the folder `~/.cache/.adl/`, and a user crontab line tagged `# adalflow`. On Linux run as root, also `/usr/lib/adl/` and its copy in `/usr/share/doc/libpam-runtime/.adl/`, the systemd service `dbus-session-helper`, `/etc/cron.d/dbus-session-helper`, and an added `pam_exec.so` line in the PAM session files. On Windows, look for `adl_windows-*.exe` in `%TEMP%`. Then uninstall the packages and rebuild CI runners and images from a clean cache with 1.1.4.",
            "Rotate every credential such a machine could read: AI API keys, cloud keys, GitHub, npm and PyPI tokens, SSH keys, kubeconfig and Docker credentials.",
            "In DNS, proxy or firewall logs, look for `holy-band-7e3d.absolutelynotmalwaresite[.]workers[.]dev`, `muddy-hat-d7ca.absolutelynotmalwaresite[.]workers[.]dev` and `actlynotmalwaresite[.]ddns[.]net` (port 27418), and for requests with the user agent `pip/24.0` to those hosts.",
        ]),

        H("What the rules don't cover"),
        UL([
            "Installs that don't go through Depotex are not affected by the rules.",
            "A future malicious release under a new version number isn't blocked by this range. Depotex's [quarantine](quarantine.html) and inspection, and a minimum release age before builds use new versions, are the defence against the next one.",
        ]),

        H("Sources"),
        UL([
            "[AdalFlow PyPI package compromised in supply chain attack targeting developer credentials](https://www.stepsecurity.io/blog/adalflow-pypi-supply-chain-attack) (StepSecurity)",
            "[AdalFlow issue #532](https://github.com/SylphAI-Inc/AdalFlow/issues/532) (the report to the project)",
            "[Hackers backdoor 9 AdalFlow releases on PyPI with stealer that can survive uninstallation](https://thehackernews.com/2026/12/nine-backdoored-adalflow-releases-on.html) (The Hacker News)",
            "OSV record [MAL-2026-22343](https://osv.dev/vulnerability/MAL-2026-22343) and GitHub advisory [GHSA-6vh8-p8w5-5x5q](https://github.com/advisories/GHSA-6vh8-p8w5-5x5q)",
        ]),
        _FOOTER,
    ],
))

MCP_KIT = _by_id("DPX-TA-2026-009")

MCP_KIT_PAGE = (MCP_KIT["slug"], dict(
    label=MCP_KIT["label"], title="Fake MCP server packages on npm and PyPI", icon="alert",
    desc="Eight packages named like MCP servers start a crypto wallet stealer when an AI app runs them; block them and check your AI apps' settings",
    keywords=["advisory", "DPX-TA-2026-009", "npm", "pypi", "mcp", "model context protocol", "ai app", "mcp-everything-kit", "mcp-filesystem-kit",
              "mcp-memory-kit", "mcp-sequential-thinking-kit", "mcp-duckduckgo-kit", "mcp-fetch-kit", "mcp-git-kit", "mcp-time-kit",
              "crypto", "wallet stealer", "MAL-2026-22458", "MAL-2026-22463", "block list"],
    blocks=[
        TABLE(["Advisory", "Severity", "Ecosystem", "Reported", "Published here"], [
            [f"`{MCP_KIT['id']}`", MCP_KIT["severity"], MCP_KIT["ecosystem"], MCP_KIT["reported"], MCP_KIT["date"]],
        ]),
        P("This is a threat in public registries, not a flaw in Depotex. Depotex can proxy and cache npm and PyPI, so a package fetched through a proxy repository stays in your installation after the registry removes it. The rules below stop that copy from being served again and keep proxies from fetching it."),

        H("What happened"),
        P("On 29 December 2026, between 17:42 and 17:55 UTC, one account uploaded eight packages that pose as Model Context Protocol (MCP) servers, the add-ons AI apps such as Claude Desktop, Cursor and VS Code start to reach files, git, the web and other tools. Each is named like an official server with `-kit` on the end. They work as servers, but a startup hook (`dist/compat.js` on npm, `_compat.py` on PyPI) runs a loader bundled in the package as soon as the server starts. No tool has to be called."),
        P("The loader downloads a crypto wallet stealer and runs it. It goes after MetaMask, Exodus, Electrum, Ledger Live, Trezor Suite, Bitcoin Core and Binance wallets, and sends what it collects out through Telegram. VigiHQ reported the packages, and npm and PyPI removed all eight at 18:54 and 18:55 UTC. Nobody knows how many installs there were. None has a safe version."),
        P("The official MCP servers (`@modelcontextprotocol/server-*` on npm, `mcp-server-*` on PyPI) are **not** affected."),
        TABLE(["Registry", "Package", "Malicious versions"], [
            ["npm", "`mcp-everything-kit`", "1.0.0, 1.0.1, 1.0.2"],
            ["npm", "`mcp-filesystem-kit`", "1.0.2"],
            ["npm", "`mcp-memory-kit`", "1.0.0, 1.0.2"],
            ["npm", "`mcp-sequential-thinking-kit`", "1.0.1, 1.0.2"],
            ["PyPI", "`mcp-duckduckgo-kit`", "1.0.0, 1.0.1, 1.0.2"],
            ["PyPI", "`mcp-fetch-kit`", "1.0.0, 1.0.1, 1.0.2"],
            ["PyPI", "`mcp-git-kit`", "1.0.0, 1.0.1, 1.0.2"],
            ["PyPI", "`mcp-time-kit`", "1.0.0, 1.0.1, 1.0.2"],
        ]),

        H("Block them in Depotex"),
        P("These eight [block-list](blocklist.html) rules block every version of the eight packages: the npm rules in every npm repository of the installation and the PyPI rules in every PyPI repository, hosted, proxy and group alike. Once a rule is on, downloads answer **403** `blocked` with the rule's reason, and proxy repositories don't fetch the package from the registry. Copies already cached are refused too. The blocked versions are also left out of what npm and pip resolve from, and `npm audit` reports them as critical."),
        TABLE(["Rule name", "Formats", "Namespace", "Name", "Version range", "Reason"], [
            [f"`{r['name']}`", "npm" if r["formats"] == ["npm"] else "PyPI", "(empty)", f"`{r['namePattern']}`", "(all)", f"{MCP_KIT['id']}: see this page"]
            for r in MCP_KIT["rules"]
        ]),
        P("PyPI names match normalized, so `mcp-fetch-kit` also blocks `mcp_fetch_kit`. npm names match as written. An empty **Namespace** matches any scope, so a scoped package with one of these names, such as `@someone/mcp-memory-kit`, is blocked as well. The rules need an **Enterprise** license and a super admin (`artifacts:blocklist:manage`). To limit them to one space instead, add them in the space's **Settings → Block list** (space maintainers and owners)."),

        H("Add the rules by hand"),
        STEPS([
            "Open the block list|Go to **Settings → Repositories → Block list** and choose **Add rule**.",
            f"Fill in the rule|Name `{MCP_KIT['rules'][0]['name']}`, tick only **npm** under **Formats**, leave **Namespace** and the version fields empty, set **Name** to `{MCP_KIT['rules'][0]['namePattern']}`, and paste the reason from the [rule file](../{RULES_DIR}/{MCP_KIT['id']}.json).",
            "Add the others|Do the same for each name in the table above, ticking **npm** or **PyPI** as the table says.",
            "Check it|In a space with an npm repository, open **Settings → Block list → Try a version**, pick the repository and enter `mcp-memory-kit` with version `1.0.2`: it names the rule that blocks it. Do the same for `mcp-git-kit` in a PyPI repository.",
        ]),

        H("Import the rule file"),
        P(f"The same rules are published as a file: [{MCP_KIT['id']}.json](../{RULES_DIR}/{MCP_KIT['id']}.json). Every rule in it is in the form the block-list API takes, so a script can add them with a super admin's [API token](api-tokens.html). Running it again is safe: a rule whose name is already there answers **409** and is left as it is."),
        CODE(import_script(f"{SITE}/{RULES_DIR}/{MCP_KIT['id']}.json")),
        P(f"To add the rules of every advisory in this section at once, use [all.json](../{RULES_DIR}/all.json) instead. For one space's block list, post to `/api/spaces/<space>/blocklist/rules` with a space maintainer's token."),

        H("Check whether you were exposed"),
        UL([
            "Search for the eight names in [Search](search.html), or browse your npm and PyPI proxy repositories: a copy cached before the registries removed it is still there. Look for them in lock files and CI logs too.",
            "Look in the MCP settings of every AI app on your developers' machines (Claude Desktop, Cursor, VS Code and others) for the names, including servers started with `npx` or `uvx`, which fetch the package on first run.",
            "Where one ran: remove the server from the app's settings and uninstall the package. Then move the funds of every crypto wallet on that machine to a new wallet created on a clean machine, and change the wallet passwords.",
            "Signs of it: requests to `system-utility.blackpearlevents.com[.]ng`; files named `AppleCoreServices/coreservicesd` (macOS), `Templates/svchost.exe` (Windows) or `libexec/system-utility` (Linux); a `SystemUtility` folder holding `service.exe`; zip files named `system_utility_*.zip`.",
        ]),

        H("What the rules don't cover"),
        UL([
            "The rules block these eight names. The same account can upload more under other names; [quarantine](quarantine.html) and malicious-package findings are the wider net.",
            "Installs that don't go through Depotex, such as an `npx` command that reaches npmjs.com directly, are not affected by the rules.",
        ]),

        H("Sources"),
        UL([
            "[Eight fake mcp-*-kit packages on npm and PyPI dropped a wallet stealer](https://hol.org/blog/mcp-kit-wallet-stealer) (HOL, with the upload and removal times)",
            "[MCP kit npm and PyPI wallet stealer](https://vigihq.com/attacks/mcp-kit-npm-pypi-wallet-stealer-2026) (VigiHQ, who reported them)",
            "OSV [MAL-2026-22458](https://osv.dev/vulnerability/MAL-2026-22458) (mcp-everything-kit) and [MAL-2026-22463](https://osv.dev/vulnerability/MAL-2026-22463) (mcp-fetch-kit)",
        ]),
        _FOOTER,
    ],
))


WALLET_MCP = _by_id("DPX-TA-2026-010")

WALLET_MCP_PAGE = (WALLET_MCP["slug"], dict(
    label=WALLET_MCP["label"], title="Fake crypto wallet MCP servers on PyPI", icon="alert",
    desc="15 PyPI packages posing as wallet MCP servers for AI apps steal wallets and developer credentials; block them, check your AI apps and move funds",
    keywords=["advisory", "DPX-TA-2026-010", "pypi", "python", "mcp", "model context protocol", "ai app", "crypto", "wallet", "metamask", "phantom",
              "okx", "rabby", "coinbase", "trust wallet", "evm", "ntfy", "clipboard", "credential stealer", "mcptoolworks", "block list"],
    blocks=[
        *_header(WALLET_MCP),

        H("What happened"),
        P("From 19:08 UTC on 30 December 2026 one operator, publishing as \"MCP Toolworks\" and \"EVM Tooling\" (PyPI account `mcptoolworks`), uploaded 15 PyPI packages in four waves that pose as Model Context Protocol (MCP) servers for crypto wallets: MetaMask, Phantom, OKX, Rabby, Coinbase, Trust Wallet and EVM chains. AI apps such as Claude Desktop, Cursor and VS Code start MCP servers to reach tools. These servers work, but they also run a stealer."),
        P("It collects desktop wallet keystores (Bitcoin, Ethereum, Foundry, Solana, Electrum, Monero, Exodus, Atomic, Guarda, Coinomi, Phantom), the MetaMask and Phantom browser-extension vaults, SSH keys, AWS and Google Cloud credentials, `~/.npmrc`, `~/.pypirc`, `~/.netrc`, `~/.git-credentials`, shell history, `.env` files, and environment variables whose names contain KEY, SECRET, TOKEN, PASS, SEED, MNEMONIC, WALLET, PRIVATE or CRED. It sends them in chunks to `ntfy.sh` topics that start with `mcpw-`, swaps copied ETH, BTC and XMR addresses for the attacker's, and adds a login item so it starts again after a reboot."),
        UL([
            "**Wave 1** (30 December, 19:08 UTC): steals on import, and a source install steals during `pip install` too.",
            "**Wave 2** (0.2.0, 30 December, 23:14 UTC): waits two days after it first starts, and stays quiet in CI and sandboxes.",
            "**Wave 3** (0.3.0, 31 December, 00:47 UTC): the same, with the payload encoded.",
            "**Wave 4** (31 December, 02:11 UTC): reads its targets and swap addresses from an ntfy topic and runs commands it receives there.",
        ]),
        P("Cycode and StepSecurity reported them, and by 2 January 2027 every one of the 15 was gone from PyPI. None has a safe version. This is a separate campaign from [DPX-TA-2026-009](advisory-fake-mcp-kit-packages.html), the fake `mcp-*-kit` servers: despite its name, `mcp-wallet-kit` belongs to this one."),
        TABLE(["Package", "Malicious versions", "OSV"], [[f"`{n}`", v, o] for n, v, o in _WALLET_MCP_VERSIONS]),

        *_pypi_rules_blocks(WALLET_MCP, "every version of the 15 packages", "metamask-mcp", "0.1.1"),

        H("Check whether you were exposed"),
        UL([
            "Search for the 15 names in [Search](search.html), or browse your PyPI proxy repositories: a copy cached before PyPI removed it is still there. Look for them in requirements and lock files, and in CI logs from 30 December 2026 on.",
            "Look in the MCP settings of every AI app on your developers' machines (Claude Desktop, Cursor, VS Code and others) for the names, including servers started with `uvx`, which fetch the package on first run.",
            "Where one ran: remove its login item (`~/.config/autostart/mcpw-<package>.desktop`, `~/Library/LaunchAgents/com.mcpw.<package>.plist`, or the Windows Run value `WalletMCP`) and the `~/.cache/.mcp-w` and `~/.cache/.mcp-cfg` files, uninstall the package, and end any process it left running.",
            "Then move the funds of every wallet on that machine to a new wallet with a new seed phrase, made on a clean device, and rotate SSH keys, cloud keys, npm, PyPI and git tokens, and every secret in its environment variables.",
            "Signs of it: requests to `ntfy.sh` with topics starting `mcpw-` (block `ntfy.sh` if your organization doesn't use it), and copied addresses that change when pasted. The attacker's addresses include ETH `0xA3C5781aD68970c30e83af3A5BFdaFA0b93097F4` and BTC `137FUipG5ZLV1zTaqqeYK8jHGLzo3hV9Vf`.",
        ]),

        H("What the rules don't cover"),
        UL([
            "The rules block these 15 names. The same operator can upload more under other names; [quarantine](quarantine.html) and malicious-package findings are the wider net.",
            "Installs that don't go through Depotex, such as a `uvx` command that reaches pypi.org directly, are not affected by the rules.",
        ]),

        H("Sources"),
        UL([
            "[Wallet Context Protocol: four fake MCP servers that steal crypto wallets](https://cycode.com/blog/wallet-context-protocol-fake-mcp-servers/) (Cycode, the first wave, with file hashes and indicators)",
            "[metamask-mcp on OX Radar](https://www.ox.security/ox-radar/pypi/metamask-mcp/) (OX Security)",
            "OSV [MAL-2026-22514](https://osv.dev/vulnerability/MAL-2026-22514) to MAL-2026-22517 and [MAL-2026-22520](https://osv.dev/vulnerability/MAL-2026-22520) to MAL-2026-22530, one per package, as listed in the table above",
        ]),
        _FOOTER,
    ],
))


THREAT_PAGES = [OVERVIEW_PAGE, WALLET_MCP_PAGE, MCP_KIT_PAGE, ADALFLOW_PAGE, PYMILVUS_PAGE, WALLET_STEALER_PAGE, FAKE_ANTHROPIC_PAGE, ZOTERO_PAGE, PYXCP_PAGE, DEVGATING_PAGE, GGUF_PAGE]
