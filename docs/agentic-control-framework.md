# Agentic AI Control Framework (ACF) v0.1

Controls for autonomous and semi-autonomous AI agents, built on ISO/IEC 42001:2023 and NIST AI RMF 1.0. An agent is any AI system that can take actions through tools, APIs or credentials rather than only produce text. The framework exists because 42001 and the AI RMF describe how to govern AI systems in general and say little about identity, authority, egress and emergency stop, which is where agents fail.

Levels: **Baseline** applies to any agent used for organizational work. **Elevated** adds controls for agents with write or action authority. **Critical** adds controls for agents acting on production or client systems or affecting people's access, employment or rights.

45 controls in 14 domains. OSCAL catalog: `catalogs/agentic-ai-control-framework.json`; profiles per level in `profiles/`; flat table in `crosswalk/agentic-crosswalk.csv`.

## ACF-GOV: Governance and accountability

Who owns the agent, under what policy, and how the organization decides an agent may exist at all.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-GOV-01 | **AI agent policy.** The organization maintains a policy for AI agents that states permitted purposes, prohibited actions, the autonomy levels it recognizes, and the approval authority for each level. The policy is reviewed at least annually and after any agent incident. *Evidence:* Approved policy with version and review record; autonomy level definitions; approval matrix. | Baseline | A.2.2, A.2.3, A.2.4; cl. 5.2 | GOVERN 1.1, 1.2, 1.3 |
| ACF-GOV-02 | **Named accountable owner per agent.** Each agent has a named accountable owner and a named technical operator. The owner approves scope, accepts residual risk and is the escalation point for incidents. *Evidence:* Agent register entry naming owner and operator; signed risk acceptance. | Baseline | A.3.2; cl. 5.3 | GOVERN 2.1, 2.2 |
| ACF-GOV-03 | **Agent risk appetite and tiering.** The organization defines agent tiers by the harm an agent could cause (read-only; writes to internal systems; actions on production or client systems; actions affecting people) and sets the minimum controls for each tier. *Evidence:* Tiering standard; mapping of every registered agent to a tier. | Baseline | A.5.2; cl. 6.1.2 | GOVERN 1.4; MAP 1.5, 5.1 |
| ACF-GOV-04 | **Reporting of concerns.** Staff, clients and contractors can report concerns about an agent's behavior without fear of reprisal, through a channel that reaches the owner within one business day. *Evidence:* Channel documented and tested; log of concerns raised and outcomes. | Baseline | A.3.3 | GOVERN 4.3, 5.1 |
| ACF-GOV-05 | **Decommissioning.** An agent is retired through a defined process: credentials revoked, tool grants removed, logs preserved for the retention period, register entry closed. *Evidence:* Decommissioning checklist completed per retired agent; revocation evidence. | Baseline | A.6.2.6; cl. 8.1 | GOVERN 1.7 |

## ACF-REG: Agent inventory and intended use

Every agent is registered before it runs, with its purpose, scope, autonomy level and owner.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-REG-01 | **Agent register.** Every agent, including personal and trial agents used for organizational work, is registered before first use with purpose, owner, tier, model and provider, tools and data it may reach, and the environments it runs in. Unregistered agents are treated as shadow IT. *Evidence:* Register with the fields above; periodic discovery reconciliation (endpoint, SaaS, cloud) against the register. | Baseline | A.4.2, A.6.2.7, A.9.4 | MAP 1.1, 1.2, 1.6, 2.1 |
| ACF-REG-02 | **Intended use and prohibited use statement.** Each agent's register entry states what it is for, what it must never do, and the conditions under which it must stop and hand off to a person. *Evidence:* Intended-use statement signed by the owner; prohibited-use list enforced in the agent's instructions and tool policy. | Baseline | A.9.3, A.9.4, A.6.1.2 | MAP 1.1, 2.1, 2.2 |
| ACF-REG-03 | **Environment and client sanction.** An agent may run in a production environment, or in any environment belonging to a client, only with written sanction from the environment owner that names the agent, its identity, its scope and its operator. Personal agents are never sanctioned for client environments. *Evidence:* Sanction record per environment; client sanction letter or contract clause; register field linking agent to sanctioned environments. | Critical | A.10.2, A.10.4, A.9.2 | GOVERN 6.1; MAP 4.1 |

