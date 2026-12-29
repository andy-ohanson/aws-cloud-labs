# AWS cloud labs

[![CloudFormation static checks](https://github.com/andy-ohanson/aws-cloud-labs/actions/workflows/validate.yml/badge.svg?branch=main)](https://github.com/andy-ohanson/aws-cloud-labs/actions/workflows/validate.yml)

I use infrastructure as code to build and inspect AWS systems. These case studies connect resource configuration with deployment evidence and explain the security trade-offs behind each design.

## Project index

| Project | Skills | Verified outcome |
| --- | --- | --- |
| [Lab 4 — CloudFormation and Apache](labs/04-cloudformation/README.md) | CloudFormation, EC2 Auto Scaling, Application Load Balancer, CloudWatch, security groups | The stack reached `CREATE_COMPLETE` and both targets were healthy. The two instances appeared in one zone despite a two-zone configuration. [Evidence](labs/04-cloudformation/results/verification.md) |

## Local validation

Use Python 3.12 in a virtual environment from the repository root. The commands work in PowerShell or Bash. They install validation tools from PyPI and inspect local files without AWS credentials or infrastructure changes.

```sh
python -m pip install -r requirements-dev.txt
python -m pip check
cfn-lint -r us-east-1 -t labs/04-cloudformation/templates/apache-lab.yaml
python -m unittest discover -s labs/04-cloudformation/tests -v
```

The independently written portfolio template passed **7/7 offline tests** locally on Windows and on [Ubuntu in GitHub Actions](https://github.com/andy-ohanson/aws-cloud-labs/actions/runs/52436124802/job/162207533629). Both checks reported zero `cfn-lint` diagnostics and no broken dependencies.

The [workflow](.github/workflows/validate.yml) runs on pushes and pull requests. The [verification record](labs/04-cloudformation/results/verification.md) separates these checks from the historical AWS deployment.
