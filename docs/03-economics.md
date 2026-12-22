# Economics by design

A model call is the expensive way to answer. ANVAYA treats cost as a gate on the path, not as a report after the invoice.

The order is fixed. A later tier runs only when the earlier tier cannot answer, and only when the department still has ceiling left.

```mermaid
flowchart LR
    Q["Question, bound to a department"] --> M{"Memory hit<br/>same department, same rule version"}
    M -- yes --> DONE["Answer<br/>no model call"]
    M -- no --> RET{"Granted rows<br/>already retrieved"}
    RET -- yes --> DONE
    RET -- no --> CAP{"Ceiling left"}
    CAP -- no --> WAIT["Wait or refuse<br/>do not borrow"]
    CAP -- yes --> S{"Small model<br/>confident enough"}
    S -- yes --> DONE
    S -- no --> L["Large model<br/>then write the tier to the audit"]
    L --> DONE
```

## The cache ladder

Four stores, one rule: the key contains the department and the version of the policy that allowed the answer.

| Tier | Holds | Miss cost | Must never |
| --- | --- | --- | --- |
| Memory | A previous final answer for this department | Almost nothing | Serve Health's answer to Police |
| Retrieval | Rows already read under a live grant | A store read | Outlive the grant that justified them |
| Small model | A local or cheap instruct model | A small card or a CPU slice | Run when the ceiling is spent |
| Large model | The high tier, called rarely | The real money | Be the default |

When a grant dies, retrieval entries that exist only because of that grant die with it. A cache that outlives the grant is a copy the revoke forgot to make.

Policy version sits in the key so a tightened rule cannot keep returning yesterday's looser answer.

## Smart inference

The router asks one question: what is the cheapest tier that is allowed to try, and is it good enough to stop.

- A lookup in the caller's own files does not need a model.
- A short classification, a form fill, a repeated departmental question: small model.
- A long draft that the small model marks as unsure: large model, once, and the answer is cached for that department.
- Speech and other specialised routes stay on the route that was approved for them. The router does not "upgrade" them onto a general model for sport.

Confidence is a threshold the tower sets. The model does not get to promote itself to the expensive tier by saying it is unsure of everything. That is a bill, not a virtue.

## GPU placement

Cards are a pool. Departments have ceilings. A job is placed on the cheapest free device that can hold it without crossing the caller's ceiling.

- The ceiling is an approval, recorded before the work runs.
- Placement may pack many small jobs onto one card.
- Placement may not pack Police's work onto Health's remaining ceiling.
- If nothing fits, the job waits. Waiting is a correct outcome.
- An idle slice is released. Holding a card "just in case" is a cost bug.
- A sealed training job is not an inference route. The live router refuses its name until the tower releases it.

Today the platform records those ceilings and enforces the doors around them. Live packing across a multi-node GPU pool is the forward design, on this same rule. We do not pretend a meter we have not switched on is already counting joules.

## Orchestration choices that save money

- **Batch what is not interactive.** Evaluations and backfills do not jump the interactive queue.
- **One workspace at a time in the small deployment.** A second department does not silently keep a second notebook server warm.
- **Fail closed on the tool.** A revoked tool is not retried against a different door.
- **Write the tier next to the answer.** The audit can show that the expensive model was rare. If it cannot, the ladder is theatre.

## What "economics by design" rules out

- A shared cache key with no department.
- A default route that is the largest model.
- A quota that is only a chart.
- A training run that becomes callable because its name leaked into a prompt.
- A department that keeps a card warm by never releasing it.

The point of the fabric is that every department can have intelligence without every department owning a cluster.
