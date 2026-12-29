# Deployment and troubleshooting guide

This is a procedure for a future authorized sandbox. No AWS operation was run during portfolio preparation. EC2, storage, public IPv4 addresses, load balancing and traffic can incur charges. Review the cost and cleanup plan before creating a stack.

## Prepare the inputs

1. Select an approved account and region. The original lab used `us-east-1`. Use an existing VPC with two public subnets in distinct Availability Zones. Confirm that both subnets belong to the VPC, have free addresses and route internet traffic to an internet gateway.
2. Check that instances can reach the package repositories during boot. The template relies on subnet-level public IPv4 assignment for this design. Check DNS, network ACLs and outbound connectivity.
3. Confirm that the selected Amazon Linux 2023 image supports the x86-64 instance type and the `/dev/xvda` root mapping. Check the image's snapshot size against the requested 10 GiB volume. Review the [parameter map](template.md) and [permissions](security.md).
4. Run the [offline checks](../../../README.md#local-validation) from the repository root. Use a fresh sandbox stack name. The new logical IDs could cause replacements if used to update an existing stack.

## Deploy and verify

1. In the CloudFormation console, create a new stack with [the portfolio YAML](../templates/apache-lab.yaml). Set `Network`, `ZoneA` and `ZoneB` from the approved environment. Review the `LinuxImage` parameter and the resolved image.
2. Review the seven resources, HTTP exposure and estimated costs. Submit only with approval. Monitor stack events for `CREATE_COMPLETE` and inspect any failure reason before retrying.
3. Check the Auto Scaling group for two `InService` instances. Compare their actual zones with the configured subnets. Check the target group for two healthy targets and HTTP 200 on `/`.
4. Read `LoadBalancerDNS` from Outputs. In a browser, use HTTP with the returned hostname and check for **Apache is ready**. The portfolio page is identical on each server. Use target health and controlled diagnostics to assess individual targets.
5. In CloudWatch, select `AWS/ApplicationELB` and the specific load balancer's `RequestCount`. Use the Sum statistic and record the period and time window. Compare the graph with the test window. [Metric definitions](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-cloudwatch-metrics.html)

## Troubleshooting

| Symptom | Check |
| --- | --- |
| Stack creation fails | Start with the first failed event. Check permissions, regional image resolution, subnet compatibility and quotas. |
| Targets remain unhealthy | Check target reason codes, HTTP port 80, the root path, security group references and Apache startup. Review cloud-init output through an approved diagnostic channel. |
| Instances stay in one zone | Review Auto Scaling activity, available capacity and subnet settings. Compare instance zones after stabilization. The original evidence does not establish a cause. |
| No metric activity | Confirm the selected load balancer, UTC window, statistic and period. Allow for reporting delay. |

## Cleanup

After saving sanitized evidence, verify the account, region and exact stack name. Delete only the authorized lab stack in CloudFormation. Monitor deletion events and confirm the group, instances, volumes, load balancer, target group and security groups are gone. Check any `DELETE_FAILED` reason before retrying. Preserve shared network resources and unrelated instances. The historical reports contain no deletion confirmation.
