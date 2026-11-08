# AWS Cloud Ops Toolkit

A collection of production-grade automation scripts and utilities designed for cloud hygiene, SRE observability, and AWS infrastructure management.

## Utilities Included

### 1. EBS Orphaned Volume Scanner (`scripts/scan_orphaned_ebs_volumes.py`)
Scans specified AWS regions for unattached (`available`) EBS volumes to prevent silent storage cost accumulation.

#### Prerequisites
* Python 3.x
* `boto3` library (`pip install boto3`)
* AWS credentials configured via standard environment variables or `~/.aws/credentials`.

#### Usage
```bash
python scripts/scan_orphaned_ebs_volumes.py
