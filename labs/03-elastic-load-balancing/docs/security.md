# Security review

The historical captures show an internet-facing ALB, HTTP port 80 targets and direct browser access to both servers. The direct path could bypass controls on the load balancer. The screenshots do not show the ingress rules, allowed source ranges, identity policies, instance metadata settings or certificate configuration.

## Proposed controls

- **Restrict ingress.** Place instances in private subnets without public addresses. Allow the application and health check ports on the instance security group only from the ALB security group. Limit ALB egress to the target group ports and destination security group. Avoid public SSH. [ALB security groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-update-security-groups.html)
- **Use HTTPS.** Terminate TLS on an HTTPS listener on port 443 with a certificate matching the service name. Redirect HTTP to HTTPS if port 80 is needed. Use HTTPS to the targets when the threat model requires encryption on that leg. [HTTPS listeners](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/create-https-listener.html)
- **Apply least privilege.** Separate read-only inspection permissions from deployment permissions. Scope deployment actions to the lab resources where supported. Limit role passing to the intended role and service. Omit an instance profile unless the application needs AWS APIs. Keep credentials out of launch data and web content.
- **Require IMDSv2.** Set `HttpTokens` to `required` in the launch template. Use a hop limit of 1 for a plain host and test compatibility before rollout. Disable the metadata endpoint if nothing depends on it. [EC2 metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html)
- **Minimize disclosure.** Use a generic readiness page instead of exposing internal hostnames. Keep backend attribution in restricted logs. Review log access and retention before enabling collection.

These are design recommendations. The [historical record](../results/observations.md) does not establish their implementation or effectiveness.
