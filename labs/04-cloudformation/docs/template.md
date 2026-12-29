# Template structure and provenance

The three archives contain byte-identical copies of one YAML template and ten screenshots. The PDF and Word reports describe the same deployment. The Word report embeds the same ten images. The portfolio notes identify the original template as the one used in the lab. No exported stack template or change set independently confirms the exact deployed bytes.

The submission credits the deployment work but does not establish redistribution rights for the original YAML. The repository includes an independently written [portfolio reconstruction](../templates/apache-lab.yaml), original documentation and sanitized evidence excerpts. The course source, assignment text and full reports remain outside the repository.

## Parameters

| Original | Portfolio | Type and purpose |
| --- | --- | --- |
| `VpcId` | `Network` | `AWS::EC2::VPC::Id` for the existing network |
| `PublicSubnet1` | `ZoneA` | `AWS::EC2::Subnet::Id` for the first public subnet |
| `PublicSubnet2` | `ZoneB` | `AWS::EC2::Subnet::Id` for a second public subnet in a different AZ |
| `LatestAmiId` | `LinuxImage` | `AWS::SSM::Parameter::Value<AWS::EC2::Image::Id>` resolving the regional Amazon Linux 2023 x86-64 image |

The image parameter defaults to `/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64`. This public parameter can resolve to a different image over time. The template does not create the VPC, subnets or SSM parameter.

## Seven managed resources

| Original logical ID | Portfolio ID | Resource type | Dependencies and behavior |
| --- | --- | --- | --- |
| ALBSecurityGroup | EdgeIngress | `AWS::EC2::SecurityGroup` | VPC input. Allows IPv4 TCP 80 from anywhere. |
| EC2SecurityGroup | ApacheIngress | `AWS::EC2::SecurityGroup` | VPC input and ALB group reference. Allows TCP 80 from that group. |
| WebLaunchTemplate | ApacheTemplate | `AWS::EC2::LaunchTemplate` | Image parameter and instance security group. Defines `t3.small` and Apache startup. |
| WebTargetGroup | ApacheTargets | `AWS::ElasticLoadBalancingV2::TargetGroup` | VPC input. Instance targets, HTTP 80, health check `/`. |
| WebALB | Gateway | `AWS::ElasticLoadBalancingV2::LoadBalancer` | Subnet inputs and ALB security group. Internet-facing application load balancer. |
| WebListener | HttpListener | `AWS::ElasticLoadBalancingV2::Listener` | ALB and target group references. Forwards HTTP 80. |
| WebAutoScalingGroup | ApacheFleet | `AWS::AutoScaling::AutoScalingGroup` | Subnets, target group, launch template ID and latest version. Explicitly waits for the listener. |

CloudFormation infers dependencies from `Ref` and `GetAtt`. The original group also used `DependsOn: WebListener` so the target group was associated with the load balancer before registration. The reconstruction uses the equivalent listener dependency. Auto Scaling launches the instances. There are no standalone EC2 instance resources or demand-based scaling policies.

The single output, `LoadBalancerDNS`, reads the load balancer's `DNSName` attribute. It is a hostname. The template contains no fixed endpoint. CloudWatch reported the built-in ALB metric without a separate metric resource.

## Changes in the portfolio version

The [new YAML](../templates/apache-lab.yaml) retains the seven-resource design and capacity of 2 minimum, 2 desired and 4 maximum. It uses new logical IDs, explicit IPv4 and an HTTP 200 health matcher. The bootstrap stops on errors, writes a generic page before starting Apache and omits the original metadata queries. The launch template requires IMDSv2 and requests an encrypted 10 GiB gp3 root volume. These are static design changes. The historical screenshots cannot verify them.
