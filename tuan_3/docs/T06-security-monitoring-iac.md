# T06 - Kiểm thử Security, CloudWatch và Infrastructure as Code

## 1. Thông tin thực hiện

- Sinh viên: Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Region: us-east-1
- Công cụ: AWS CloudShell, AWS CLI, CloudWatch, CloudFormation, cfn-lint.

## 2. Mục tiêu

Kiểm tra độc lập cấu hình bảo mật, khả năng giám sát
và mã nguồn Infrastructure as Code của hệ thống ETL.

## 3. Kiểm thử Security

| Tiêu chí | Kết quả | Trạng thái |
|---|---|---|
| AWS Region | us-east-1 | PASS |
| S3 Block Public Access | 4/4 enabled | PASS |
| S3 Encryption | SSE-S3 AES256 | PASS |
| Project Tag của S3 | aws-glue-etl | PASS |
| Owner Tag của S3 | 24110066-24110061 | PASS |
| IAM Role của Glue Job | LabRole | PASS |
| IAM Role của Crawler | LabRole | PASS |
| Worker Type | G.1X | PASS |
| Number of Workers | 2 | PASS |
| MaxConcurrentRuns | 1 | PASS |
| Job Timeout | 15 phút | PASS |

Bucket S3 được cấu hình chặn truy cập công khai
và mã hóa dữ liệu tại nơi lưu trữ.

Glue Job và Crawler sử dụng LabRole có sẵn
trong môi trường AWS Learner Lab.

## 4. Kiểm thử CloudWatch

Kiểm tra sự tồn tại của các Log Group,
lịch sử thực thi Glue Job, thời gian xử lý,
lượng DPU tiêu thụ và log chất lượng dữ liệu.

| Chỉ số chất lượng | Kết quả |
|---|---:|
| Input rows | 10100 |
| Duplicates removed | 100 |
| Invalid rows removed | 133 |
| Output rows | 9867 |
| Retention rate | 97.69% |

Các chỉ số phù hợp với kết quả kiểm thử
PySpark và Athena trong các nhiệm vụ trước.

## 5. Kiểm thử Infrastructure as Code

Template: ../infra/glue-workflow.yaml

| Thành phần | Trạng thái |
|---|---|
| Workflow | PASS |
| Scheduled Trigger | PASS |
| ETL Conditional Trigger | PASS |
| Curated Conditional Trigger | PASS |
| Parameters | PASS |
| Outputs | PASS |
| Workflow Tags | PASS |
| MaxConcurrentRuns = 1 | PASS |
| Điều kiện SUCCEEDED | PASS |
| StartOnCreation = true | PASS |
| cfn-lint exit code = 0 | PASS |

Template được kiểm tra cấu hình và cú pháp
bằng công cụ cfn-lint.

Không triển khai CloudFormation Stack mới vì
các tài nguyên AWS đã được tạo trước đó.

Kết quả kiểm thử IaC chỉ xác nhận cấu hình
và cú pháp, không xác nhận triển khai Stack.

## 6. Minh chứng

### Security

- 035-aws-environment-verification.png
- 036-s3-public-access-verification.png
- 037-s3-encryption-verification.png
- 038-s3-tag-verification.png
- 039-glue-job-security-verification.png
- 040-crawler-security-verification.png

### CloudWatch

- 041-cloudwatch-log-groups.png
- 042-glue-job-monitoring.png
- 043-cloudwatch-quality-metrics.png

### Infrastructure as Code

- 044-iac-template-verification-a.png
- 044-iac-template-verification-b.png
- 044-iac-template-verification-c.png
- 045-iac-lint-validation.png

Thư mục minh chứng: ../evidence/tien/

## 7. Kết luận

Các cấu hình bảo mật, giám sát và IaC đáp ứng
những tiêu chí đã kiểm thử trong nhiệm vụ T06.

CloudWatch hỗ trợ theo dõi quá trình thực thi
và kiểm tra chất lượng dữ liệu ETL.

CloudFormation Template hỗ trợ mô tả cấu hình
Workflow và Trigger dưới dạng mã nguồn.

## 8. Sử dụng AI

AI hỗ trợ xây dựng câu lệnh kiểm tra,
hướng dẫn thao tác và tổng hợp báo cáo.

Sinh viên trực tiếp thực hiện kiểm thử,
đối chiếu kết quả và thu thập minh chứng.
