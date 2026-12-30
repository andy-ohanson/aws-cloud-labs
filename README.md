# AWS cloud labs

[![CloudFormation static checks](https://github.com/andy-ohanson/aws-cloud-labs/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/andy-ohanson/aws-cloud-labs/actions/workflows/validate.yml)

I use AWS console evidence and infrastructure as code to investigate how web applications handle traffic. These case studies connect resource configuration with deployment evidence and explain the security trade-offs behind each design.

## Project index

| Project | Skills | Verified outcome |
| --- | --- | --- |
| [Lab 1 — EC2 and Django](labs/01-ec2-django/README.md) | EC2, Elastic IP, SSH, Django | The Movies page and admin login form loaded through the Elastic IP on port 8000. |
| [Lab 2 — S3 static website](labs/02-s3-static-website/README.md) | S3 uploads, bucket policies, static hosting, CORS | S3 reported 14 successful uploads. The website loaded and one capture showed a bucket access error. |
| [Lab 3 — Elastic Load Balancing](labs/03-elastic-load-balancing/README.md) | EC2, target health, launch templates, Auto Scaling, CloudWatch | Both targets were healthy in one zone. The Auto Scaling group showed zero instances while updating toward a desired capacity of two. [Evidence](labs/03-elastic-load-balancing/results/observations.md) |
| [Lab 4 — CloudFormation and Apache](labs/04-cloudformation/README.md) | CloudFormation, EC2 Auto Scaling, Application Load Balancer, CloudWatch, security groups | The stack reached `CREATE_COMPLETE` and both targets were healthy. The two instances appeared in one zone despite a two-zone configuration. [Evidence](labs/04-cloudformation/results/verification.md) |

## Local validation

Use Python 3.12 in a virtual environment from the repository root. The offline checks run in PowerShell or Bash without AWS credentials or infrastructure changes.

### Lab 3 — Review a synthetic snapshot

The standard-library script compares target health and placement with group capacity. The inputs are synthetic.

```sh
python labs/03-elastic-load-balancing/scripts/review_snapshot.py labs/03-elastic-load-balancing/scripts/example.json
python -m unittest discover -s labs/03-elastic-load-balancing/tests -v
```

### Lab 4 — Check the CloudFormation template

Install the validation tools from PyPI and inspect the local template.

```sh
python -m pip install -r requirements-dev.txt
python -m pip check
cfn-lint -r us-east-1 -t labs/04-cloudformation/templates/apache-lab.yaml
python -m unittest discover -s labs/04-cloudformation/tests -v
```

The independently written portfolio template passed **7/7 offline tests** locally on Windows and on [Ubuntu in GitHub Actions](https://github.com/andy-ohanson/aws-cloud-labs/actions/runs/52436124802/job/162207533629). Both checks reported zero `cfn-lint` diagnostics and no broken dependencies.

The [validation workflow](.github/workflows/validate.yml) runs both offline suites, checks dependencies and lints the Lab 4 template on pushes and pull requests. The [verification record](labs/04-cloudformation/results/verification.md) separates these checks from the historical AWS deployment.
