# Errata

The errata of each release of `loquitur-protocol`, newest first. `CHANGELOG.md` lists the same
corrections under `Errata` (and, for a key, under `Security`) in the section of the release that
carries them.

A release tag and its files never change, and the specification is cited by its bytes, so a
correction of a published text is made in a new release, never by editing the old one. An erratum
only describes better what a release already requires or does. A correction that changes what a
normative sentence requires, or a schema, the reason-code catalog, a vocabulary, the corpus, a
vector or the behavior of a verifier, is not an erratum: it is a change, made and classified as
`GOVERNANCE.md` of `loquitur-protocol` says.

## Errata in 0.1.1

These correct the text of release 0.1.0.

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
- `SECURITY.md` and `threat-model.md` §15 of the protocol: the private key of the demo
  issuer key `demo-key-1` is in the public history of `loquitur-schemas`; the key is treated
  as compromised, is retired and must never be trusted for anything. The example of the
  trust-registry schema still lists it as `active`, as release 0.1.0 published it, since a
  documentation release changes no schema; release 0.2 is planned to list it as `revoked`.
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
