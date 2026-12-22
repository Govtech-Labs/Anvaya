# The control tower and the agent

An agent is useful because it will try things. That is also why it cannot be the place where permission lives.

ANVAYA splits the two. The agent proposes a typed action. The tower allows it or refuses it. The record keeps the result. The agent may become a better proposer. It does not become a second tower.

## The tower

The tower is one surface for the operator:

- departments and who belongs to them
- the catalogue of datasets, and the requests against them
- grants, including the until-date and the revoke
- models approved for a department, with a ceiling
- tools an agent may call, and the switch that suspends a tool
- quotas
- the audit of allows, denies, revokes, and restores

Governance is a screen and a check, not a paragraph in a system prompt. A prompt can be talked out of a rule. A check that sits in front of the tool cannot.

## The occasion

An agent run is an occasion, not a resident with its own keys.

1. It is born with a caller: a department, or the platform.
2. It may plan and it may propose one typed action. List the datasets this caller can see. Read rows of a named dataset. Ask a model a question inside the ceiling.
3. It has no direct socket to the object store and no right to declare itself approved.
4. The floor computes the decision from the caller, the target, the grant table, and the clock. The agent's own claim about how sensitive the action is does not enter that computation.
5. Allow executes. Deny does not. Both are written.
6. The occasion ends. What persists is the audit, and a memory of the denial that the next occasion may consult.

## Getting smarter

"Self-improving" is a narrow, safe loop.

- If a read was denied, the next proposal does not repeat it as though the deny were a suggestion.
- If a small model answered well enough, the next similar question stays on that tier.
- If an evaluation set fails after a change, the change is not promoted.

The memory holds outcomes. It does not hold authority. A remembered deny cannot be edited into an allow. That edit would be a second grant path, and there is only one.

## Self-healing

Healing prefers the direction that reduces power.

| Event | Response | Why this direction |
| --- | --- | --- |
| Grant revoked or expired | The next read is refused and written | Access dies without a migration project |
| Tool suspended | The call is recorded as revoked and the tool is not invoked | A dead tool must not look like a success |
| Model route failing | The route is demoted; the last good cheaper tier answers | Users keep a service; the bad tier stops spending |
| Evaluation fails | The candidate is not promoted | A gain in fluency may not buy a drop in the floor |
| Fine-tune not yet released | The live inference route refuses that name | A training job is not an endpoint |

Promotion waits. Demotion does not. Rollback of a model is a tower action, not a prompt.

We do not describe this as a swarm that rewrites its own code in production. The immune system we operate is revoke, suspend, demote, and refuse. The richer health loop, across a large fleet, is the design in front of us. It uses the same asymmetry.

## Orchestration

The tower orchestrates. Departments do not broadcast.

- A department is not told about every file in every other department. It sees what policy places on its catalogue.
- Work is dispatched to a tool or a model tier. It is not sprayed across agents in the hope one of them is allowed.
- A sensitive state change that an untrusted caller asks for waits for a person on the tower. The agent does not approve its own grant.
- Collusion between departments looks, in this fabric, like a grant that should not exist. The audit is how an operator sees the edge. Welfare is not "more sharing." Sharing without a live grant is a fault.

## The cast, in plain words

We do not name mythological officers. The contracts are enough.

| Part | Contract |
| --- | --- |
| Department node | Owns files, models, workspace. Is not the center. |
| Catalogue | Names what may be asked for. Is not a copy of the rows. |
| Grant | The only cross-department read. Has an until-date. Revocable. |
| Agent | Proposes a typed action. Holds no store key. |
| Tool door | The chokepoint. Checks the grant. Writes the call. |
| Policy floor | Deny by default. Ignores the agent's self-assessment. |
| Audit | Append only. Allow and deny are both facts. |
| Scheduler | Places inference inside the department ceiling. |
| Evaluation | The gate a model must pass before promotion. |

## A worked minute

Police asks to read a Health dataset.

1. Police can see the name because the catalogue allows a request.
2. A person on the tower approves a grant until a date.
3. A Police agent proposes `read rows`.
4. The tool door finds the grant, sees that it is active, and returns the rows.
5. The call is audited with the caller, the dataset, and the outcome.
6. On the until-date the same proposal is refused. The Health file has not moved.

That minute is the product. Everything else is how the minute stays true when the agents get faster.
