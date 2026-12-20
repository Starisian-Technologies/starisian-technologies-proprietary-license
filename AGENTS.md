# Repository agent instructions

On first use of a new repository created from this template, complete the
applicable [Governance initialization checklist](https://github.com/Starisian-Technologies/sparxstar-code-conformance/blob/main/docs/platform-setup/GOVERNANCE-INITIALIZATION.md)
before any other work. At the beginning of every subsequent assignment,
verify governance freshness using the same checklist. Report incomplete
installation, stale evidence and unresolved conflicts before dependent work.

## Governing registries

- [Architecture Governance Registry](https://github.com/Starisian-Technologies/sparxstar-architecture-governance-registry) — governance, ADRs and invariants.
- [Code Conformance](https://github.com/Starisian-Technologies/sparxstar-code-conformance) — shared workflows and how code is built and checked.
- [Product Specification Registry](https://github.com/Starisian-Technologies/sparxstar-product-specification-registry) — product technical specifications.
- [Contracts Registry](https://github.com/Starisian-Technologies/sparxstar-contracts-registry) — contracts between services.
- [Infrastructure Contract Specification](https://github.com/Starisian-Technologies/sparxstar-infrastructure-contract-specification)
- [Central PR review](https://github.com/Starisian-Technologies/sparxstar-pr-review) (private execution repository)

## Work pointers

- [Assigned issues only in this repository and reporting work needed elsewhere](https://github.com/Starisian-Technologies/starisian-technologies-proprietary-license/issues/13) (§2.1)
- [Open work priorities](https://github.com/Starisian-Technologies/starisian-technologies-proprietary-license/issues/13) (§2.2) and [pull request review workflow](https://github.com/Starisian-Technologies/sparxstar-architecture-governance-registry/blob/main/standards/review-rules.md)
- [Definition of Completeness and evidence table](https://github.com/Starisian-Technologies/sparxstar-architecture-governance-registry/blob/main/standards/definition-of-completeness.md)
- [Required proprietary source-file header](LICENSE_HEADER.md)
- [Verify current sources, never invent facts, and ask in the issue or PR before continuing an unclear decision](https://github.com/Starisian-Technologies/starisian-technologies-proprietary-license/issues/13) (§2.7–8)

## Working rules

- Agents never ask Max for credentials, keys, secrets or App settings. Report
  missing access to Claude with the failing run and exact error, redacting any
  secret value. The `sparxstar-github-ops` connector is reserved for Claude.
- Review and correct your own pull requests. Merge them when all applicable
  verification and governing review requirements are satisfied. Obtain any
  required independent review and approvals.
- Follow the [owner release authorization procedure](https://github.com/Starisian-Technologies/sparxstar-code-conformance/blob/main/REUSABLE-WORKFLOWS.md#releases-adr-053).
  Ordinary merge authority does not authorize a release or deployment.

## License: proprietary only

Starisian Technologies’ own proprietary code is governed by [`LICENSE.md`](LICENSE.md).
Every proprietary source file opens with a header from [`LICENSE_HEADER.md`](LICENSE_HEADER.md),
copied exactly in the file's comment syntax. Do not add other license markers to proprietary files.
Third-party materials retain their upstream notices and licenses; do not change or remove
required attribution. The header checker exempts vendored and generated trees. If a required
third-party notice or license conflicts with the checker outside those trees, escalate for review
rather than remove the notice or bypass the check. Keep the `license-headers` CI job, and run it
locally before opening a pull request:

```bash
python3 .github/scripts/check-license-headers.py
```

## Connecting to the governing repositories

The registries other than Code Conformance and the Infrastructure Contract
Specification are private. Cross-repository access uses exactly two GitHub
Apps, and nothing else:

| App | Direction | Credential names |
| --- | --- | --- |
| `sparxstar-composer-resolver` | Read: check out a private repository or install private Composer packages | `COMPOSER_RESOLVER_CLIENT_ID` (variable), `COMPOSER_RESOLVER_PRIVATE_KEY` (secret) |
| `sparxstar-contract-sync` | Write: push to another repository, propose back to a registry, relay a review request | `CONTRACT_SYNC_CLIENT_ID` (variable), `CONTRACT_SYNC_PRIVATE_KEY` (secret) |

The one authoritative description of these Apps is
[Cross-repo access and installation](https://github.com/Starisian-Technologies/sparxstar-code-conformance/blob/main/cross-repo/cross-repo-access-and-installation.md).
It covers the token mint block, where each name is set, the Dependabot copies,
troubleshooting and the "Never" list. **Link to it; never copy its blocks into
this repository.** Read it, and the callee's `on.workflow_call.secrets`, in the
same turn as any credential change.

### Where the Apps work

- **In GitHub Actions workflows only.** The App private keys exist only as
  Actions and Dependabot secrets. A workflow mints a token scoped to the
  repositories it touches (`repositories:`). It uses the read App to read
  and the write App to write, and passes secrets by name, never with
  `secrets: inherit`.
- **Not in an agent session.** An interactive agent session cannot mint App
  tokens. Never tell a session to read another repository "via
  composer-resolver". To read a governing repository from a session, use the
  session's read-only repository attach. If that is unavailable, report it to
  Claude. A workflow that runs an agent session itself passes it a read token
  ("Block D" in the access document).
- **Never** a personal access token, an AI provider key, a new App, or any
  credential name not in the table above. `ADR_REGISTRY_READ_TOKEN`,
  `REGISTRY_READ_TOKEN` and `STANDARDS_READ_TOKEN` do not exist.

### Before running any integration

1. Confirm both App installations include this repository and each
   repository it reads or writes. An organization-wide installation is not
   repository scope. A token that mints, followed by `repository not found`,
   means the App is not scoped to the target.
2. Confirm the credential names in the table are available to the actual
   workflow event. Dependabot runs read the separate Dependabot secret store.
   Do not display values, rotate keys or change App settings.
3. Pin every reusable workflow to an immutable release tag. Look up each tag
   with `git ls-remote --tags --refs <repository URL>` or the releases API.
   Never pin from memory, a document, `@main` or a moving `v1` alias. The one
   exception is central PR review, which follows `@main` (see below).
4. Report any missing credential or permission failure to Claude, with the
   failing run and exact error.

### Per repository

Follow each repository's own setup interface for exact inputs. The lines below
say what to connect and with which App.

| Repository | What this repository does with it | Access | Follow |
| --- | --- | --- | --- |
| Architecture Governance Registry | Receives the governance snapshot in `.github/instructions/governance/` (six files: five compiled Markdown files and `SNAPSHOT`). Calls `check-governance-snapshot.yml` for freshness and `adr-enforce.yml` for ADR assertions (set `enforcement_mode: advisory` on first adoption). Snapshot delivery is manual: an authorized operator runs Governance Snapshot Sync for named repositories. Agents verify `registry_sha` in `SNAPSHOT` and ask for a run when stale. Never edit generated snapshot files. | Read | [SETUP.md](https://github.com/Starisian-Technologies/sparxstar-architecture-governance-registry/blob/main/SETUP.md) |
| Code Conformance | Copies the maintained caller templates that apply to this repository type, including the credential policy. The manual **Verify Code Conformance pin** workflow here uses `version-drift-enforcement.yml`. Writing a drift record additionally needs the write App and a pin at or after the release named in the access document. | Public. Read App for drift checks; write App for drift records | [Governance initialization](https://github.com/Starisian-Technologies/sparxstar-code-conformance/blob/main/docs/platform-setup/GOVERNANCE-INITIALIZATION.md), [caller templates](https://github.com/Starisian-Technologies/sparxstar-code-conformance/tree/main/caller-templates), [workflow adoption](https://github.com/Starisian-Technologies/sparxstar-code-conformance/blob/main/docs/platform-setup/SETUP.md) |
| Product Specification Registry | Declares the product's registered spec IDs in `sparxstar-specs.yml`. `fetch-specs.yml` reads specs into CI. `propose-spec.yml` proposes a correction back when code and spec disagree (code wins). Never invent an ID. | Read to fetch; write to propose | [SETUP.md](https://github.com/Starisian-Technologies/sparxstar-product-specification-registry/blob/main/SETUP.md) |
| Contracts Registry | Declares consumed or produced contract IDs in `sparxstar-specs.yml`. The registry is private, so a consumer's `uses:` call to its reusable workflows fails at startup. Instead, mint a read token, check the registry out at a pinned commit and run its scripts, starting from `templates/calling-repo/ci-with-contracts.yml`. Producers use the registry's registration or propose-back process. | Read to verify; write to propose | [SETUP.md](https://github.com/Starisian-Technologies/sparxstar-contracts-registry/blob/main/SETUP.md) |
| Central PR review (`sparxstar-pr-review`) | Installs the request relay from `examples/central-consumer-workflow.yml`, which calls `request-review.yml@main` and passes only `CONTRACT_SYNC_PRIVATE_KEY`. This repository must be private and holds no AI provider key. The review runs when the pull request is marked ready. Only a `Central review` result at the current head SHA counts as a review. | Write App (relay only) | [central-review.md](https://github.com/Starisian-Technologies/sparxstar-pr-review/blob/main/docs/central-review.md) |
| Infrastructure Contract Specification | Referenced for infrastructure and deployment obligations where applicable. Never recreated locally. | Public | [Repository](https://github.com/Starisian-Technologies/sparxstar-infrastructure-contract-specification) |

Review and merge follow the governance registry's
[review rules](https://github.com/Starisian-Technologies/sparxstar-architecture-governance-registry/blob/main/standards/review-rules.md),
distributed as `.github/instructions/governance/review-rules.compiled.md`.

## Repository purpose

When initializing a new repository, complete this section with its purpose,
scope and applicable integrations. Retain the bootstrap instructions above.
