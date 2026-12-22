# What already runs

This page is the one a reviewer should trust when a slide is smoother than the system.

ANVAYA is a platform we designed and we operate. The rows below are the contract between this repository and that platform. The left column is in the system now. The right column is the design we will build on that floor, and we do not describe it as already done.

## Running now

- **Department is the tenant.** The state platform, Health, Police, Revenue, Agriculture, and Education are real tenants. A dataset is not a tenant. Dev, test, and production are environments, not tenants.
- **The catalogue is per caller.** A department sees its own datasets, plus datasets another department has granted and that grant has not expired. The platform sees the net. A department does not open the platform tenant.
- **The grant is the bridge.** The owner needs no grant. Anyone else needs an active grant with an until-date. Revoke or expiry stops the next read. Approval sits on the control tower.
- **The tool door is real.** An agent can list datasets the caller may see, and can read rows of one dataset. The door applies the same grant rule. A revoked tool is written as revoked and is not called. A broken argument is rejected and is not stored as a successful call. A network failure is stored as a failure, not as a deny and not as a success.
- **Workspaces follow the grant.** The sandbox opens for the department that holds it. The files sit under that department's prefix. Switching department switches the tree. It does not merge them.
- **Models are approved with a ceiling.** The ceiling is a GPU share and a CPU share recorded on the approval. It is a limit we govern. It is not yet a live meter of a cloud bill.
- **Evaluation is a gate we can show.** A fixed set of questions runs against an approved small model. A sealed fine-tune job is refused by the live inference route until it is released.
- **The audit exists.** Tool calls carry an outcome. Grants carry a life cycle. An operator can see the difference between allowed, refused, revoked, and failed.

## Design, not yet the fleet

- Multi-level caches keyed by department and policy version, torn down when the grant dies.
- A router that tries memory, then retrieval, then the small model, then the large model, and writes the tier it used.
- A GPU pool that packs jobs inside ceilings across more than one machine, releases idle slices, and refuses to borrow another department's remainder.
- Agent memory that suppresses a repeat of a denied proposal, still unable to mint a grant.
- Automatic demotion of a sick model route, and a maker-checker across model families before promotion.
- A health loop that halts a bad release without waiting for a person to notice a chart.

These are the same rules as the running floor, drawn at fleet size. They are not a second product.

## What we will not say

- That every department already has a self-rewriting agent in production.
- That GPU placement is already a live multi-node scheduler.
- That a quota bar is a live infrastructure meter.
- That this repository is Indra's Net, or a fork of it, or endorsed by its authors.
- That a department's files have been poured into one lake.

## Why the split is the bid

A home-grown platform is credible when the floor is already standing and the next storeys use the same joints. The floor is the department, the grant, the tool door, the ceiling, and the audit. The next storeys are cache, tiered inference, placement, and healing. We own both the floor and the drawings.