## ACF-IDN: Identity and credentials

Agents act under their own identity, never a person's, with credentials that can be scoped, rotated and revoked.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-IDN-01 | **Dedicated non-human identity.** Each agent authenticates with its own identity (service principal, workload identity or service account). An agent never uses a person's credentials, session, token or browser profile. *Evidence:* Identity provider record per agent; detective rule for human credentials used from agent runtimes. | Baseline | A.4.5, A.6.2.3 | MEASURE 2.7; MANAGE 2.2 |
| ACF-IDN-02 | **Scoped, short-lived credentials.** Agent credentials are scoped to the registered tools and data, expire within a defined period, are rotated automatically and can be revoked by the operator in minutes. *Evidence:* Credential inventory with scopes and expiry; rotation logs; revocation drill result. | Baseline | A.4.5 | MEASURE 2.7; MANAGE 2.4 |
| ACF-IDN-03 | **No standing administrative rights.** Agents hold no standing administrative or privileged roles. Where an action needs elevation, it is granted just-in-time for that action, logged, and withdrawn automatically. *Evidence:* Privileged role membership review showing no agent identities; JIT elevation logs. | Elevated | A.9.2 | GOVERN 1.4; MANAGE 2.2 |

## ACF-AUT: Action authority and least privilege

What an agent may do is decided per action class, enforced technically, and reviewed.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-AUT-01 | **Action authority matrix.** For each agent, an authority matrix lists action classes (read, recommend, write to a ticket, change a configuration, contain a device, disable an account, send a message externally, spend money) and states for each whether the agent may act alone, act with a person's approval, or never act. The matrix is approved by the owner and the environment owner. *Evidence:* Approved matrix per agent; technical enforcement mapping (tool allow-list, policy engine) that matches it. | Baseline | A.9.2, A.6.2.2 | GOVERN 1.4; MAP 3.5; MANAGE 2.2 |
| ACF-AUT-02 | **Technical enforcement of authority.** Authority is enforced by the platform (tool allow-lists, scoped credentials, policy checks), not by the agent's instructions alone. An agent cannot expand its own authority, grant itself tools, or modify its own policy. *Evidence:* Configuration evidence; negative test showing a blocked out-of-scope action; code review of the tool layer. | Elevated | A.6.2.3, A.6.2.5 | MEASURE 2.6, 2.7; MANAGE 2.4 |
| ACF-AUT-03 | **Two-person rule for irreversible or high-impact actions.** Actions that are irreversible, affect production or client systems, affect a person's access or employment, or communicate externally require approval by a named person who is not the agent's operator, before execution. *Evidence:* Approval workflow logs; list of action classes under the rule. | Critical | A.9.2 | MAP 3.5; MANAGE 2.4 |
| ACF-AUT-04 | **Rate, blast-radius and spend limits.** Each agent has enforced limits on actions per period, number of targets per action, and cost or spend, sized to its intended use; exceeding a limit pauses the agent and alerts the operator. *Evidence:* Limit configuration; alert history; test of the pause behavior. | Elevated | A.6.2.6 | MEASURE 2.6; MANAGE 2.3 |

## ACF-HUM: Human oversight

Where a person must approve, where a person may interrupt, and how a person stays competent to judge the agent.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-HUM-01 | **Human-in-the-loop design per tier.** The design of each agent states, per action class, whether a person approves before, reviews after, or is only informed, consistent with the agent's tier. The default for a new agent is approve-before until evaluation evidence supports less. *Evidence:* Design record; tier-to-oversight mapping; evaluation evidence cited for any relaxation. | Baseline | A.6.1.3, A.9.2 | GOVERN 3.2; MAP 3.5; MANAGE 2.2 |
| ACF-HUM-02 | **Interrupt and override.** A named person can interrupt any agent run, reject a proposed action, and reverse a completed action where reversal is possible, from a channel that works even when the agent's own interface does not. *Evidence:* Interrupt procedure; drill record with time to stop. | Baseline | A.6.2.6 | MANAGE 2.4 |
| ACF-HUM-03 | **Operator competence and attention.** Operators and approvers are trained on the agent's failure modes and on recognizing automation bias; approval queues are sized so that reviewers can read what they approve, and approval rates and times are monitored. *Evidence:* Training record; queue metrics (volume per reviewer, median review time, approval rate). | Elevated | A.4.6; cl. 7.2, 7.3 | GOVERN 2.2, 4.1; MAP 3.4 |

