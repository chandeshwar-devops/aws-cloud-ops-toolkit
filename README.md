# AWS & Kubernetes Cloud Ops Toolkit

A collection of production-grade automation scripts, SRE observability configurations, and infrastructure hygiene utilities designed for AWS and Kubernetes environments.

## Repository Layout

```text
aws-cloud-ops-toolkit/
├── alerts/
│   └── k8s_container_alerts.yaml
├── scripts/
│   └── scan_orphaned_ebs_volumes.py
└── README.md
```

---

## Modules Included

### 1. EBS Orphaned Volume Scanner
**File:** `scripts/scan_orphaned_ebs_volumes.py`  
**Focus:** AWS Cost Optimization & Storage Hygiene

A Python/Boto3 read-only utility that scans targeted AWS regions for unattached (`available`) EBS storage volumes to prevent silent cost accumulation across AWS accounts.

#### Features
* Read-only scanning (`ec2:DescribeVolumes`) with zero risk of accidental resource deletion.
* Safe reporting of volume ID, storage size (GB), volume type, creation timestamp, and resource tags.
* Structured error handling for AWS API throttling and permission issues via `botocore`.

#### Prerequisites
* Python 3.x
* `boto3` library (`pip install boto3`)
* AWS IAM credentials configured via standard environment variables, IAM roles, or `~/.aws/credentials`.

#### Usage
```bash
python scripts/scan_orphaned_ebs_volumes.py
```

---

### 2. Kubernetes Container Saturation, CPU Throttling & OOMKilled Alerts
**File:** `alerts/k8s_container_alerts.yaml`  
**Focus:** SRE Observability & Production Workload Reliability  

A production-grade `PrometheusRule` Custom Resource Definition (CRD) that monitors container cgroup memory limits, detects Linux kernel OOM terminations, and flags aggressive CFS CPU throttling behind p99 latency spikes.

#### Features
- **Proactive Memory Alert:** Triggers a `warning` alert when `container_memory_working_set_bytes` exceeds 85% of the configured container spec memory limit for 5 consecutive minutes.
- **Reactive OOMKilled Alert:** Triggers a `critical` alert immediately upon pod restart driven by an `OOMKilled` (Exit Code 137) state.
- **CPU CFS Throttling Alert:** Triggers a `warning` alert when `container_cpu_cfs_throttled_periods_total` exceeds 25% of total CFS periods over a 5-minute window.

#### Deployment
```bash
kubectl apply -f alerts/k8s_container_alerts.yaml
---

## Author & Maintainer
**Chandeshwar**  
*Senior Infrastructure & Platform Reliability Engineer*  
Specializing in AWS, EKS Administration, Linux Systems Engineering, and CI/CD Automation.
