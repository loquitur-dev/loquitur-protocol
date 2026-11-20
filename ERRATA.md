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
- `SECURITY.md` and `threat-model.md` §15 of the protocol: the private key of the demo
  issuer key `demo-key-1` is in the public history of `loquitur-schemas`; the key is treated
  as compromised, is retired and must never be trusted for anything.
- `reason-codes.md`, `threat-model.md` and `verdict-grounds.md`: their code citations resolve in
  release `0.1.1` of `loquitur-verify-py` and `loquitur-schemas`, whose code is that of 0.1.0.
- `anchor-commitment.md` §2: in Certificate Transparency a log signs the SCT over a
  precertificate that does not contain it (RFC 6962 sections 3.1 and 3.2), and RFC 6962 is
  added to the informative references of `introduction.md` §10.2. The earlier sentence said
  that the CA never signs the SCT, which is false for an SCT embedded in a certificate: the
  CA signs the certificate that carries it.