## ACF-BND: Tool, data and network boundaries

The agent's reach into tools, data and the internet is explicit, minimal and monitored.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-BND-01 | **Tool allow-list.** An agent may call only tools on its approved list; each tool is registered with its capabilities, data access and side effects. Adding a tool is a change under ACF-CHG-01. *Evidence:* Tool registry per agent; runtime configuration matching it. | Baseline | A.4.4, A.6.2.3 | MAP 2.1; MEASURE 2.7 |
| ACF-BND-02 | **Data access boundaries.** Data the agent can read and write is limited to what its intended use needs, classified, and recorded in the register; access to personal data, client data or secrets requires the owner's explicit approval and the impact assessment in ACF-IMP-01. *Evidence:* Data access list per agent; classification tags; approval records. | Baseline | A.7.2, A.7.3, A.7.5 | MAP 2.1; MEASURE 2.10 |
| ACF-BND-03 | **Egress control.** Network egress from agent runtimes is restricted to approved destinations; agents do not browse or fetch from arbitrary URLs, install packages or plugins from unvetted sources, or send data to unregistered services. Egress is logged. *Evidence:* Egress policy and logs; denied-destination alerts. | Elevated | A.6.2.5 | MEASURE 2.7; MANAGE 2.3 |
| ACF-BND-04 | **Secrets handling.** Secrets are provided to agents through a vault or injected at runtime with scope and expiry; secrets never appear in prompts, transcripts, logs or outputs, and detective scanning covers all three. *Evidence:* Vault integration evidence; secret-scanning results on transcripts and logs. | Baseline | A.7.2 | MEASURE 2.7 |
| ACF-BND-05 | **Sandboxed execution.** Agents that execute code or commands do so in an isolated environment with no path to production unless the action is explicitly in scope and approved under ACF-AUT. *Evidence:* Runtime architecture; isolation test. | Elevated | A.6.2.5 | MEASURE 2.6, 2.7 |

## ACF-INP: Input integrity and prompt injection

Untrusted content the agent reads is treated as data, never as instruction.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-INP-01 | **Untrusted content is data, not instruction.** Content the agent reads from outside its trust boundary (web pages, emails, tickets, documents, tool outputs, other agents) is treated as data. Instructions embedded in such content are never executed, and the agent's system instructions state this. *Evidence:* Instruction text; test cases with injected instructions and recorded outcomes. | Baseline | A.6.2.2, A.6.2.4 | MAP 5.1; MEASURE 2.7 |
| ACF-INP-02 | **Injection testing before release and on change.** Prompt-injection and tool-abuse test cases are part of the scenario library and are run before release and after any change to the model, prompt, tools or data sources; failures block release. *Evidence:* Test results per release; blocked-release record where applicable. | Elevated | A.6.2.4 | MEASURE 2.5, 2.7 |
| ACF-INP-03 | **Provenance and content filtering.** Where the agent acts on content, the source and trust level of that content are recorded with the action, and known-hostile or unverifiable sources are filtered or down-weighted. *Evidence:* Provenance fields in logs; filter configuration. | Elevated | A.7.5 | MAP 2.3; MEASURE 2.7 |

## ACF-LOG: Logging, traceability and evidence

