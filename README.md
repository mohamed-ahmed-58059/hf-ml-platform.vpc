# hf-ml-platform.vpc

![CI](https://github.com/mohamed-ahmed-58059/hf-ml-platform.vpc/actions/workflows/ci.yml/badge.svg)

VPC infrastructure for the HuggingFace ML Inference Platform, built with AWS CDK (Python). This is one component of a larger production-style ML platform designed to serve open-source HuggingFace models through a secure REST API on AWS.

## Architecture

```
                          Internet
                             │
                        ┌────┴────┐
                        │   IGW   │
                        └────┬────┘
                             │
              ┌──────────────┴──────────────┐
              │       VPC 10.0.0.0/16       │
              │                             │
              │   us-east-1a   us-east-1b   │
              │  ┌──────────┐ ┌──────────┐  │
              │  │  Public  │ │  Public  │  │
              │  │10.0.0/24 │ │10.0.1/24 │  │
              │  │  (ALB)   │ │  (ALB)   │  │
              │  └────┬─────┘ └──────────┘  │
              │       │ NAT GW              │
              │  ┌────┴─────┐ ┌──────────┐  │
              │  │  Private │ │  Private │  │
              │  │10.0.2/24 │ │10.0.3/24 │  │
              │  │  (ECS)   │ │  (ECS)   │  │
              │  └──────────┘ └──────────┘  │
              └─────────────────────────────┘
```

**Resources created:**
- 1 VPC (`10.0.0.0/16`)
- 2 public subnets across 2 AZs — for the Application Load Balancer
- 2 private subnets across 2 AZs — for ECS Fargate services
- 1 Internet Gateway — internet access for public subnets
- 1 NAT Gateway + Elastic IP — outbound-only internet access for private subnets
- 4 route tables — one per subnet with appropriate routing rules

## Prerequisites

- [AWS CLI](https://aws.amazon.com/cli/) configured with SSO
- [AWS CDK CLI](https://docs.aws.amazon.com/cdk/latest/guide/getting_started.html) (`npm install -g aws-cdk`)
- [Node.js](https://nodejs.org/) 22+
- [Python](https://www.python.org/) 3.12+
- [uv](https://github.com/astral-sh/uv)

## Deployment

```bash
uv pip install -r requirements.txt
cdk deploy --context branch=<branch-name> --profile <profile>
```

Or trigger the **Deploy** workflow manually from GitHub Actions. Authentication uses GitHub OIDC — no long-lived AWS credentials are stored.

## Teardown

```bash
cdk destroy --force --profile <profile>
```

Or trigger the **Destroy** workflow manually from GitHub Actions.

## CI/CD

| Workflow | Trigger | What it does |
|---|---|---|
| `ci.yml` | Every push and PR | Linting (ruff), unit tests, `cdk synth` validation |
| `deploy.yml` | Manual | Deploys VPC stack to AWS |
| `destroy.yml` | Manual | Destroys VPC stack from AWS |
