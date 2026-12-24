# Preview limitations

Protocol release 0.1 is a specification preview (Alpha). Its public API is not stable and may
change before 1.0.0, and no independent cryptographic review of the protocol or of its reference
verifiers has been done.

The protocol and both reference verifiers are maintained by one person. The specification, the
schemas package, both reference verifiers, their tools and their tests were written by the
maintainer with the help of AI tools. The release is not presented as fit for production use or for
decisions of real value, and the verifiers of release 0.1 do not check anchoring or transparency,
nor whether the evidence is true or a value is right.

This repository does not provide:

- a hosted registry or any other service;
- a service runtime;
- package source code;
- a stable public API or SDK;
- production signing or key-management operations;
- production trust-registry governance;
- the result of an external security audit;
- regulatory approval;
- conclusions about legal ownership;
- correctness of any valuation;
- finality guarantees of any external network;
- service-level commitments.

What release 0.1 does not claim is stated in
[`introduction.md`](specification/introduction.md) section 12, "Non-claims", and
[`IMPLEMENTATIONS.md`](../IMPLEMENTATIONS.md) says which implementations known to the maintainer
this copy lists.
The requirements no conformance vector exercises, each with the reason or its known limit, are
listed under "Rules without a vector" in [`traceability/README.md`](traceability/README.md).

The schema package and the two verifiers live in their own repositories, `loquitur-schemas`,
`loquitur-verify-py` and `loquitur-verify-ts`, and each states its own status and limits there.
The conformance corpus comes from `loquitur-conformance`, which is not published; it reaches
readers as the digest-pinned archive in this repository. This specification defines no HTTP API
and no hosted service, so there is no service status to report.

## Known limitations of the protocol in release 0.1

Each of these is stated where its rule is, with what an operator can do about it.

- **Pinned roots have no scope.** A trust root names no issuer, operator or trust registry, so
  every pinned root can authorize a key for every issuer. Pinning the roots of two registry
  operators in one trust-root document merges their authority. Operators should pin together only
  roots they trust for every issuer, and keep separate trust-root documents otherwise. See
  [`trust-root.md`](specification/trust-root.md) section 1.
- **The envelope is not authenticated.** Nothing the issuer signs commits to
  `envelope_env1.json`, so its subject, anchor and provenance members and any embedded registry
  entry can be rewritten without a key, and the run still passes. A relying party must not treat
  them as authorized by the issuer. See [`bundle-objects.md`](specification/bundle-objects.md) section 4.
- **The subject reference opening is not checked.** A bundle may carry `subject_ref_opening.json`,
  but no check recomputes `subject_ref_hash` from it, so a run passes whether or not it opens the
  entry's commitment. A relying party that relies on the subject it names should recompute the
  value itself. See [`registry-entry.md`](specification/registry-entry.md) section 4.
- **The nonce does not hide the receipt digest.** The manifest's `nonce` makes the public
  `manifest_hash` reveal nothing about the bundle, under the assumption the cited section states,
  but `receipt_hash` depends on it only through
  the manifest digest, which is public. A party that knows or can guess `bundle_id`, `verified_at`
  and the receipt's other members can test guesses against `receipt_hash`, and, when the receipt
  carries the optional `p1_sha256`, guesses of the projection of the canonical input, such as a
  valuation or NAV figure, when the rest of it is known or can be guessed. Producers should give a
  bundle a random `bundle_id` that is not disclosed beyond the parties to the bundle, and may leave
  `p1_sha256` out of the receipt where such guesses matter. See
  [`public-private-boundary.md`](specification/public-private-boundary.md) section 3.
- **A report does not name its trust material.** No normative report member identifies the trust
  registry, the root that authenticated it or the trust-root document a run used. Operators should
  keep a record of that material with each report. See [`report-contract.md`](specification/report-contract.md) section 2.

## Known limitations of the reference verifiers in release 0.1

The specification sets no wall-clock or memory ceiling on a verification beyond its input bounds
([`threat-model.md`](specification/threat-model.md) section 4 and
[`bundle-objects.md`](specification/bundle-objects.md) section 5). Within those bounds, the two
reference verifiers of release 0.1 have these known costs. None of the hostile manifests
measured gives a `PASS`: a run that completes ends in `OFFLINE_FAIL`. The size of a registry entry
or a trust registry decides no verdict: a valid document made large with whitespace is judged as the
same document without it. The figures are measurements made on one machine before release
0.1.1, given for scale.

- **A hostile manifest costs much memory and time.** A `manifest.json` within the 20 MiB member
  bound can declare tens of thousands of deeply nested member names. Both verifiers check those
  names for conflicts by keeping every directory each name implies, so memory and time grow with
  the number and the depth of the names. A manifest of about 61,000 names nested 125 levels deep
  took about 3 GB and over a minute of processor time in the TypeScript verifier; a 6 MB manifest
  in a 68 KB archive took about 1.7 GB and 30 seconds in the Python verifier.
- **The TypeScript verifier can stop without a report.** Where the Node.js heap is limited to about
  2 GB, such a manifest exhausts it: Node.js ends the process with a fatal out-of-memory error and
  writes no report, and the calling code cannot catch it. With a heap of 3 GB or more the same runs
  end with a report.
- **A registry entry and a trust registry have no size bound.** The 20 MiB bound applies to bundle
  members only. Neither verifier bounds the size of the registry entry or the trust registry it is
  given before reading and parsing it, and the cost grows with the file: a 30 MB registry entry
  took about 900 MB and a minute of processor time in the Python verifier, and up to about 3 GB in
  the TypeScript verifier.

An operator who verifies material from a party it does not trust can run the verifier in a process
whose memory and time it limits, treat a process that ends without a report as a failed run, and
bound the size of the registry entry and the trust registry before passing them.