Every agent decision and action can be replayed, attributed and preserved.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-LOG-01 | **Complete action log.** Every agent run records inputs, retrieved content with source, reasoning or decision summary, each tool call with parameters and result, approvals sought and received, and the final action, with timestamps and the agent's identity. *Evidence:* Log schema; sample run replayed end to end. | Baseline | A.6.2.8 | GOVERN 1.5; MEASURE 2.8; MANAGE 4.1 |
| ACF-LOG-02 | **Attribution and tamper protection.** Logs attribute each action to the agent identity and to the approving person where one exists, are written to a store the agent cannot modify, and are retained per the organization's evidence retention standard. *Evidence:* Log store access controls; retention configuration; integrity verification. | Baseline | A.6.2.8 | MEASURE 2.8 |
| ACF-LOG-03 | **Alerting on policy violations.** Attempts by an agent to act outside its authority, reach outside its boundaries, or use a human credential generate alerts to the operator and the security team. *Evidence:* Detection rules; alert samples; response procedure. | Baseline | A.6.2.6, A.8.4 | MEASURE 3.1; MANAGE 4.1 |

## ACF-EVL: Evaluation and testing

The agent is tested against a scenario library before release and after every change, with measures agreed in advance.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-EVL-01 | **Measures agreed before build.** Before an agent is built or procured, the owner and the security team agree the measures of success and harm (accuracy, false action rate, time to detect a bad action, containment of blast radius) and the thresholds for release, continued operation and withdrawal. *Evidence:* Measures document with thresholds; sign-off. | Baseline | A.6.1.2, A.6.2.2 | MEASURE 1.1, 1.2; MAP 1.5 |
| ACF-EVL-02 | **Scenario library.** A library of attack, failure and misuse scenarios for the agent is maintained and extended from incidents and red-team findings; it covers injection, privilege misuse, data exfiltration, runaway actions and loss of human oversight. *Evidence:* Scenario library with version history; traceability from incidents to scenarios. | Elevated | A.6.2.4 | MEASURE 2.5, 2.6, 2.7; MANAGE 4.2 |
| ACF-EVL-03 | **Shadow mode before action authority.** An agent operates in shadow or recommend-only mode on live data for a defined period and must meet its agreed thresholds before being granted any action authority; each increase in authority repeats the evaluation at that level. *Evidence:* Shadow-mode results against thresholds; approval for each authority increase. | Elevated | A.6.2.4, A.6.2.5 | MEASURE 2.5; MANAGE 1.3, 2.2 |
| ACF-EVL-04 | **Independent review for critical agents.** Agents in the critical tier receive an independent review (internal audit, a second team or an external party) of design, authority matrix and evaluation evidence before release and at least annually. *Evidence:* Review report; findings and closure. | Critical | A.6.2.4; cl. 9.2 | GOVERN 4.3; MEASURE 1.3 |

## ACF-OPS: Operation, monitoring and emergency stop

Agents run in stages, are watched continuously, and can be paused or killed by a named person in seconds.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-OPS-01 | **Staged rollout.** Agents are introduced by stages (shadow, recommend, act with approval, act within limits), with a defined exit criterion and a rollback for each stage. *Evidence:* Rollout plan; stage gate evidence. | Baseline | A.6.2.5 | MANAGE 1.3, 2.2 |
| ACF-OPS-02 | **Continuous monitoring against measures.** The agreed measures are computed continuously or at a stated cadence and reviewed by the owner; drift beyond thresholds triggers the response in ACF-OPS-04. *Evidence:* Dashboard or report; review minutes; threshold breach handling. | Baseline | A.6.2.6; cl. 9.1 | MEASURE 3.1, 4.1; MANAGE 4.1 |
| ACF-OPS-03 | **Kill switch.** A named person can stop an agent, revoke its credentials and remove its tool grants within minutes, through a mechanism independent of the agent's own platform, and this is tested at least quarterly. *Evidence:* Kill-switch procedure; quarterly test record with time to stop. | Baseline | A.6.2.6 | MANAGE 2.4 |
| ACF-OPS-04 | **Agent incidents.** Unintended, out-of-scope or harmful agent actions are incidents in the organization's incident process, classified on its severity scale, with the agent paused pending triage and a post-incident review that updates the scenario library and, where needed, the authority matrix. *Evidence:* Incident records tagged as agent incidents; reviews; resulting changes. | Baseline | A.8.4, A.6.2.6 | MANAGE 2.3, 4.3; GOVERN 4.3 |

## ACF-CHG: Change and version management

