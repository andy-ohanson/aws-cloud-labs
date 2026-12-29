# Operational checks

The following steps describe a future review in an authorized environment. The [historical observations](../results/observations.md) cover only the recorded snapshots.

1. **Confirm server identity.** Check the instance image, installed Apache package and service state. Compare the listener port with the target port. Record a readiness response without exposing a hostname.
2. **Investigate unused targets.** Check that a listener rule forwards to the intended group and that each target's zone is enabled. For unhealthy targets, compare the reason code with the configured path, expected response, security groups and service logs.
3. **Check placement.** Compare enabled zones with the zones of healthy targets. Select group subnets in distinct zones and verify actual placement after convergence. A two-target health count alone cannot demonstrate resilience.
4. **Reconcile capacity.** Inspect group activity, instance membership, lifecycle state, template version and target group attachment. A desired count of two during an update does not establish successful launches. Record a scaling event only with before and after counts and activity history.
5. **Review traffic.** Select the correct target group dimension and `Sum` for `RequestCountPerTarget`. Compare with `RequestCount`, healthy host counts and access logs over the same period. Use per-backend evidence to assess distribution.
6. **Plan resilience checks.** In an isolated environment, define the expected response and recovery window before testing a target failure. Record errors and remaining healthy targets. A target failure alone does not establish zone failover.
7. **Confirm cleanup.** With separate authorization, inventory lab-owned resources and dependencies before teardown. Check for remaining instances, load balancers, target groups, templates, storage and logs. Preserve shared resources. Record final state and check billing for residual charges.

No scaling, failover or cleanup outcome is available for this lab. The [offline reviewer](../scripts/review_snapshot.py) only summarizes supplied data.
