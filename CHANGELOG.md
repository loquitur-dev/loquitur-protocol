# Changelog

All notable changes to `loquitur-protocol` are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project targets [semantic versioning](https://semver.org/spec/v2.0.0.html) once the public API stabilizes.

## [0.1.1] - 2026-12-31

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
- `CONTRIBUTING.md` and `README.md`: Dependabot's commits carry Dependabot's own sign-off line,
  whose address is not that of their author, and the maintainer reads each before it is merged.
  The earlier text said that every commit carries a sign-off matching its author.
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
  published. `release_posture` in `public_spec_manifest.json` now says the same. The names
  `independent-conformance-oracle-v1`, the values of `CONFORMANCE_ORACLE_POLICY.json`, the
  status values that begin with `independent-conformance-oracle` and the `current_enforcement`
  value of each repository's `CONFORMANCE_CONSUMER.json` are unchanged, and use the word in the
  sense §8 defines.
- `threat-model.md` §17: the conformance corpus is the author's own and is not an outside
  reference. The earlier sentence listed it among the references that do not come from the
  author.
- `GOVERNANCE.md`, "Published text and errata": why a correction is a new release, where the
  errata are listed, and that a correction which changes what a normative sentence requires is
  a change and not an erratum. The rule was applied before; it was not written down here.
- `reason-codes.md`, `threat-model.md` and `verdict-grounds.md`: their code citations resolve in
  release `0.1.1` of `loquitur-verify-py` and `loquitur-schemas`.
- `anchor-commitment.md` §2: in Certificate Transparency a log signs the SCT over a
  precertificate that does not contain it (RFC 6962 sections 3.1 and 3.2), and RFC 6962 is
  added to the informative references of `introduction.md` §10.2. The earlier sentence said
  that the CA never signs the SCT, which is false for an SCT embedded in a certificate: the
  CA signs the certificate that carries it.
- `threat-model.md` §5: the runner branches on four cases, as `trust-root.md` §6 states; the
  table adds the root whose window does not hold the evaluation time, which gives `REVIEW`
  with `trust_root_outside_validity_window`, and its `PASS` row requires an evaluation time, as
  the table of `trust-root.md` §6 does. The earlier table listed three cases.
- `threat-model.md` §1: the property under attack is that every run ends in a report or a
  refusal of the invocation, never in a crash. The earlier sentence said that a verdict is
  always produced, which a refused invocation or an internal error does not do.
- `threat-model.md` §11: the runs of sections 7 and 11 are repeated by
  `tests/test_threat_model_observations.py` of `loquitur-verify-py`.
- `introduction.md` §11: where each reference verifier's reproduction of the corpus is run
  from: `conformance-testing.md` section 7 for Python, a test of its repository that reads
  `LOQUITUR_CORPUS_ROOTS` for TypeScript.
- `canonicalization-and-hashing.md` §1: the two Python packages agree with each other because
  they call the same `rfc8785` package; agreement with RFC 8785 is what the canonicalization
  vectors check. The earlier sentence inferred agreement with RFC 8785 from the shared library.
- `canonicalization-and-hashing.md` §6: what checks that both reference verifiers apply the
  strict input rules, and that the safe-integer restriction is applied by every conforming
  implementation. The earlier sentences said "identically" and "across all implementations".
- `conformance-testing.md` §5: the commands of the section need the verifier repositories
  checked out beside this one. The earlier sentence said they were to be published later.
- `cryptographic-capabilities.md` §5: secp256k1 is chosen for compatibility with existing key
  tooling, NIST SP 800-186 allows it for blockchain-related applications and ETSI TS 119 312
  does not list it; both are added to `introduction.md` §10.2. The weaknesses this release
  keeps include that no independent review of the profile has been done. The earlier sentence
  said that issuers already have keys and libraries for the curve, with no source.
- `trust-root.md` §2: the reason for gating only when roots are supplied no longer speaks of
  existing arrangements, of which the specification names none.
- `trust-root.md` §8, new and informative: why a root is a bare key and not an X.509
  certificate, TUF metadata, a Sigstore identity or a W3C verifiable credential, and that this
  version lacks the rollback protection of TUF. RFC 5280, TUF, Sigstore and the VC Data Model
  2.0 are added to `introduction.md` §10.2.
- `anchor-commitment.md` §3: a publication path that places identifiers in an anchoring record
  does not produce a conforming anchor. The earlier sentence spoke of existing paths to be
  retired, which the specification does not name.
- `threat-model.md` §4 and §7: em dashes in headings are replaced by a period or a colon.
- `verification-checks.md` §3: `structure` to `authorization` are offline; offline,
  `authorization` is decided against the trust registry the operator supplied, and a verifier
  cannot tell an older, correctly signed copy from the current one (`threat-model.md` §16).
  The earlier text called these checks "offline and complete".
- `verification-checks.md` §2.2: `report-contract.md` §3.2 states the full condition for
  `integrity`, which the description of the check did not.
- `verification-checks.md` §4.2: offline verification examines a private bundle, optionally
  with the inputs `report-contract.md` §1 lists. The earlier text spoke of a "disclosed
  package", which no part defines.
- `reason-codes.md` §3: a coordinated change updates the three schema enums, not two. A
  non-normative note states that before the first publication `LCP-0001` and `LCP-0009` changed
  the set of `loquitur.reason_codes.v1` without a new identifier, and `docs/change-proposals.md`
  records both. The
  description of `catalog_version` in the catalog schema is unchanged in this release.
- `reason-codes.md` §5: "the guarantee" is now "the property".
- `reason-codes.md` and `verdict-grounds.md`, notes on citations: the words "once that
  repository is published" are removed.
- `reason-codes.md` §2 and `verdict-grounds.md` §3 and §6: em dashes in headings are replaced by
  a colon or a period, and an empty cell reads "none".
- `CONTRIBUTING.md`: a value of a registered vocabulary is registered by a pull request and
  needs no change proposal, as `GOVERNANCE.md` says; the earlier text said "through a
  proposal". The checks are run on Linux and Windows, and macOS is not tested, as
  `docs/maintainers/testing.md` says; the earlier text named macOS among the platforms.
- `docs/maintainers/testing.md`: CI runs the suite on Linux only, and the maintainer runs it on
  Windows by hand. The earlier text did not say which runs are recorded.
- `CODE_OF_CONDUCT.md`: a conduct report that involves a vulnerability goes through `SECURITY.md`,
  or through a private channel agreed with the maintainer. The earlier text spoke of a "secure
  reporting channel", which `SECURITY.md` does not offer.
- `docs/preview-limitations.md`: the protocol and both reference verifiers are maintained by one
  person, the specification, the schemas package, both reference verifiers, their tools and their
  tests were written by the maintainer with the help of AI tools, the release is not presented as
  fit for production use or for decisions of real value, and the verifiers do not check anchoring,
  transparency, the truth of the evidence or the correctness of a value.
- `IMPLEMENTATIONS.md`: neither package is published on PyPI or npm, so a package found there
  under either name is not one of these.
- `docs/maintainers/REPOSITORY_LAYOUT.md`: the root JSON files are contract and governance data
  and release tooling, as `docs/specification/README.md` §3.3 names them; the earlier comment
  called them all "the published contract surface".
- `tests/test_code_citation_notes.py`: the reason why a citation names no line no longer says
  that each repository carries one commit.
- `signing-envelope-v2.md` §1 and `docs/specification/README.md` §3.1: the domain prefixes,
  whose bytes begin with `LOQUITUR`, the domain-separation strings and the schema `$id` values
  are fixed technical constants that identify formats; they are not a trademark claim and do
  not change if the project's name changes.
- `public-private-boundary.md` §3 and §6.4, `bundle-objects.md` §2: the manifest's `nonce` hides
  the manifest digest, and not what the receipt digest commits to. A party that knows or can
  guess `bundle_id`, `verified_at` and the receipt's other members can test guesses against
  `receipt_hash`, and, when the receipt carries the optional `p1_sha256`, guesses of the
  projection of the canonical input that P1 commits to. A producer for which such guesses matter
  should give the bundle a random `bundle_id` it does not disclose, and may leave `p1_sha256` out
  of the receipt. The earlier text said the nonce makes the digests reveal nothing about the
  bundle. `threat-model.md` §9 and `docs/preview-limitations.md` list the limit; no rule changes.
- `conformance-testing.md` §7: the comparison script counts a report with no `trust_registry`
  member as a disagreement with a declared `trust_registry` of `null`, as §6 item 1 says. It took
  the two for the same.
- `conformance-testing.md` §6: the conformance condition names `vectors/anchor-methods.json`,
  which §4 marks binding: the signing message of every case has the declared digest and its
  signature verifies under `public_key_hex`. The earlier list of §6 left the file out.
- `threat-model.md` §2 and §4, adversary A1: a link to a manifest or P1 that failed is `false`,
  and an envelope present without its sidecar, or a sidecar without its envelope, fails the run;
  only a bundle that carries neither is `REVIEW`, as `bundle-objects.md` §4 and §6 state. The
  earlier sentence said that a link that could not be evaluated is `REVIEW`. The review reasons
  §2 names are among the fourteen of `report-contract.md` §3.3; the earlier sentence introduced
  them as the whole list.
- `bundle-objects.md` §2: the rule on an empty `files` map speaks of a bundle that carries only
  the five structural names §1 lists. The earlier sentence said six.

### Added
- `docs/preview-limitations.md`, "Known limitations of the reference verifiers in release 0.1":
  within the input bounds, a hostile manifest that declares many deeply nested names costs both
  verifiers much memory and time, the TypeScript verifier can stop without a report where the
  Node.js heap is about 2 GB, and neither verifier bounds the size of a registry entry or a trust
  registry; what an operator can do about it.
- `README.md`: a section "How this project is built", the same in the four repositories.
- `README.md`: the license section says that Apache-2.0 includes a patent license, that a
  recipient who chooses MIT does not receive it, and that the project makes no other patent
  commitment.
- `allowed_signers`: the public SSH key that signs release tags, and in
  `docs/maintainers/releasing.md` how to check a tag with it and what the maintainer does if
  the key is compromised.
- `tools/check_commit_messages.py`, run by the `dco` job of the CI: commit messages are held to
  the commit-message rules of the style, with Dependabot's commits exempt, Dependabot matched by
  name and address together, and to the shapes of personal data and credentials below. The
  public-boundary tool says that it does not read commit messages and names this check.
- The public-boundary tool holds every tracked text file to the shapes of personal data and
  credentials: an email address other than the maintainer's GitHub no-reply address,
  Dependabot's addresses, the project's reporting address and those of the domains reserved for
  examples and tests; a path under a user's home directory; and a token in the form of a common
  service (GitHub, AWS, Slack, npm, PyPI, Google). A finding names the kind, the file and the
  line, never the value.
- `REUSE.toml` and `LICENSES/`: the copyright and license of every file, in the REUSE 3.3
  format, as `NOTICE` states them; no file carries a header of its own. A CI job runs
  `reuse lint`.
- `STABILITY.md`, linked from the README: what may change before 1.0.0, how a change is
  announced, that a breaking change gets a new protocol version and earlier vectors stay
  published, the gates of a profile's 1.0.0, and that nothing should be used for real assets
  before an independent review. The same text is in the four repositories.
- `ERRATA.md`: the errata of each release, with the rule for what an erratum is.
- `CITATION.cff`, so that GitHub offers a citation of the repository: it names this release,
  says that the specification prose is under CC-BY-4.0 and every other file under MIT OR
  Apache-2.0, and carries the release date once the release is tagged.
  `tests/test_citation_file.py` holds its version to `PROTOCOL_RELEASE.json` and its date to the
  heading of the release in this changelog.
- `docs/maintainers/releasing.md`: the order in which the four repositories are merged and
  tagged in a release made together, and which runs of that order can still read a sibling of
  the earlier release.

### Changed
- `SECURITY.md`: the response times are set for one maintainer with no deputy; during an
  absence a report waits, and the 90 days count from the day it is received. The 90 days follow
  Google Project Zero's disclosure deadline, whose policy page is linked with the date it was
  read, and the process is based on ISO/IEC 29147 and ISO/IEC 30111.
- `SECURITY.md`: reports about the websites loquitur.dev and docs.loquitur.dev are made to this
  repository by the same channels, and follow the same process and response times. The
  `security.txt` of loquitur.dev points to this policy and names both sites; docs.loquitur.dev
  serves none.
- `tests/test_introduction_claims.py`: the names of unpublished work that the test refuses are
  held as SHA-256 digests rather than spelled out; the check is unchanged. The test
  of the published `IMPLEMENTATIONS.md` is named for what it checks.
- `introduction.md`: the release is identified as `loquitur-protocol-0.1.1`, as
  `PROTOCOL_RELEASE.json`, `public_spec_manifest.json` and the requirements inventory now say.
  The release set, the corpus and every normative artifact other than these identifiers are
  those of 0.1.0, so the `CONFORMANCE_CONSUMER.json` of `loquitur-schemas`, `loquitur-verify-py`
  and `loquitur-verify-ts` 0.1.1 still name `loquitur-protocol-0.1.0` and the release set
  `loquitur-release-set-0.1.0`.
- `.github/workflows/ci.yml`, the `siblings` job: each sibling is checked out at a full commit
  SHA that the job names before the checkout and checks after it: on a tag, the sibling's tag of
  the same name, waited for up to 20 minutes; on a pull request, the sibling's branch of the same
  name as the pull request's, or else its default branch; on a push to the default branch, its
  default branch. The job read the head of each sibling's default branch on every run before.
  `tests/test_release_workflow.py` runs the step that names the commits and the step that
  checks them.
- `.github/workflows/ci.yml`, the `dco` job: a commit whose author is Dependabot, matched by name
  and address, is not held to a sign-off that matches its author, as `CONTRIBUTING.md` says of
  Dependabot's commits; every other commit still is. `tests/test_release_workflow.py` runs the
  step over commits it makes.
- `tools/release_files.py`: `check --tag` refuses a `CHANGELOG.md` heading without a date, or
  with a date that names no day of the calendar, and a `CITATION.cff` whose `version` and
  `date-released` are not the release's version and that date, as the release steps of
  `docs/maintainers/releasing.md` already required; without `--tag` the undated heading the
  default branch carries before a release still passes. The tag rule of the same page says so.

### Security
- `SECURITY.md` and `threat-model.md` §15 of the protocol: the private key of the demo
  issuer key `demo-key-1` is in the public history of `loquitur-schemas`; the key is treated
  as compromised, is retired and must never be trusted for anything. The example of the
  trust-registry schema still lists it as `active`, as release 0.1.0 published it, since a
  documentation release changes no schema; release 0.2 is planned to list it as `revoked`.
- `requirements-dev.txt`: the `cryptography` floor is 50.0.0, the first release with no known advisory. The
  earlier floor, 48.0.1, admits releases affected by GHSA-m2h6-j472-rp4c and GHSA-jwv3-5hgf-82ww
  (X.509 verification, fixed in 49.0.0) and GHSA-g6cj-pr64-35w5 (PKCS#7 decryption, fixed in
  50.0.0); the tools call none of those functions. The `dependency-audit` job of `ci.yml` runs
  `pip-audit` over the dependencies and fails on a known advisory.

### Notes
- Release 0.1.1 of `loquitur-verify-py` and of `loquitur-verify-ts` corrects a deviation of both
  reference verifiers from this specification, which is unchanged: a manifest, P1 or envelope
  member that the host fails to read made them report `HOST_FAILURE` with exit `5`, where
  `bundle-objects.md` §6, "A member the host fails to read", and `report-contract.md` §3.1 give
  the refused layer `OFFLINE_FAIL` with exit `1`. The corpus cannot stage a member the host fails
  to read (`conformance-testing.md` §6, "What the run format cannot express"), so no vector caught
  the deviation; each verifier holds the case in its own tests, and its changelog lists the fix.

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
