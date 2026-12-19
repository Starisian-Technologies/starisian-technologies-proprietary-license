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

## Work pointers

- [Issue assignment and repository scope](GOVERNANCE-SETUP.md)
- [Open work priorities and pull request review workflow](https://github.com/Starisian-Technologies/sparxstar-architecture-governance-registry/blob/main/standards/review-rules.md)
- [Definition of Completeness and evidence table](https://github.com/Starisian-Technologies/sparxstar-architecture-governance-registry/blob/main/standards/definition-of-completeness.md)
- [Required proprietary source-file header](LICENSE_HEADER.md)
- [Current-source lookup, questions and escalation](https://github.com/Starisian-Technologies/sparxstar-code-conformance/blob/main/docs/platform-setup/GOVERNANCE-INITIALIZATION.md)

## Working rules

- Agents never ask Max for credentials, keys, secrets or App settings. Report
  missing access to Claude with the failing run and exact error, redacting any
  secret value. The `sparxstar-github-ops` connector is reserved for Claude.
- Review and correct your own pull requests. Merge them when all applicable
  verification and governing review requirements are satisfied. Obtain any
  required independent review and approvals.
- Follow the [owner release authorization procedure](https://github.com/Starisian-Technologies/sparxstar-code-conformance/blob/main/REUSABLE-WORKFLOWS.md#releases-adr-053).
  Ordinary merge authority does not authorize a release or deployment.

## Repository purpose

When initializing a new repository, complete this section with its purpose,
scope and applicable integrations. Retain the bootstrap instructions above.
