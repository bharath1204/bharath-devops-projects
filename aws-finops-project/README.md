# AWS Cloud FinOps & Cost Optimization Automation

## Project Overview

This project is a Python-based AWS FinOps automation tool that provides visibility into AWS service costs and identifies cloud storage resources that may need cost optimization.

It uses **Python, Boto3, and AWS Cost Explorer APIs** to analyze AWS spending and inventory EC2 and EBS resources.

The goal is to understand AWS cloud costs, identify potential areas of unnecessary spending, and generate reports that support better cloud cost management.

## Project Objectives

- Analyze AWS service costs over the last 90 days.
- Group cloud spending by AWS service and month.
- Export cost information into CSV reports.
- Inventory EC2 instances and EBS volumes.
- Identify EBS volumes attached to stopped EC2 instances.
- Detect unattached EBS volumes.
- Estimate monthly gp3 EBS storage costs.
- Provide recommendations for reviewing potentially underutilized resources.

## Technologies Used

- **AWS:** EC2, EBS, Cost Explorer
- **Python:** Automation and reporting
- **Boto3:** AWS SDK for Python
- **AWS CLI:** AWS authentication and configuration
- **CSV:** Report generation
- **Git & GitHub:** Version control

## Project Structure

```text
aws-finops-project/
│
├── scripts/
│   ├── cost_analysis.py
│   └── resource_inventory.py
│
├── reports/
│   ├── cost_report.csv
│   └── resource_report.csv
│
├── .gitignore
└── README.md
```

Generated CSV reports are excluded from Git tracking to avoid committing generated data.

## Features

### 1. AWS Cost Analysis

The `cost_analysis.py` script:

- Connects to AWS Cost Explorer using Boto3.
- Retrieves the last 90 days of AWS cost data.
- Groups costs by AWS service and month.
- Uses Unblended Cost as the cost metric.
- Handles paginated API responses.
- Generates a CSV report.
- Displays services sorted by total cost.

**Generated report:** `reports/cost_report.csv`

### 2. AWS Resource Inventory

The `resource_inventory.py` script:

- Retrieves EC2 instance information.
- Identifies instance names and running states.
- Retrieves EBS volume information.
- Identifies volumes attached to stopped EC2 instances.
- Detects unattached EBS volumes.
- Calculates estimated monthly gp3 storage costs.
- Generates a resource inventory CSV report.

**Generated report:** `reports/resource_report.csv`

### 3. Cost Optimization Analysis

The project highlights resources that may require review, including:

- EBS volumes attached to stopped EC2 instances.
- Unattached EBS volumes.

Stopped EC2 instances generally do not incur instance compute charges, but their attached EBS volumes can continue generating storage charges.

The project provides recommendations for investigation. It does not automatically delete resources or modify AWS infrastructure.

## Architecture

```text
                 AWS Account
                      |
          +-----------+-----------+
          |                       |
     AWS Cost Explorer         AWS EC2 / EBS
          |                       |
          +-----------+-----------+
                      |
                  Boto3 SDK
                      |
              Python Automation
                      |
          +-----------+-----------+
          |                       |
     Cost Analysis          Resource Inventory
          |                       |
          +-----------+-----------+
                      |
                 CSV Reports
                      |
             Cost & Resource Review
```

## Prerequisites

Before running this project, ensure you have:

- An AWS account.
- AWS CLI installed and configured.
- Python 3 installed.
- Boto3 installed.
- Appropriate read permissions for Cost Explorer, EC2, and EBS.

Install Boto3:

```bash
pip install boto3
```

Verify AWS CLI configuration:

```bash
aws configure list
```

Verify your AWS identity:

```bash
aws sts get-caller-identity
```

## Required AWS Permissions

The IAM identity running the scripts needs permissions for:

- `ce:GetCostAndUsage`
- `ec2:DescribeInstances`
- `ec2:DescribeVolumes`

AWS Cost Explorer access must also be enabled for the account.

Use least-privilege read-only permissions wherever possible.

## How to Run

Clone the repository:

```bash
git clone https://github.com/bharath1204/bharath-devops-projects.git
```

Navigate to the project:

```bash
cd bharath-devops-projects/aws-finops-project
```

Install the dependency:

```bash
pip install boto3
```

Run cost analysis:

```bash
python3 scripts/cost_analysis.py
```

Run resource inventory:

```bash
python3 scripts/resource_inventory.py
```

Generated reports will be available inside the `reports/` directory.

## Sample Results

During testing, the resource inventory identified four stopped EC2 instances with four attached gp3 EBS volumes.

| Metric | Result |
|---|---:|
| EC2 instances found | 4 |
| Stopped EC2 instances | 4 |
| Total EBS storage | 66 GiB |
| Storage attached to stopped instances | 66 GiB |
| Unattached storage | 0 GiB |
| Estimated monthly gp3 storage cost | $5.28 |

The estimate uses an assumed gp3 storage rate of $0.08 per GiB-month for the configured AWS region (`us-east-1`).

**Note:** This is an estimate based on provisioned storage and a full month of usage, not an exact AWS invoice amount or guaranteed savings. Actual charges can vary based on billing duration, region, and other applicable charges.

## Security and Safety

- AWS credentials are not hardcoded in the scripts.
- Credentials are obtained through the configured AWS credential chain.
- Sensitive files and environment configuration are excluded using `.gitignore`.
- Generated CSV reports are excluded from version control.
- The scripts perform read-only AWS operations.
- No AWS resources are automatically stopped, modified, or deleted.

## Future Enhancements

- AWS Budgets integration.
- SNS notifications for budget alerts.
- Cost anomaly detection.
- Additional resource utilization analysis.
- Cost optimization recommendations.
- Dashboard for AWS cost visibility.

## Learning Outcomes

Through this project, I gained practical experience with:

- AWS Cost Explorer APIs.
- AWS EC2 and EBS resource inventory.
- Python automation using Boto3.
- AWS IAM permissions and access control.
- CSV report generation.
- Cloud cost analysis and FinOps fundamentals.
- Git-based project management.

## Author

**Bharathraj P**

GitHub: https://github.com/bharath1204
