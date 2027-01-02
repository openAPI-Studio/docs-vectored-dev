# Agile Planner docs build

Agile Planner's public docs (`planner/docs/`, with the overview at
`planner/index.html`). Until Agile Planner launches it is listed as coming
soon, like Depotex and the Wiki: a switcher entry in `tools/gen_nav.py`, its
own sidebar in `planner/assets/nav-local.js`, pages in `sitemap.xml`, nothing
in the `llms` files.

```bash
python3 planner/_build/build.py
```

Same engine and block syntax as `wiki/_build` (see `timesheets/_build/README.md`),
with one guide: every page is in `docs/`.

| File | What is in it |
|---|---|
| `engine.py` | Copy of the Wiki engine, with one guide |
| `build.py` | The sidebar groups; builds the pages and writes `planner/assets/nav-local.js` |
| `index.py` | The docs index for Kee (below) |
| `content.py` | The overview intro, Getting started, the changelog, and the list of every page |
| `content_welcome.py` | Your first sign-in: the welcome and the tour |
| `content_spaces.py` | Spaces, space roles and permission schemes |
| `content_config.py` | Fields and field layouts, work types and the hierarchy |
| `content_workflows.py` | Statuses, workflows, workflow schemes |
| `content_items.py` | Security levels, work items, link types, Configuration health |
| `content_boards.py` | Boards and backlog (the classic board) |
| `content_newboards.py` | The new boards: Sprint board, Kanban board, Program board, Board settings, Blocking work, Planner suggestions, Standup, What changed on boards |
| `content_collab.py` | Comments, files and watching; notifications, notification schemes, attachment settings |
| `content_time.py` | Time tracking, teams, the search engine |
| `content_shell.py` | Getting around: navigation, Home, My work, a space's tabs, the command palette |
| `content_planning.py` | Sprints, releases and components, Insights and reports |
| `content_dashboards.py` | Dashboards and wallboards, dashboard limits |
| `content_search.py` | The Search tab and saved filters, orphaned content |
| `content_productivity.py` | Table view and saved views, item templates and recurring items |
| `content_timeline.py` | The planning and dependency board (Timeline tab) |
| `content_ceremonies.py` | Ceremonies; calendars |
| `content_automation.py` | Automation |
| `content_ai.py` | Kee in Planner; AI apps (`/mcp/planner`) |
| `content_studio.py` | Kee studio: Kee agents, building, sharing and using them in Ask Kee |
| `content_wiki.py` | The Wiki integration, Planner's side, and links with the Wiki on Standard |
| `content_imports.py` | Import work (where to import, Jira) and Import from a CSV file (the review table, with its how-tos) |
| `content_slas.py` | Time in status, SLAs and approvals |
| `content_intake.py` | Forms, public forms, the request portal and email intake |
| `content_goals.py` | Goals, key results and status updates |
| `content_devtools.py` | Development tools: Git and CI/CD providers, repositories, an item's Development tab, the development workflow |
| `content_agents.py` | AI agents: the agent queue, policies, wake requests, agent gadgets |
| `content_checklists.py` | Planner Checklists, the built-in plugin |
| `content_plugins.py` | Plugins in a space: what plugins add, configuration packs |
| `content_flow.py` | Flow metrics and forecasts: the Insights flow reports, the Kanban flow strip, flow gadgets |
| `content_safe.py` | SAFe: the Program tab, solution trains, portfolios |
| `content_chat.py` | The Slack and Microsoft Teams apps |
| `content_reference.py` | Permissions, events, REST API, licence tiers |

## Keeping docs in step with the code

Agile Planner lives in `apps/planner` of the depotex repo. Its `docs-sync.md`
rule sends every Planner change here:

1. Update or add the feature's page (a new page also goes into `GROUPS` in
   `build.py` and into `sitemap.xml`).
2. Add a line at the top of `CHANGELOG` in `content.py`.
3. Run the build.

Screenshots go in `planner/assets/` under the name their `SHOT` gives;
`SCREENSHOTS.md` lists every slot, ticked once its image is in `planner/assets/`.

## Docs index for Kee

`index.py` (a port of `wiki/_build/index.py`, same format) writes the docs as
data for Kee in Agile Planner: pages, their sections as Markdown, and every
how-to `STEPS(..., howto=, task=)` block with the anchors its steps point at,
for **Show me**. It is never written under `planner/` here. In the depotex
repo:

```bash
make planner-docs-index DOCS_SITE=<this repo>        # writes apps/planner/backend/internal/docsindex/docs-index.json
make check-planner-docs-index DOCS_SITE=<this repo>  # fails while that file is stale
```

Any change to Planner's pages makes the committed index stale: run
`make planner-docs-index` in the depotex repo in the same change. A how-to's
anchors must be ones the Planner frontend registers; its tests check that.
