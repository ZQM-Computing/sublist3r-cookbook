# Own-domain source review with Sublist3r

This page describes a defensive operating pattern for Sublist3r: subdomain enumeration for a domain the operator owns, drawing on search-engine and public sources. It is
written for operators reviewing their own attack surface. It does not describe
how to investigate, probe, or collect information about systems belonging to
anyone else, and every example identifier in this cookbook is synthetic, using
reserved example domains and documentation address ranges.

## Authorization and scope record

Before any run, write down the scope in a record that a reviewer can audit
later. Name the assets in scope by identifier, the person or team that owns
them, the approver who authorized the review, the date range in which the
review may run, and the question the review is meant to answer. Authorization
to review one domain or address range does not extend to a subsidiary, a
vendor, a customer, or a similarly named organization; each needs its own
record. If ownership of an identifier cannot be established from the asset
register, registrar account, or cloud account, leave it out of scope until it
can. Keep the scope record with the results, because findings without their
authorization context cannot be shared, retained, or defended later.

## Building the own-asset inventory

Use the results as a candidate list to reconcile against the authoritative DNS zone export, not as an inventory by themselves. Record each candidate name, the source that reported it, whether it currently resolves, and the internal owner once identified. The defensive value is finding names the organization created and forgot: campaign sites, staging hosts, and vendor delegations that still carry the organization's name and trust.

## Rate limits and source etiquette

Public sources and APIs are shared infrastructure with published limits.
Configure conservative request rates, honor provider quotas and terms, cache
results instead of re-querying, and stop when a source signals throttling
rather than retrying aggressively. API keys belong in the operator's secret
store, never in this repository, in shell history shared with others, or in
result files; record only that a keyed source was enabled and who owns the
key. Schedule recurring reviews at a cadence the sources can sustain, and
prefer a complete review of a narrow scope over a partial sweep of everything.

## Data handling and retention

Results describe the organization's own exposure, which makes them sensitive
even though every input was public. Store them with access limited to the
teams that own the findings, encrypt them at rest where the platform supports
it, and set a retention period tied to the review cadence: long enough to diff
against the next review and to prove a finding was remediated, short enough
that stale inventories do not accumulate. Redact personal data that is not
needed for remediation before sharing summaries, and never publish raw result
files. When retention expires, delete results and the scope record together,
or archive both under the same access rules as incident records.

## Validation against known assets

Validate against known names that any complete review should surface and a retired name that should be classified historical. Confirm the offline normalization pattern in this cookbook parses the output in use, and note which sources answered, because search-engine coverage is uneven and a quiet source is not evidence that a name does not exist.

## False-positive triage

Search indexes retain deleted pages, similarly named organizations pollute results, and wildcard records make candidate names appear live. Triage with the zone export, current resolution from the organization's resolver, and owner confirmation, ending each candidate as confirmed-owned, vendor-managed, retired, or not-ours with the evidence kept.

## Failure modes

Search engines throttle automated queries, result formats change without notice, and older tool versions drift from current source behavior. Respect source rate limits and terms, record run duration and source failures, and cross-check important inventories with a second method before declaring the domain fully inventoried. Partial coverage must be labeled partial in any report.

## Reporting

Report findings as inventory deltas with owners and dates: what is newly
visible, what disappeared, what remains unexplained, and what was confirmed
expected. State coverage honestly, including sources that failed, quotas that
truncated results, and scopes that were excluded. A short report that a
service owner can act on is worth more than a raw dump, and every unexplained
item should leave the review with a named owner and a follow-up date. Close
the loop by re-running the same scope after remediation and recording that
the finding is gone, rather than assuming the fix worked.
