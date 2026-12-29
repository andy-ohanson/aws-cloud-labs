# Deployment evidence and static checks

## Historical deployment

The November 15, 2026 reports describe the original stack in `us-east-1`. The evidence below is from the matching screenshots in the three archives.

| Check | Recorded observation | Evidence |
| --- | --- | --- |
| Stack creation | The stack and Auto Scaling group reached `CREATE_COMPLETE`. | [Events](../evidence/stack.png) |
| Capacity | Desired capacity 2, limits 2–4. | [Capacity](../evidence/capacity.png) |
| Instance state | Two group members were `InService` and healthy. Both matching EC2 rows showed Running and 3/3 checks passed. | [Group](../evidence/instances.png) · [Health](../evidence/group-health.png) · [EC2](../evidence/ec2.png) |
| Placement | The group listed `us-east-1d` and `us-east-1e`. Both observed instances were in `us-east-1d`. | [Configured zones](../evidence/zones.png) · [Observed placement](../evidence/ec2.png) |
| Load balancing | An active internet-facing application load balancer had two healthy targets and zero unhealthy. | [Load balancer](../evidence/alb.png) · [Target counts](../evidence/targets.png) |
| Browser checks | The same ALB hostname returned two Apache pages with distinct instance IDs matching the two group members. | [Response A](../evidence/apache-a.png) · [Response B](../evidence/apache-b.png) |
| Monitoring | The CloudWatch `RequestCount` graph showed nonzero activity. | [Graph](../evidence/requests.png) |

The original EC2 list contained a third instance. Only the two rows matching the group and target list appear in the excerpt. The two browser excerpts show identical headings because the crops exclude the instance IDs and hostnames. The comparison used the original captures. The graph does not establish an exact request total, equal traffic distribution or throughput.

Eleven cropped excerpts represent ten screenshots. The group membership screenshot supplied separate lifecycle and health crops. Cropping excluded account banners, student details, browser addresses, resource identifiers, ARNs, internal hostnames and unrelated console content. The original captures remain private.

## Local validation

On 28 December 2026, I used Python 3.12.3 on Windows, `cfn-lint` 1.64.0 and PyYAML 6.0.5. The [commands](../../../README.md#local-validation) run without AWS credentials.

| Check | Result |
| --- | --- |
| Original YAML in a temporary directory | `cfn-lint` for `us-east-1` exited 0 with no diagnostics. |
| [Portfolio template](../templates/apache-lab.yaml) | Regional lint exited 0 with no diagnostics. |
| [Offline tests](../tests/test_template.py) | 7/7 passed. Checked resource scope, ingress, subnets, listener and health settings, fleet dependencies, instance controls and bootstrap content. |
| Dependencies and [workflow](../../../.github/workflows/validate.yml) | `pip check` reported no broken requirements. Workflow YAML parsed and the validation commands matched the local checks. |

## Ubuntu continuous integration

On 28 December 2026 in Toronto (29 December UTC), [run 52436124802, job 162207533629](https://github.com/andy-ohanson/aws-cloud-labs/actions/runs/52436124802/job/162207533629) validated the independently written template at commit `cb4ed28` on a GitHub-hosted Ubuntu runner with Python 3.12.16.

| Check | CI result |
| --- | --- |
| Dependency installation | Installed `cfn-lint` 1.64.0 and PyYAML 6.0.5. `pip check` found no broken requirements. |
| Template lint | `cfn-lint` reported zero diagnostics for `us-east-1`. |
| Offline tests | 7/7 passed against `apache-lab.yaml`. |

Static checks cannot verify real subnet placement, IAM permissions, package installation, runtime encryption or service availability. The reconstruction has not been deployed. The historical evidence includes no scaling event, failover test or cleanup confirmation.
