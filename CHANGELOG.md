# Changelog

All notable changes to `loquitur-protocol` are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project targets [semantic versioning](https://semver.org/spec/v2.0.0.html) once the public API stabilizes.

## [0.1.1]

A documentation release of the 0.1 preview. It corrects and adds text, and adds release and
repository checks; it changes no rule, schema, reason-code catalog, vocabulary, corpus, vector
or verifier behavior. The protocol release identifier is `loquitur-protocol-0.1.1`. `ERRATA.md`
lists the errata of this release.

### Errata
These corrections change the wording of the specification and of the contributor documents.
None changes a rule, a schema, the reason-code catalog, a vocabulary, the corpus or a vector.
- `report-contract.md` §3.1: `OFFLINE_REVIEW` means that a pass is not established, and it
  can hold when every requested check was established (§3.2). The earlier sentence could be
  read as "not every check was established".
- `report-contract.md` §4: exit `64` is named as `EX_USAGE` of the BSD `sysexits.h`
  convention.
- `threat-model.md` §5: a root is a bare public key of a named key type, as `trust-root.md`
  §1 states, and only `secp256k1` keys verify in this release. The earlier sentence said
  "a bare secp256k1 public key".
- `trust-registry-authorization.md` §6: the reason why the key's window is judged before its
  scope (rows 11 and 12 before 13).
- `reason-codes.md` §8: three pairs of nearly identical codes are kept as two codes each, and
  no difference between them is stated.
- `CONTRIBUTING.md` and `docs/maintainers/releasing.md`: pull requests are merged with
  *Rebase and merge* only. The earlier text described repairing the sign-off of a squash merge.
- `introduction.md` §12, `README.md`, `IMPLEMENTATIONS.md` and the generated
  `docs/traceability/README.md`: the specification, the schemas package, both reference
  verifiers, their tools and their tests were written by the maintainer with the help of AI
  tools. The earlier text said this only of the maintainer's testing.
- `verification-checks.md` §2.1: `report-contract.md` §3.2 is the rule for when `structure` is
  established, and whether each file the manifest names is present is judged in `integrity`.
  The earlier sentence placed the presence of declared files in `structure`.
- `threat-model.md` §2: `REVIEW` means that a pass is not established, and it can hold when
  every requested check was established, as `report-contract.md` §3.2 states. The earlier
  text called it the verdict for questions the verifier could not answer.
- `reason-codes.md` §8: `OFFLINE_MANIFEST_MISSING` and `COMPLETENESS_OFFLINE_MISSING_MANIFEST`
  keep the severity `review` as producer vocabulary, and a verifier refuses a bundle with no
  `manifest.json` with `bundle_root_invalid` and `OFFLINE_FAIL`, as it already does.
- `conformance-testing.md` §8: the oracles are independent only in the sense that section
  defines, written from the specification without reading the implementations, by the same
  maintainer; they and the remediation baseline are kept with the corpus source, which is not
  published. The names `independent-conformance-oracle-v1` and the values of
  `CONFORMANCE_ORACLE_POLICY.json` are unchanged.
- `threat-model.md` §17: the conformance corpus is the author's own and is not an outside
  reference. The earlier sentence listed it among the references that do not come from the
  author.
- `GOVERNANCE.md`, "Published text and errata": why a correction is a new release, where the
  errata are listed, and that a correction which changes what a normative sentence requires is
  a change and not an erratum. The rule was applied before; it was not written down here.
- `reason-codes.md`, `threat-model.md` and `verdict-grounds.md`: their code citations resolve in
  release `0.1.1` of `loquitur-verify-py` and `loquitur-schemas`, whose code is that of 0.1.0.
- `anchor-commitment.md` §2: in Certificate Transparency a log signs the SCT over a
  precertificate that does not contain it (RFC 6962 sections 3.1 and 3.2), and RFC 6962 is
  added to the informative references of `introduction.md` §10.2. The earlier sentence said
  that the CA never signs the SCT, which is false for an SCT embedded in a certificate: the
  CA signs the certificate that carries it.

### Added
- `README.md`: a section "How this project is built", the same in the four repositories.
- `README.md`: the license section says that Apache-2.0 includes a patent license, that a
  recipient who chooses MIT does not receive it, and that the project makes no other patent
  commitment.
- `allowed_signers`: the public SSH key that signs release tags, and in
  `docs/maintainers/releasing.md` how to check a tag with it and what the maintainer does if
  the key is compromised.
- `tools/check_commit_messages.py`, run by the `dco` job of the CI: commit messages are held to
  the commit-message rules of the style, with Dependabot's commits exempt. The public-boundary
  tool says that it does not read commit messages and names this check.
- `REUSE.toml` and `LICENSES/`: the copyright and license of every file, in the REUSE 3.3
  format, as `NOTICE` states them; no file carries a header of its own. A CI job runs
  `reuse lint`.
- `STABILITY.md`, linked from the README: what may change before 1.0.0, how a change is
  announced, that a breaking change gets a new protocol version and earlier vectors stay
  published, the gates of a profile's 1.0.0, and that nothing should be used for real assets
  before an independent review. The same text is in the four repositories.
- `ERRATA.md`: the errata of each release, with the rule for what an erratum is.

### Changed
- `SECURITY.md`: the response times are set for one maintainer with no deputy; during an
  absence a report waits, and the 90 days count from the day it is received. The 90 days follow
  Google Project Zero's disclosure deadline, and the process is based on ISO/IEC 29147 and
  ISO/IEC 30111.
- `tests/test_introduction_claims.py`: the names of unpublished work that the test refuses are
  held as SHA-256 digests, so that the test does not name them; the check is unchanged. The test
  of the published `IMPLEMENTATIONS.md` is named for what it checks.
- `introduction.md`: the release is identified as `loquitur-protocol-0.1.1`, as
  `PROTOCOL_RELEASE.json`, `public_spec_manifest.json` and the requirements inventory now say.
  The release set, the corpus and every normative artifact other than these identifiers are
  those of 0.1.0.

### Security
- `SECURITY.md` and `threat-model.md` §15 of the protocol: the private key of the demo
  issuer key `demo-key-1` is in the public history of `loquitur-schemas`; the key is treated
  as compromised, is retired and must never be trusted for anything.

## [0.1.0] - 2026-10-20

First release of the Loquitur protocol specification. The public API is **not yet stable**
and may change before 1.0.0.

### Added
- The specification under `docs/specification/`: the bundle objects and their canonical
  forms, canonicalization and hashing, the Signing Envelope v2, the verification checks and
  modes, the report contract, the registry entry, the trust registry and its trust root, and
  conformance testing.
- The normative artifacts the specification owns, among them the reason-code catalog, the
  verification vocabularies and the schemas, listed in
  `docs/specification/NORMATIVE_ARTIFACTS.json`.
- Trust decisions that reach the key, not only its label: a trust entry or a pinned root whose
  public key another trust entry or pinned root also carries, in any SEC1 encoding, is ambiguous
  (`TRUST_REGISTRY_AMBIGUOUS_KEY`, `AMBIGUOUS_ROOT_KEY`), so revoking one label of a key withdraws
  its authority under every label. Every digest inside a JSON document carries the `sha256:` label,
  the verification summary's `policy_pack_sha256` included.
- The conformance corpus, carried under `conformance/` and pinned by digest in
  `CONFORMANCE_LOCK.json`, with `tools/validate_corpus.py` to validate it and
  `tools/check_protocol_release.py` to check the pin.
- The registered vocabularies of asset types, workflows and anchoring methods under
  `vocabularies/`, with `tools/registered_vocabularies.py` to check them.
- The requirements inventory under `docs/traceability/`, which names each requirement of the
  specification and the corpus runs that test it.
- `GOVERNANCE.md` and the change-proposal process of `docs/change-proposals.md`.
- A release workflow that builds, attests and drafts a release from a signed tag, described in
  `docs/maintainers/releasing.md`.
- Licensing by kind of file: the specification prose, the Markdown documents under
  `docs/specification/` and `docs/README.md`, under CC BY 4.0 (`LICENSE-docs`), with its code
  blocks, examples and schema fragments also available under MIT OR Apache-2.0; every other
  file, the other Markdown documents, the JSON artifacts, the conformance archive, the tools and
  the tests among them, under MIT OR Apache-2.0 at the recipient's option (`LICENSE-MIT`,
  `LICENSE-APACHE`). `NOTICE` states which license covers which files.

### Notes
- This release is a specification preview (Alpha). No independent cryptographic review of the
  protocol has been done yet. `docs/preview-limitations.md` lists what the preview does not
  provide, and `SECURITY.md` says how to report a vulnerability and which versions receive fixes.
