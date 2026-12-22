# ANVAYA

### The Intelligence Fabric

> हर विभाग अपनी जगह रहता है।
> ज्ञान साझा होता है। डेटा का स्वामित्व नहीं बदलता।
> एजेंट प्रस्ताव रखता है। फैसला नियंत्रण टावर का है।
> मॉडल सबसे बाद में बुलाया जाता है, और उसी स्तर पर जो काम सबसे कम लागत में कर सके।

ANVAYA is our home-grown intelligence fabric for a state made of departments.

A department keeps its files. Another department reads them only while a grant is alive. An agent may ask. The control tower decides. The model is called last, at the cheapest tier that can still do the work. Every allow and every deny is written down.

**One sentence.** The department stays where it is. The tower moves the permission, not the lake.

This repository is the public design of that platform. The running system is ours. This text is the face of it for a reviewer.

---

## Read this first

| If you have | Read |
| --- | --- |
| Two minutes | The picture and the five rules below |
| Ten minutes | [Departments](docs/01-departments.md), then [Honesty](docs/04-honesty.md) |
| The engineering | [Tower and agents](docs/02-tower-and-agents.md) and [Economics](docs/03-economics.md) |
| The rule in code | [design/](design/) — three short files, commented, runnable, not the production service |

---

## The picture

Departments are nodes. The tower is not a bigger department. It is the floor every node stands on. A line between two nodes is a grant. There is no line until someone approves one, and the line dies on revoke or on the until-date.

```mermaid
flowchart TB
    subgraph tower ["Control tower — deterministic, outside the model"]
        POL["Policy floor<br/>deny by default"]
        AUD["Audit<br/>append only"]
        SCH["Inference and GPU placement<br/>inside each department ceiling"]
    end

    H["Health<br/>files, models, workspace"]
    P["Police<br/>files, models, workspace"]
    R["Revenue"]
    A["Agriculture"]
    E["Education"]

    H -- "grant, while it lives" --> P
    P -- "request" --> POL
    H -- "own files, no grant needed" --> POL
    POL --> AUD
    POL --> SCH
    SCH --> H
    SCH --> P
    R --> POL
    A --> POL
    E --> POL
```

An agent never sits on that line by itself. It proposes a typed action. The floor allows it or refuses it. The audit keeps both.

---

## Five rules

1. **A department is the node.** Health, Police, Revenue, Agriculture, Education, and the state platform are tenants. A dataset is not a tenant. An environment is not a tenant.
2. **A grant is the only bridge.** The owner reads its own files without a grant. Everyone else reads only an active, unexpired grant. When the grant ends, the next read stops. The file stays where it was born.
3. **The agent proposes. The tower disposes.** The model is untrusted. The tool door, the grant check, and the quota check sit outside it. Learning may change the next proposal. Learning may not write a grant.
4. **Spend the cheap answer first.** Memory, then retrieved rows, then a small model, then a large model. A department cache is never another department's cache.
5. **Economics fails closed.** A department has a ceiling. When the ceiling is spent, the work waits or drops to a cheaper tier. It does not borrow another department's card.

---

## What the platform is for

A state does not have one brain. It has departments that must sometimes see each other's facts and must never hold each other's keys.

ANVAYA is that arrangement:

- **Shared knowledge.** A catalogue shows a dataset another department may ask for. The rows move only under a grant, and only for the life of that grant.
- **A control tower.** Tenancy, grants, model approval, tool permission, quotas, and the audit sit in one place. Operators govern there. They do not govern inside a prompt.
- **Agents that get sharper without getting looser.** A denied call is remembered so the next proposal stays inside what is still allowed. The memory is not an authority.
- **Self-healing on the safe side.** Revoke is immediate. A sick model route is demoted immediately. A new model is promoted only after an evaluation passes. The cheap direction is the safe direction.
- **Cost as a design, not a monthly surprise.** Caching, tiered inference, and placement inside a ceiling are how the fabric stays affordable when every department arrives.

---

## Design spine

These are the patterns the fabric is built on. They are ordinary, named, and strict. That is what makes them reviewable.

| Pattern | Where it shows up |
| --- | --- |
| Deny by default | No grant, no read. No tool permission, no call. |
| Policy outside the model | The same check runs for a person and for an agent. |
| Capability, not ambient trust | A caller carries a department. The dataset carries a department. The grant is the only cross edge. |
| Pure decision, separate record | The allow function returns a decision. The tower writes it. The decision can be tested without a database. |
| Cache key includes the tenant | A hit in Health is not a hit in Police. |
| Bulkhead | One department's burst stops at its ceiling. |
| Maker-checker on promotion | A model joins the live route only after evaluation. Removal does not wait for a meeting. |
| Circuit demotion | A failing tier is taken off the route. The last good cheaper tier answers. |
| Append-only audit | Allow, deny, revoke, and the tier that answered are the same kind of fact. |
| Least-privilege tools | An agent gets a narrow tool, not a store key and not a shell on the lake. |

The public prior art we respect is [Indra's Net](https://github.com/epimystic-dev/indras-net): a governed net in which each node can reflect the rules of the whole, no node is the center, and the model proposes while a deterministic floor disposes. ANVAYA is not that project, not a fork, and not a rebadge. The department, the grant, the catalogue, the tool door, and the cost ladder are ours. See [NOTICE](NOTICE.md).

---

## What already runs, and what this design commits

We would rather be exact than loud. A reviewer who wants the split should read [docs/04-honesty.md](docs/04-honesty.md).

| Already in the platform we operate | Design we are taking forward |
| --- | --- |
| Department is the tenant | A large fleet of self-rewriting agents |
| Owner reads its own files; others need a live grant | Cross-department analytic mesh at state scale |
| Tool door checks the grant, records the call, and will not run a revoked tool | Fleet-wide immune automation |
| Quotas stored as ceilings on the approval | Live joule meters on every card |
| A department workspace opens only for the granted department | A GPU pool that packs those ceilings across many nodes |
| A fixed evaluation before a small model is trusted on a route | Maker-checker across model families on every promotion |
| A sealed fine-tune that the live route refuses by name | A training factory |

---

## Repository layout

```
README.md                 this page
NOTICE.md                 what we cite, and what we are not
LICENSE                   all rights reserved
docs/01-departments.md    the net of departments
docs/02-tower-and-agents.md
docs/03-economics.md      cache, inference tiers, GPU placement
docs/04-honesty.md        running platform versus forward design
design/                   three commented references of the rules
```

---

## Ownership

ANVAYA is designed and operated by us. We did not buy a swarm product and put a new name on the cover. The control plane, the data catalogue, the grant, the tool door, and the department workspace are home-grown.

This repository is published so a reviewer can read the design. It is not a license to copy the platform. The production services are not in this tree.
