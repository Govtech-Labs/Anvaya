# Departments are the net

A state is not one database with many logins. It is many owners. ANVAYA treats each department as a node that keeps its own files, its own approved models, and its own workspace. The state platform is a node of a different kind. It can see the whole net. It is not a department that happens to hold everyone else's files.

## What a node owns

- The datasets it loaded. The file stays in that department's catalogue.
- The models approved for it, each with a ceiling.
- The workspace where its people work, mounted for that department alone.
- The right to ask another node for a grant, and the right to refuse one.

A dataset is not a tenant. A dev, test, or production environment is not a tenant. Adding a department later does not require a new architecture. It requires a new node on the same floor.

## How knowledge moves

The useful question is not "can we centralise everything." The useful question is "who may read this, until when, and who wrote that decision down."

1. The owner sees and uses its own datasets with no grant.
2. Another department sees a catalogue name it is allowed to ask for.
3. A request is raised. Approval happens on the control tower, not inside the asking department and not inside a prompt.
4. An active grant has an until-date. Before that date, a read is allowed. After it, or after revoke, the next read is refused.
5. The source file is not copied into the caller's lake as the price of the answer. The grant is the bridge. When the bridge is gone, the next call finds nothing it is allowed to open.

That is federated in the sense that matters to a department: the system of record stays at home. An approved consumer reads it. A bulk copy is not the design.

## What "reflect the whole" means here

Each node does not hold a replica of every other node's files. That would be a leak with extra steps.

Each node holds an inspectable image of the **rules**: who it is, what it owns, which grants are alive, which tools it may call, and which ceiling it may spend. The rules are the same rules the tower enforces. A department cannot be shown a softer policy than the one the agent is held to. People and agents stand on one floor.

## The state platform

The platform node is the operator. It can list the net, suspend a tool, and see the audit. A department caller does not get to open the platform's own tenant. Power to govern is not the same as membership in every department.

## Isolation we already insist on

- Catalogue listing for a department is its own datasets plus grants that are still alive.
- A read of someone else's rows requires that same live grant. Ownership is the other door. There is no third door.
- A workspace opens for the department that holds it. Opening a second department replaces the mount. It does not merge the two trees.
- Two departments can be approved for the same class of model and still not see each other's prompts, caches, or files.

## Why this wins a multi-department brief

The failure mode of a state AI programme is a single pile of files and a single shared bot. The department that cares about its records will refuse the pile. The department that wants the knowledge will route around the refusal.

ANVAYA gives both of them a procedure. Ask. Approve. Read until a date. Revoke in one action. The procedure is the product.
