# Lab 3 — Elastic Load Balancing for web applications

I used an AWS Application Load Balancer (ALB) to serve a web page from two Amazon EC2 instances. The target group went from **two unused targets to two healthy targets**. Requests to the same ALB address returned two different backend hostnames. Both instances were in **one Availability Zone**, leaving the service exposed to a zonal outage.

[Target health](evidence/target-health.png) · [EC2 placement](evidence/ec2-placement.png) · [Evidence and limitations](results/observations.md) · [Security review](docs/security.md)

## Implementation

The course supplied the scenario. I compared direct browser responses with responses through the ALB, checked target registration and reviewed the launch template, Auto Scaling capacity and CloudWatch graph. The [offline reviewer](scripts/review_snapshot.py) is a later portfolio addition.

1. **Identify the backends.** Both selected `t3.micro` instances were running in `us-east-1d`. One was still initializing its EC2 status checks. Each direct browser request returned a greeting with a different internal hostname.
2. **Associate the target group.** The group registered two instances on HTTP port 80. Before association, both were unused. The later [health summary](evidence/target-health.png) showed two healthy, zero unhealthy and zero unused.
3. **Check the response path.** The [internet-facing ALB](evidence/alb-status.png) was active. Two browser captures used its same address. Each greeting matched one of the direct responses. The captures support routing to both servers, with no measurement of the traffic split.
4. **Inspect capacity separately.** The [launch template](evidence/template-versions.png) listed version 1 as default and latest. The [Auto Scaling group](evidence/capacity.png) referenced the default version and showed `Updating capacity`, desired 2 and observed 0. The evidence does not tie the original targets to the group.
5. **Review traffic.** The [CloudWatch graph](evidence/requests.png) shows activity for `RequestCountPerTarget`. Its statistic selection limits interpretation. See the [metric review](results/observations.md#reading-the-metric).

## Observed architecture

```mermaid
flowchart LR
    Browser["Browser"] -->|HTTP| ALB["Internet-facing ALB<br/>Six enabled zones"]
    ALB -->|HTTP port 80| TG["Instance target group<br/>2 healthy after association"]
    subgraph Zone["Observed placement in us-east-1d"]
        A["EC2 A · t3.micro"]
        B["EC2 B · t3.micro"]
    end
    TG --> A
    TG --> B
    ALB -.-> CW["CloudWatch<br/>RequestCountPerTarget"]
    LT["Launch template<br/>Default version 1"] -.-> ASG["Auto Scaling group<br/>Desired 2 · observed 0"]
```

Solid arrows show the request path. Dashed arrows show monitoring and template configuration. The ALB listed six zones, but the two registered instances shared one. The separate group in the diagram reflects the absence of confirmed membership.

## Reproduce the offline review

Run these commands from the repository root in PowerShell or Bash with Python 3.12. The reviewer uses only the standard library. It reads local JSON and makes no network calls.

```sh
python labs/03-elastic-load-balancing/scripts/review_snapshot.py labs/03-elastic-load-balancing/scripts/example.json
python -m unittest discover -s labs/03-elastic-load-balancing/tests -v
```

The [synthetic input](scripts/example.json) uses aliases and combines the observed counts for practice. It is neither an AWS export nor a record of simultaneous events. The report counts target states, lists zones with healthy targets and compares observed group size with desired capacity. Two healthy targets in one zone can coexist with a group shortfall of two.

The [tests](tests/test_review_snapshot.py) also cover multiple zones, unused and unhealthy targets, empty registration, duplicate aliases, invalid capacity and missing placement. These checks cannot verify live service availability.

## Limits

The browser captures establish a working web response. The supplied material identifies Apache as the intended server, but there is no installation log, service status or server header to confirm the software or version. There is no evidence of failover, a scaling event, completed group provisioning or cleanup. [Operational checks](docs/operations.md)
