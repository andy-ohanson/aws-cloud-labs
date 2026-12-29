# Lab 4 — Apache behind an AWS Application Load Balancer

I deployed a two-instance Apache service with AWS CloudFormation and checked whether the load balancer could reach both servers. The stack reached **CREATE_COMPLETE**, the target group reported **2 healthy targets**, and browser responses identified two different backends. The deployment also exposed a placement issue. Both instances appeared in the same Availability Zone (AZ) despite the group spanning two subnets.

[Stack events](evidence/stack.png) · [Target health](evidence/targets.png) · [Placement](evidence/group-health.png) · [Verification record](results/verification.md)

## My contribution

I used a YAML template to provision the web tier, checked the Auto Scaling group and compared the browser responses against the registered targets. I also inspected the CloudWatch request graph. The course supplied the lab scenario. The [portfolio template](templates/apache-lab.yaml) is a later reconstruction with security improvements and offline tests. The original course template and reports stay private. [Source and scope](docs/template.md)

## Historical architecture

```mermaid
flowchart TD
    Client["Browser"] -->|"HTTP 80"| ALB["Internet-facing Application Load Balancer"]
    ALB --> Listener["HTTP listener"]
    Listener -->|"Forward"| TG["Instance target group"]
    TG -->|"HTTP 80 · health check /"| A["Apache on EC2 A · us-east-1d"]
    TG -->|"HTTP 80 · health check /"| B["Apache on EC2 B · us-east-1d"]
    LT["Launch template · AL2023 · t3.small"] --> ASG["Auto Scaling group · min 2 · desired 2 · max 4"]
    ASG -.->|"Launch and maintain"| A
    ASG -.->|"Launch and maintain"| B
    ASG -.->|"Register targets"| TG
    Net["Existing VPC · public subnets in us-east-1d and us-east-1e"] -.-> ALB
    Net -.-> ASG
    ALB -.->|"RequestCount"| CW["CloudWatch"]
```

Solid connections show the traffic path and the launch template input. Dashed connections show placement, management and monitoring. The diagram shows the observed instance locations. The second subnet was configured, but the captures do not show an instance there.

## Implementation

1. **Network boundary.** The stack used an existing virtual private cloud (VPC) and two public subnets. One security group accepted public HTTP. The other limited instance ingress to HTTP from the load balancer group.
2. **Server startup.** The launch template selected Amazon Linux 2023 through Systems Manager (SSM). User data installed Apache and generated a page identifying each server.
3. **Traffic and health.** The listener forwarded requests to an instance target group. The group checked `/` on port 80. Auto Scaling used Elastic Load Balancing health checks with a 300-second grace period.
4. **Verification.** I checked stack events, instance state, target health, browser responses and CloudWatch. The evidence supports a working service at the time of capture. It does not establish failover or scaling under load.

## Portfolio template validation

The independent template passed **7/7 offline tests** on Windows and on [Ubuntu in GitHub Actions](https://github.com/andy-ohanson/aws-cloud-labs/actions/runs/52436124802/job/162207533629). On both platforms, `cfn-lint` reported zero diagnostics for `us-east-1` and `pip check` found no broken dependencies.

The tests check resource dependencies, security group rules, required IMDSv2 tokens and encrypted root storage in the YAML. The reconstruction has never been deployed. The historical evidence leaves cross-zone distribution, scaling events, failover and cleanup unverified.

## Review and reproduce

- [Resource map, parameters and dependencies](docs/template.md)
- [Deployment, troubleshooting and cleanup guide](docs/operations.md)
- [Security review and production limitations](docs/security.md)
- [Historical evidence and validation results](results/verification.md)
- [Offline validation commands](../../README.md#local-validation)

The new template still uses public HTTP for an isolated demonstration. It requires an approved AWS environment for any deployment. The local checks do not create resources.
