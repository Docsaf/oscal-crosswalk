# Mapping notes

## Program areas

Governance and program management; Risk management; Asset management; Identity and access management; Endpoint security; Vulnerability and patch management; Logging, monitoring and detection; Incident response; Third-party and contract security; People and awareness; Data protection and product security; AI governance; Compliance and audit; Communication; Agentic defense (an AI security agent operated as a first line of defense).

## Decisions worth knowing

- **Incident notification clocks.** INC-06 and COM-04 carry the 72-hour clocks from UK GDPR Art 33, NDPA s40 and Kenya DPA s43, and POPIA s22's "as soon as reasonably possible". HIPAA's 60-day outer limit (164.404) is referenced through the Breach Notification Rule range.
- **AI governance rows (AI-01, AI-02, AGT-01 to AGT-04).** No framework yet has a dedicated control set for agentic systems, so these map to the nearest existing requirements: policy (PL-1), unauthorized software (CM-10, CM-11), least privilege for non-human identities (AC-6), audit (AU-2, AU-12), and automated decision-making obligations (UK GDPR Art 22, Art 35). Expect these to move when ISO/IEC 42001 and the NIST AI RMF profiles are added.
- **Cyber Essentials.** Only AST, IAM, END, VUL, TPR-02 and AUD-03/04 rows map, because CE's scope is the five technical controls. A governance row with "none" under CE is correct, not a gap.
- **Data-protection overlay.** Articles are cited at the level a DPO would recognize (Art 28 processors, Art 30 records, Art 32 security, Art 33/34 breach). This column is an obligation map and should be owned by Legal.

## Adding a framework

1. Add the id and title to `crosswalk/frameworks.json` and to the `FW` list in whatever generator you use.
2. Add a `crosswalk` prop per use case with `class` set to the new id.
3. Generate a profile under `profiles/` that selects the mapped use cases.
4. Run the validator.

## Status vocabulary for component definitions

`implemented`, `partial`, `planned`, `not-applicable`. A use case is "implemented" only when it has a named owner, evidence of operation and a review cadence.
