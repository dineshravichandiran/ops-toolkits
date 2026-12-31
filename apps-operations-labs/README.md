# Application operations labs

Two offline simulations of common application support incidents. Use Git, Bash and Python 3. No cloud account or third-party packages required. From the repository root, run `cd apps-operations-labs`.

## Git rollback and configuration drift

`bash rollout.sh`

A temporary Git repository tracks desired configuration. Two files represent deployed values. A partial rollout updates node A only. Reverting Git restores the desired value but leaves A out of sync until the baseline is reapplied. Inspect the printed temporary directory with git log -p. In a real deployment, check effective settings on all nodes, service health and affected user workflows.

## Publishing queue triage

`python3 queue_check.py`

`python3 -m unittest -v`

Seven fictional snapshots illustrate scheduled jobs, growing backlogs, possible stalls, unavailable workers, failed jobs with existing outputs and missing evidence. The example uses ten-minute observation windows and a lab-only 15-minute stall threshold. Check existing output versions before considering any retry. Counts alone cannot prove root cause.

## Scope

The labs use synthetic data and local files. They do not run Windchill, CCD or CPS, access production systems or modify any real queue.
