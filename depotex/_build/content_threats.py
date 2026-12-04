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

THREATS = [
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


GGUF = THREATS[0]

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

THREAT_PAGES = [OVERVIEW_PAGE, GGUF_PAGE]
