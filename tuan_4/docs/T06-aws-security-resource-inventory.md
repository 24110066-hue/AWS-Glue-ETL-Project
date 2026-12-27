# WEEK 4 – T06: AWS SECURITY, MONITORING AND RESOURCE INVENTORY

**Student:** Tran Nguyen Tan Tien  
**Student ID:** 24110061  
**Project:** ETL Pipeline with AWS Glue (PySpark)  
**AWS Region:** us-east-1  
**AWS Account:** 895744494442  
**Date:** December 27, 2026

---

## 1. Objectives

The objectives of this task are:

- Verify IAM permissions and AWS Glue job security configurations.
- Inspect AWS Glue crawler configurations and execution status.
- Validate Amazon S3 security settings, encryption and public access restrictions.
- Verify resource tags across AWS services.
- Inspect AWS Glue Data Catalog databases and tables.
- Review Amazon Athena and CloudWatch monitoring configurations.
- Inventory AWS resources and S3 objects used by the ETL pipeline.

## 2. IAM and AWS Glue Job Security

The project uses the existing IAM role `LabRole`.

**IAM Role ARN:**
`arn:aws:iam::895744494442:role/LabRole`

Both Glue jobs were inspected:

| Configuration | Baseline Job | Optimized Job |
|---|---|---|
| Job name | retail-csv-to-parquet | retail-csv-to-parquet-optimized |
| IAM Role | LabRole | LabRole |
| Glue Version | 5.0 | 5.0 |
| Worker Type | G.1X | G.1X |
| Number of Workers | 2 | 2 |
| Max Concurrent Runs | 1 | 1 |
| Timeout | 15 minutes | 15 minutes |
| Max Retries | 0 | 0 |

Both jobs use the same IAM execution role and resource limits.

## 3. AWS Glue Crawler Security

Two crawlers were inspected:

| Crawler | IAM Role | Database | State |
|---|---|---|---|
| retail-raw-crawler | LabRole | retail_etl_db | READY |
| retail-curated-crawler | LabRole | retail_etl_db | READY |

S3 targets:

- Raw crawler: `s3://aws-glue-etl-24110066-24110061/raw/sales/`
- Curated crawler: `s3://aws-glue-etl-24110066-24110061/curated/sales/`

Both crawlers reported their latest crawl status as `SUCCEEDED`.

## 4. Amazon S3 Security Validation

The project S3 bucket is:

`aws-glue-etl-24110066-24110061`

### 4.1 Bucket Location

The bucket location constraint returned `null`, indicating that the bucket is located in the default AWS region, US East (N. Virginia), us-east-1.

### 4.2 Block Public Access

All four S3 Block Public Access settings are enabled:

- BlockPublicAcls: true
- IgnorePublicAcls: true
- BlockPublicPolicy: true
- RestrictPublicBuckets: true

### 4.3 Default Encryption

The bucket uses server-side encryption with Amazon S3 managed keys (SSE-S3).

Encryption algorithm: `AES256`

SSE-C encryption is blocked.

### 4.4 Bucket Policy Status

The GetBucketPolicyStatus command returned `NoSuchBucketPolicy`, indicating that no bucket policy is configured.

This does not indicate that the bucket is public. All four Block Public Access settings remain enabled.

## 5. AWS Resource Tagging

The project uses consistent resource tags:

| Key | Value |
|---|---|
| Project | aws-glue-etl |
| Environment | Week4 |
| Owner | 24110066-24110061 |

The tags were verified on:

- Amazon S3 bucket.
- Baseline Glue Job.
- Optimized Glue Job.
- Raw Glue Crawler.
- Curated Glue Crawler.
- CloudFormation stack.

## 6. AWS Glue Data Catalog

Database: `retail_etl_db`

Three tables were verified:

| Table | Format | Partition Keys |
|---|---|---|
| raw_sales | CSV | None |
| curated_sales | Parquet | year, month |
| curated_sales_optimized | Parquet | year, month |

The tables point to their corresponding S3 locations.

The raw table stores the original CSV data, while the curated tables store transformed Parquet datasets.

## 7. Athena and CloudWatch Monitoring

### 7.1 Amazon Athena

Workgroup: `primary`

Status: `ENABLED`

The workgroup query returned a null ResultConfiguration, so no output location was reported through that configuration field.

### 7.2 Amazon CloudWatch

The following log groups were inspected:

| Log Group | Stored Bytes | Retention |
|---|---:|---|
| /aws-glue/jobs/error | 1,979,316 | Not configured |
| /aws-glue/jobs/logs-v2 | 0 | Not configured |
| /aws-glue/jobs/output | 3,366 | Not configured |

The log groups exist and provide locations for inspecting Glue job execution logs.

Note: Retention was returned as `None`, meaning no explicit retention period was configured.

### 7.3 Glue Job Execution History

| Job | Status | Runtime | DPU Seconds |
|---|---|---:|---:|
| Baseline | SUCCEEDED | 99 seconds | 199 |
| Optimized | SUCCEEDED | 88 seconds | 177 |

Both jobs completed successfully.

## 8. AWS Resource Inventory

The following resources were verified:

| Resource | Count | Status |
|---|---:|---|
| CloudFormation Stack | 1 | CREATE_COMPLETE |
| Glue Jobs | 2 | Available |
| Glue Crawlers | 2 | Available |
| Glue Workflows | 1 | Available |
| Glue Catalog Tables | 3 | Available |

### 8.1 S3 Object Inventory

| S3 Prefix | Objects | Total Size |
|---|---:|---:|
| raw/sales/ | 2 | 545,887 bytes |
| curated/sales/ | 96 | 383,138 bytes |
| experimental/curated/sales/ | 12 | 136,181 bytes |

The optimized dataset contains fewer Parquet objects and occupies less storage than the baseline dataset.

### 8.2 Exported Results

The AWS resource inventory was exported into JSON and TXT files:

- stack-inventory.json
- glue-jobs.json
- glue-crawlers.json
- glue-workflows.json
- glue-tables.json
- s3-object-inventory.txt

All five JSON files passed JSON parsing validation.

## 9. Evidence

Evidence screenshots are stored in:

`tuan_4/evidence/tien/`

| Screenshot | Description |
|---|---|
| 32 | IAM and Glue Job Security |
| 33 | Crawler Security |
| 34 | S3 Security |
| 35 | Resource Tags |
| 36 | Glue Data Catalog |
| 37 | Athena and CloudWatch Monitoring |
| 38 | AWS Resource Inventory |

Exported AWS results are stored in:

`tuan_4/results/tien/T06/`

## 10. Conclusion

The T06 task successfully verified the security configuration, IAM execution roles, Glue jobs, crawlers, S3 bucket protection, resource tagging, Glue Data Catalog and AWS resource inventory.

Both baseline and optimized Glue jobs completed successfully. The project resources were identified and their configurations were exported for documentation and future verification.

The validation also identified configurations that could be improved in future work, including explicit CloudWatch log retention and Athena query output configuration.

**Overall result: AWS Security and Resource Inventory Validation Completed.**