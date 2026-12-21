# TUẦN 3 – KIỂM THỬ BẢO MẬT, GIÁM SÁT VÀ INFRASTRUCTURE AS CODE

**Người thực hiện:** Trần Nguyễn Tân Tiến – 24110061

**Mã nhiệm vụ:** T06

## 1. Mục tiêu

Rà soát cấu hình bảo mật, IAM Role, CloudWatch và CloudFormation template của ETL Pipeline.

## 2. Môi trường kiểm thử

- AWS Academy Learner Lab.
- Region: us-east-1.
- S3 Bucket: aws-glue-etl-24110066-24110061.
- IAM Role: LabRole.

## 3. Kiểm tra bảo mật S3

| Nội dung | Kết quả |
|---|---|
| BlockPublicAcls | True |
| IgnorePublicAcls | True |
| BlockPublicPolicy | True |
| RestrictPublicBuckets | True |
| Encryption | SSE-S3 |
| Encryption Algorithm | AES256 |

Kết quả: PASS.

Các cấu hình trên giúp hạn chế truy cập công khai và bảo vệ dữ liệu lưu trữ.

## 4. Kiểm tra Tags

| Key | Value |
|---|---|
| Project | aws-glue-etl |
| Owner | 24110066-24110061 |

Các thẻ được xác minh trên những tài nguyên có minh chứng tương ứng.

Tag của Glue Job tối ưu riêng cần được xác minh bổ sung.

## 5. Kiểm tra IAM Role

| Thành phần | IAM Role |
|---|---|
| Raw Crawler | LabRole |
| Glue Job | LabRole |
| Curated Crawler | LabRole |
| Optimized Glue Job | LabRole |

Các thành phần sử dụng role có sẵn trong AWS Learner Lab.

Không tạo IAM user hoặc role mới.

Chưa thực hiện đánh giá toàn diện quyền tối thiểu của LabRole.

## 6. Kiểm tra cấu hình Glue Job

| Thông số | Giá trị |
|---|---|
| Glue Version | 5.0 |
| Worker Type | G.1X |
| Workers | 2 |
| Max Concurrent Runs | 1 |
| Timeout | 15 phút |
| Execution Class | STANDARD |

Cấu hình nằm trong giới hạn tài nguyên của đề tài.

## 7. Kiểm tra CloudWatch

CloudWatch Logs được sử dụng để kiểm tra:

- Trạng thái thực thi Glue Job.
- Runtime và thông tin thực thi.
- Log xử lý dữ liệu.
- QUALITY_METRICS.
- PARQUET_VALIDATION.

## 8. Kiểm tra chất lượng dữ liệu từ log

| Chỉ tiêu | Kết quả |
|---|---:|
| Input rows | 10100 |
| Duplicates removed | 100 |
| Invalid rows removed | 133 |
| Output rows | 9867 |
| Retention rate | 97,69% |
| Invalid amounts | 0 |
| Invalid partitions | 0 |

Kết quả nhất quán với kiểm thử PySpark và Athena.

## 9. Kiểm tra Infrastructure as Code

Template:

[glue-workflow.yaml](../infra/glue-workflow.yaml)

Các nội dung rà soát:

- AWS Glue Workflow.
- Scheduled Trigger.
- Hai Conditional Trigger.
- Tham số tên tài nguyên.
- Cron Expression.
- MaxConcurrentRuns.
- StartOnCreation.
- Điều kiện SUCCEEDED.
- Tags.
- Outputs.

## 10. Kiểm tra template

Theo kết quả kiểm tra IaC của nhóm:

| Nội dung | Kết quả |
|---|---|
| Kiểm tra cấu trúc YAML | PASS |
| cfn-lint | PASS |
| CloudFormation validate-template | PASS |
| CloudFormation stack deployment | Chưa thực hiện |

Kết quả cfn-lint được đối chiếu với minh chứng kiểm tra template.

Workflow thực tế được tạo trực tiếp trên AWS và đã chạy thành công theo lịch.

Không sử dụng kết quả Workflow để khẳng định CloudFormation stack đã được triển khai.

## 11. Minh chứng

Nhóm ảnh 035–045 trong thư mục ../evidence/tien/.

![S3 Public Access](../evidence/tien/036-s3-public-access-verification.png)

![S3 Encryption](../evidence/tien/037-s3-encryption-verification.png)

![Glue Job Security](../evidence/tien/039-glue-job-security-verification.png)

![CloudWatch Quality Metrics](../evidence/tien/043-cloudwatch-quality-metrics.png)

![IaC Validation](../evidence/tien/045-iac-lint-validation.png)

## 12. Giới hạn

- Chưa triển khai CloudFormation stack.
- Chưa xác minh tag của Glue Job tối ưu riêng.
- Chưa đánh giá đầy đủ quyền tối thiểu của LabRole.
- Không khẳng định đã xây dựng CloudWatch Alarm hoặc dashboard riêng.

## 13. Kết luận

Các cấu hình bảo mật, giám sát và IAM đã được rà soát theo phạm vi kiểm thử.

CloudFormation template đạt kết quả kiểm tra cấu trúc và validation theo minh chứng của nhóm.

Các giới hạn triển khai được ghi nhận để tiếp tục hoàn thiện.

## 14. Công cụ hỗ trợ

ChatGPT hỗ trợ hướng dẫn kiểm tra bảo mật, CloudWatch, IaC và trình bày báo cáo.