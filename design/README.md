# Design references

Three small Python files. Each one is a rule from the fabric, written so it can be read and run.

They are not the production services. The production control plane, catalogue, and tool door stay in our operated system. These files exist so a reviewer can see the invariant without a slide:

- `policy_floor.py` — owner, live grant, or deny. The model is not consulted.
- `cache_ladder.py` — department is part of the key. Cheap tiers run first. A spent ceiling stops the climb.
- `scheduler.py` — place inside the caller's ceiling. Never borrow another department's remainder.

```bash
python3 policy_floor.py
python3 cache_ladder.py
python3 scheduler.py
```

No dependencies. Python 3.11 or newer.
