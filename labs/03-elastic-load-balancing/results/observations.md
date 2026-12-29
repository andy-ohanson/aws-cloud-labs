# Lab 3 evidence and verification

The source was one private Word document with 13 screenshots under six tasks. The load balancer creation date shown in the console was November 2, 2026 in the displayed local time. The launch template timestamp was November 3 UTC. These are resource timestamps, not a complete experiment timeline.

## Historical observations

| Task | What the capture supports | Sanitized excerpts |
| --- | --- | --- |
| 1. EC2 inventory | Two selected `t3.micro` instances were running in `us-east-1d`. One showed 3/3 checks passed and the other was initializing. An unrelated row was excluded. | [Placement and checks](../evidence/ec2-placement.png) |
| 2. Direct requests | Two different browser addresses returned distinct internal hostnames in the greeting. The images alone cannot establish the web server package or operating system. | [Direct A](../evidence/direct-a.png) · [Direct B](../evidence/direct-b.png) |
| 3. Registration | The target group used IPv4 instances on HTTP port 80. It showed no associated load balancer, two unused targets and zero healthy. Both registered IDs matched the selected EC2 rows in the originals. | [Group before association](../evidence/group-created.png) · [Registration](../evidence/registered.png) |
| 3. Health | The later group view listed the ALB and reported two healthy, zero unhealthy and zero unused. The health check path, interval and thresholds were not captured. | [Health counts](../evidence/target-health.png) |
| 3. Browser requests | Both ALB requests used the same endpoint. Each page matched a different direct response. The hostname comparison was made before redaction. | [ALB response A](../evidence/alb-a.png) · [ALB response B](../evidence/alb-b.png) |
| 3. Load balancer | An active internet-facing Application Load Balancer listed six Availability Zones in `us-east-1`. The third zone label wraps across two lines. Only one zone appeared in the target rows. | [Status](../evidence/alb-status.png) · [Zones](../evidence/alb-zones.png) |
| 4. Launch template | Default and latest versions were both 1. The details view confirms the default. Image, bootstrap, security group and metadata settings are unavailable. | [Versions](../evidence/template-versions.png) · [Details](../evidence/template-details.png) |
| 5. Auto Scaling | The group referenced the default template version. It was updating capacity with zero instances and desired capacity 2. The console footer obscured the scaling limits, so they are unverified. | [Group status](../evidence/capacity.png) |
| 6. Monitoring | CloudWatch displayed a three-hour UTC window with nonzero points for `ApplicationELB · RequestCountPerTarget`. The graph used five-minute periods and `Average`. | [Metric settings and graph](../evidence/requests.png) |

## Reading the metric

AWS specifies `Sum` as the valid statistic for `RequestCountPerTarget`. The metric itself represents an average per target. The displayed `Average` setting prevents a reliable quantitative interpretation. The screenshot also omits the target group dimension value. It cannot establish a request total, throughput or equal traffic distribution. [AWS metric definition](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-cloudwatch-metrics.html)

## Evidence handling

Fourteen PNG excerpts cover the 13 originals. The ALB detail screen supplied separate status and zone crops. I removed the account banner, browser locations, personal details, resource identifiers and unrelated content by cropping and opaque pixel removal. The exports contain no source metadata.

The four browser crops show the same greeting prefix because the addresses and hostnames were removed. A and B are comparison labels. The private originals support the hostname comparison, while the public excerpts would show only the greeting. No raw document or course instructions are included.

## Local verification

On December 29, 2026, I ran the [reviewer](../scripts/review_snapshot.py) with [synthetic data](../scripts/example.json) on Windows with Python 3.12.3. It reported two registered healthy targets, one healthy zone and a group shortfall of two. All **7/7 Lab 3 tests** and **7/7 existing Lab 4 tests** passed locally. Lab 4 regional lint returned zero diagnostics and `pip check` found no broken dependencies.

These checks used local files only. The [validation workflow](../../../.github/workflows/validate.yml) includes both test suites. The results above are from Windows. The offline review made no AWS changes.
