# oscal-crosswalk

A reusable, machine-readable crosswalk between a security program's **use cases** and the frameworks most mid-sized, multi-country technology companies end up answering to, expressed in [OSCAL](https://pages.nist.gov/OSCAL/) 1.1.2.

Frameworks mapped:

| id | framework |
|---|---|
| `iso-27001-2022` | ISO/IEC 27001:2022 Annex A controls and clauses |
| `soc2-tsc-2017` | AICPA SOC 2 Trust Services Criteria (2017, with 2022 points of focus) |
| `cyber-essentials-v3-2` | NCSC Cyber Essentials v3.2, the five technical controls |
| `nist-csf-2-0` | NIST Cybersecurity Framework 2.0 categories and subcategories |
| `nist-sp-800-53-r5` | NIST SP 800-53 Rev 5 controls |
| `cis-controls-v8-1` | CIS Critical Security Controls v8.1 safeguards |
| `hipaa-security-rule` | HIPAA Security Rule (45 CFR 164 Subpart C) and Breach Notification Rule (Subpart D) |
| `data-protection-overlay` | Obligation-level overlay: UK GDPR, POPIA (South Africa), NDPA 2023 (Nigeria), Kenya DPA 2019 |

## Why now

On 29 October 2026 WIRED reported that a contractor connected a personal AI coding agent to a US Department of Defense production network using their own administrative login. The agent ran for about two months and appears to have sent credentials and a network map to a site already flagged as unsafe for AI agents. Nothing in that story required unusual skill. It required one person deciding that an agent with their own credentials was the fastest way to get work done, and an environment with no control that said otherwise.

ISO/IEC 42001 and the NIST AI RMF tell organizations how to govern AI systems. Neither says how an agent authenticates, what it may do alone, where it may send data, or how a person stops it in seconds. The Agentic AI Control Framework in this repository is an attempt to write those controls down in a form that an AIMS certification or an RMF profile can absorb, and the crosswalk catalog alongside it is the map from a security program's everyday use cases to the frameworks most companies end up answering to. Both are free to reuse, and both are starting points rather than attestations.

## Why use cases, not controls

Most crosswalks map one framework's controls to another's. That is useful for auditors and useless for the people running the program, who think in terms of the things they actually operate: "endpoint inventory", "privileged access", "vendor intake", "incident intake and routing". This repository makes those use cases the unit of record. Each use case is an OSCAL `control` in a catalog, and the framework requirements it satisfies are carried as `crosswalk` properties. A company then states, per use case, whether it is operating, partial or planned, and the framework coverage falls out.

57 use cases across 15 program areas are included. They were distilled from a real program; the catalog itself contains no organization-specific data.

## Agentic AI Control Framework (ACF)

A second catalog, `catalogs/agentic-ai-control-framework.json`, holds 45 controls in 14 domains for AI systems that act through tools and credentials, structured on ISO/IEC 42001:2023 and NIST AI RMF 1.0 with related ISO 27001, SP 800-53 and NIST AI 600-1 references. Three levels (Baseline, Elevated, Critical) are expressed as profiles in `profiles/acf-*.json`. The readable version is `docs/agentic-control-framework.md`; the flat table is `crosswalk/agentic-crosswalk.csv`.

## Layout

```
catalogs/program-use-case-catalog.json     the 57 use cases with crosswalk props (OSCAL catalog)
catalogs/agentic-ai-control-framework.json 45 agentic controls on ISO/IEC 42001 and NIST AI RMF (OSCAL catalog)
profiles/<framework>.json                  one OSCAL profile per framework selecting the use cases mapped to it
component-definitions/example-security-program.json
                                           template component definition; every implemented-requirement is a placeholder
crosswalk/crosswalk.csv | crosswalk.json   the same mapping as a flat table for spreadsheets and BI tools
crosswalk/frameworks.json                  framework ids, titles and the Cyber Essentials control names
schemas/                                   NIST OSCAL 1.1.2 JSON schemas (downloaded by the validator)
scripts/validate.py                        validates every OSCAL file against the official schemas
docs/                                      mapping notes and conventions
```

## How the crosswalk is encoded

Each control carries properties of the form:

```json
{"name": "crosswalk", "ns": "https://github.com/Docsaf/oscal-crosswalk/ns/crosswalk", "class": "nist-csf-2-0", "value": "PR.AA-05"}
```

`class` is the framework id, `value` is the requirement identifier as the publisher writes it. Framework text is never reproduced; the back matter links to each publisher.

## Using it for your own program

1. Copy `component-definitions/example-security-program.json` and rename it.
2. For each `implemented-requirement`, set `implementation-status` to `implemented`, `partial`, `planned` or `not-applicable`, and write the description: who operates it, how, and where the evidence lives.
3. Run `python3 scripts/validate.py`.
4. Filter by framework with the profile you need, or pivot `crosswalk/crosswalk.csv` by framework column and your status column to get a gap register for that certification.

An organization-specific status view (which use cases operate today, which are planned) belongs in your own private repository or tooling, not here.

## Mapping conventions

- ISO 27001 references are Annex A control numbers (for example `5.24`) or clause numbers marked `(clause)`.
- SOC 2 references are TSC criteria (`CC7.3`); `P series` means the privacy criteria as a set.
- Cyber Essentials maps only to its five technical controls, so governance use cases carry no CE reference by design.
- NIST CSF 2.0 references are categories (`GV.RM`) where the whole category applies, subcategories (`PR.AA-05`) where a specific outcome applies.
- SP 800-53 references include enhancements in parentheses (`AC-6(1)`); `all -1 controls` denotes the policy-and-procedures control of every family.
- HIPAA references are to 45 CFR 164 paragraphs; the Breach Notification Rule is cited as `164.400 to 164.414`.
- The data-protection overlay is an obligation map (articles and sections), owned in practice by Legal and a DPO, and is not a control mapping.

Mappings are a starting point and carry no attestation. Confirm each referenced requirement against the framework text and your own evidence before claiming coverage. Corrections are welcome as pull requests; please cite the framework text in the PR description.

## Validation

```
pip install jsonschema regex
python3 scripts/validate.py
```

The validator downloads the OSCAL 1.1.2 schemas on first run and uses the `regex` module because the schemas rely on Unicode property classes that Python's `re` does not support.

## License

Mapping data and documentation: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Scripts: MIT. Framework texts remain the property of their publishers and are referenced, not reproduced.

Maintained by Dr. Safi Mojidi ([@Docsaf](https://github.com/Docsaf)). Version 0.1.0, 31 October 2026.

## Learning with Hacking the Workforce

Starter exercise for anyone heading into GRC: open `crosswalk/crosswalk.csv`, pick one control area, and write two sentences on how two frameworks (for example ISO 27001 and NIST CSF) describe it. Add it to your portfolio ([template and Lab 00 here](https://github.com/Docsaf/github-portfolio)).

Part of [Hacking the Workforce](https://www.hackingtheworkforce.org) coaching and the ACCESS Granted path.
