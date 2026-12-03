# Local integrations

The checkout is `/Volumes/Transcend/workspace/projects/osint/epstein-archive/Epsteain-doc-explorer`.
The external data parent is `/Volumes/Transcend/workspace/projects/osint/epstein-data/`. Use the following paths together:

| Role | Path below the data parent |
| --- | --- |
| Original PW-010 inventory (read-only) | `EA/doj_disclosures.json` |
| Partitioned inventory | `EA/inventory-parts/292e4f9c7dfd447097cf8522e405dae8/manifest.json` |
| Independent archive and ledger | `EA-download/` |
| Downloader configuration | `EA-download/pilot-config.json` |
| Verified upstream baseline (read-only) | `EA-explorer/baseline/document_analysis.db` |
| Corpus state and retained artifacts | `EA-ocr/pilot-250/` |
| Latest private pilot bundle | `EA-explorer/releases/pilot-250-private-20261117-analysis-complete/` |
| API scratch | `EA-explorer/api-tmp/` |
| Public distribution | `EA-distribution/public/` |
| Unapproved private distribution | `EA-distribution/private-review/` |

`examples/corpus-pilot.json` selects the moved corpus. Status is offline:

```bash
.venv/bin/python scripts/process_corpus.py --config examples/corpus-pilot.json status
```

Historical inventory/selection/report contents and immutable published bundles
retain their original provenance. Updated paths in repository guides locate
those same files after the move; they do not constitute a new archive audit,
analysis run or human approval. Live archive operations and corpus model calls
still require separate explicit authorization.

The relocation updated the downloader's cookie-file configuration and all 250
runtime `corpus_sources.archive_root` locators after checking the archive UUID,
file sizes and SHA-256 hashes. The SQLite backup is
`EA-ocr/pilot-250/runtime-relocation-20261129-before.sqlite3`; the local report is
`EA-ocr/pilot-250/runtime-relocation-20261129.json`. The previous downloader
configuration is retained as `EA-download/pilot-config.before-relocation-20261129.json`.
These are private external state, not release artifacts. Source metadata,
selection headers, approvals, artifacts and original bytes were preserved.
The idle corpus database was checkpointed into DELETE journal mode so read-only
status needs no new WAL/SHM files. A future processing run manages its own journal.
The moved virtualenv's editable import path and text launcher paths were also
repaired locally; no packages were downloaded.

## Codebase Memory MCP

The graph name is `Epstein-doc-explorer`, rooted at this checkout:
`/Volumes/Transcend/workspace/projects/osint/epstein-archive/Epsteain-doc-explorer`.
See [setup and refresh commands](codebase-memory-mcp.md). The local post-commit
hook refreshes the graph; some MCP sessions watch a different active project,
so always inspect freshness rather than assuming auto-watch is enabled.

## Paperclip

The existing private local instance runs at <http://127.0.0.1:3100>.
This repository has its own company, project and `epstein-doc-explorer-codex`
agent. Its primary workspace is this checkout, with serialized execution.
The agent loads [its tracked instructions](../agent/paperclip/AGENTS.md) and the
live root rules on each task. Its native Codex login, sessions and private MCP
index live outside Git in the local Paperclip profile. Credentials must never
be copied into the repository or printed in diagnostics.

Only assigned tasks wake the agent; periodic heartbeats are disabled and
concurrency is one. Coding permissions cover this checkout and the agent's
private runtime. External corpus data is read-only. Loopback networking permits
Paperclip/MCP and synthetic tests. Permission bypass flags are disabled.
The explicit `epstein` Codex profile uses `on-request` approvals. Codex 0.172
loads it from the private `codex/epstein.config.toml` file, rather than a legacy
`[profiles.epstein]` table. This explicit profile also prevents Paperclip's
legacy sandbox arguments from overriding the named permissions.
The [MCP launcher](../agent/paperclip/mcp.py) recreates private temporary sockets
after reboot and scopes the graph to this repository.

Assign tasks inside this project's board. A bounded smoke issue verifies the
issue → agent → repository rules → MCP → final issue status flow without
modifying source or starting data processing.

Local identifiers (not credentials):

| Object | ID |
| --- | --- |
| Company, prefix `EPS` | `c234813d-22ab-4fa0-b963-35f3077ef52d` |
| Project | `f093ad2f-0fd4-4d9e-9c78-6bff32b3547f` |
| Agent | `d18f95f8-13fd-4603-9857-fb66f672cbe5` |

## Relocation verification — 2026-11-29

- All ten current data/configuration paths above exist.
- All 250 registered archive originals match their recorded SHA-256 and size.
- All 15 corpus tables match the pre-move backup except the intended
  `corpus_sources.archive_root` replacement.
- The upstream baseline SHA-256 matches the recorded LFS object.
- Offline regression: 186 tests passed; Ruff and API type checking passed.
- Corpus status remains 250 texts, 250 analyses, zero approved documents and
  zero failed jobs. The full archive and human review are still incomplete.

The main graph and the agent's private graph both index this repository. The
known best-effort parser caveat is `community_schema.sql`; use direct reads for
its flagged SQL ranges. Excluded generated/data directories are intentional.
The private graph is not auto-watched in the tested session; the maintainer's
instructions require an explicit refresh after changes and commits.

Paperclip acceptance passed in [EPS-2](http://127.0.0.1:3100/EPS/issues/EPS-2),
run `9305d33b-2d47-49a1-a4d8-6f71c3e06c5e`. The agent independently read the
live rules, verified its company/project and paths, called `list_projects`,
`index_status`, `search_graph`, `get_code_snippet` and `check_index_coverage`,
saved its evidence comment, and marked the issue done. The checkout was
preserved. EPS-1 records the initial setup failures and was superseded.

## OSINT workspace relocation — 2026-12-04

The checkout was renamed in place on the same volume with its Git metadata and
local artifacts. The external data directories use the common parent above.
Oriol v1 PW-010 1.0.43 points its working inventory and checkpoint to `EA/`
under that parent. Current checkpoint and recovery pointers resolve there.

The local Compose configuration uses the existing loopback Viewer activation at
`EA-distribution/work/relocated-workspace-20261117/releases/current` and the
relocated checkout for processor commands. The Viewer opens the installed
database read-only.
