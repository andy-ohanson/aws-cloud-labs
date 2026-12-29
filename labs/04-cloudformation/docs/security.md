# Security review

## Historical exposure

The original ALB accepted IPv4 HTTP from `0.0.0.0/0`. Instance ingress allowed TCP 80 only from the ALB security group. Neither group defined SSH ingress. Both omitted explicit egress rules, so the design relied on default outbound access. The screenshots do not establish effective network ACLs or live security group changes. [ALB security groups](https://docs.aws.amazon.com/elasticloadbalancing/latest/application/load-balancer-update-security-groups.html)

The listener and target group used plain HTTP. The public page exposed an instance ID and internal hostname. The bootstrap requested an IMDSv2 token at runtime, but the launch template did not require token use. The original YAML did not specify EBS encryption. Account or image defaults could have supplied controls that the report does not establish.

## Portfolio controls

The [reconstruction](../templates/apache-lab.yaml) omits server identifiers from the page. It requires IMDSv2 with a hop limit of one and specifies encrypted root storage with deletion on termination. The [tests](../tests/test_template.py) check those settings and the two ingress rules. These are configuration checks. The live metadata and storage settings remain unverified. [EC2 metadata options](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/configuring-instance-metadata-options.html) · [EBS options](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-ec2-launchtemplate-ebs.html)

## Permissions

Neither template creates IAM roles or policies, supplies an instance profile or embeds credentials. The deployment identity still needs permission to manage the stack and its EC2, load balancing and Auto Scaling resources, read the SSM image parameter and use required service-linked roles. The actual historical permissions are unknown.

For a future deployment, scope a dedicated CloudFormation service role to the required resources and actions. Restrict which identities can pass or use that role. Check any encryption key permissions before launch. The offline workflow uses read-only repository contents and needs no AWS secrets. [CloudFormation service roles](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-iam-servicerole.html)

## Production changes to evaluate

- Terminate HTTPS with a validated certificate and redirect HTTP. Evaluate encryption between the load balancer and backends separately.
- Move the instances to private subnets and plan controlled outbound access for package installation. Restrict egress and review logging and retention.
- Pin an approved image version and test bootstrap failures. A successful stack event alone does not establish application readiness.
- Validate distribution across zones and exercise recovery under controlled conditions. Capacity limits alone do not implement demand-based scaling.

These changes are proposals. The historical deployment and local tests do not demonstrate them.