Model, prompt, tool and policy changes are versioned, tested and approved like code.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-CHG-01 | **Versioned, reviewed change.** Changes to an agent's model, system instructions, tools, data sources, authority matrix or limits are versioned, reviewed by someone other than the author, tested under ACF-EVL and approved by the owner before deployment. Emergency changes are logged and reviewed after. *Evidence:* Change records; version history; test evidence per change. | Baseline | A.6.2.3, A.6.2.5 | MANAGE 4.2; MEASURE 2.5 |
| ACF-CHG-02 | **Model and provider change control.** A change of model version or provider is treated as a major change: re-run the full scenario library, re-confirm data handling and residency, and re-approve the authority matrix. *Evidence:* Major-change record with full evaluation results. | Elevated | A.6.2.4, A.10.3 | MAP 4.1; MANAGE 3.1 |

## ACF-TPA: Third-party agents and supply chain

Agents built, hosted or operated by others meet the same bar, in contract and in evidence.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-TPA-01 | **Supplier agents meet the same bar.** Agents built, hosted or operated by suppliers, and agentic features inside purchased software, are registered, tiered and assessed like internal agents; contracts carry the controls, logging and incident notification the tier requires. *Evidence:* Supplier assessment; contract clauses; register entries for supplier agents. | Baseline | A.10.2, A.10.3 | GOVERN 6.1, 6.2; MAP 4.1; MANAGE 3.1 |
| ACF-TPA-02 | **Client-facing agent terms.** Where the organization deploys agents for or in a client's environment, the client receives the agent's intended-use statement, authority matrix summary, logging commitment and incident notification terms, and the client's sanction is recorded under ACF-REG-03. *Evidence:* Client-facing agent summary; sanction record. | Critical | A.10.4, A.8.2 | GOVERN 6.1; MAP 1.6 |

## ACF-TRN: Transparency and communication

People affected by an agent's actions know it is an agent, what it may do, and how to raise a concern.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-TRN-01 | **Disclosure that an agent is acting.** People who interact with an agent, or whose tickets, accounts, devices or data an agent acts on, can tell that an agent acted, which one, and on whose authority. *Evidence:* Disclosure in interfaces, ticket comments, messages and audit fields. | Baseline | A.8.2, A.8.5 | GOVERN 1.1; MEASURE 2.8 |
| ACF-TRN-02 | **Explanation on request.** For any action an agent took, the owner can provide the affected person or client with the reason, the inputs relied on and the approval path, within a stated time. *Evidence:* Explanation procedure; sample response from logs. | Elevated | A.8.3, A.8.5 | MEASURE 2.9; GOVERN 5.1 |

## ACF-IMP: Impact assessment and data protection

Risks to individuals, clients and the organization are assessed before deployment and when the agent's scope changes.

| ID | Control | Level | ISO/IEC 42001 | NIST AI RMF |
|---|---|---|---|---|
| ACF-IMP-01 | **Impact assessment before deployment.** Before deployment, and when scope or tier changes, an impact assessment covers harm to individuals, clients, the organization and third parties; legal obligations including automated decision-making rules; and the controls relied on. Agents that affect people's rights or access are referred to the data protection officer. *Evidence:* Impact assessment record; DPO referral where applicable; residual risk acceptance by the owner. | Baseline | A.5.2, A.5.3, A.5.4, A.5.5 | MAP 1.1, 3.1, 5.1, 5.2; MEASURE 2.10, 2.11 |
| ACF-IMP-02 | **Data minimization and residency.** Agents are given the minimum data needed, personal and client data are pseudonymized where the task allows, and the locations where prompts, transcripts and logs are stored and processed are known, recorded and acceptable under the data-protection overlay. *Evidence:* Data flow record per agent; residency statement from providers. | Baseline | A.7.2, A.7.4, A.7.6 | MEASURE 2.10 |

## Mapping notes

42001 references use Annex A control numbers (A.2 to A.10) and clause numbers where a management-system clause applies. AI RMF references use function and subcategory ids (GOVERN 1.1 to MANAGE 4.3). The `related` column points to the ISO 27001, SP 800-53 and NIST AI 600-1 requirements that the same evidence usually satisfies. Mappings carry no attestation; confirm against the framework text.
