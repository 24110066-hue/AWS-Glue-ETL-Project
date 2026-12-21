# TUẦN 3 – BẢO MẬT VÀ GIÁM SÁT HỆ THỐNG

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

## 1. Mục tiêu

Kiểm tra cấu hình bảo mật, quyền truy cập, khả năng giám sát và mức tiêu thụ tài nguyên của ETL Pipeline.

## 2. Bảo mật Amazon S3

Bucket: aws-glue-etl-24110066-24110061.

| Hạng mục | Kết quả |
|---|---|
| BlockPublicAcls | True |
| IgnorePublicAcls | True |
| BlockPublicPolicy | True |
| RestrictPublicBuckets | True |
| Server-side Encryption | SSE-S3 |
| Encryption Algorithm | AES256 |
| Object Ownership | Bucket owner enforced |

Block Public Access được sử dụng để hạn chế truy cập công khai.

SSE-S3 bảo vệ dữ liệu lưu trữ trên Amazon S3 bằng mã hóa phía máy chủ.

## 3. Quản lý quyền IAM

| Thành phần | IAM Role |
|---|---|
| Raw Crawler | LabRole |
| Glue Job | LabRole |
| Curated Crawler | LabRole |
| Glue Job tối ưu | LabRole |

LabRole là role có sẵn trong môi trường AWS Learner Lab.

Không tạo IAM user hoặc role mới.

Không chia sẻ AWS Access Key, Secret Access Key hoặc Session Token.

Việc sử dụng LabRole không đồng nghĩa với việc đã chứng minh nguyên tắc quyền tối thiểu.

## 4. Quản lý tài nguyên bằng Tags

Các thẻ quản lý dự án:

| Key | Value |
|---|---|
| Project | aws-glue-etl |
| Owner | 24110066-24110061 |

Các thẻ đã được kiểm tra trên những tài nguyên có minh chứng tương ứng.

Tag của Glue Job tối ưu riêng cần được xác minh bổ sung.

## 5. Giám sát bằng CloudWatch

CloudWatch Logs được sử dụng để kiểm tra trạng thái thực thi, lỗi xử lý và kết quả chất lượng dữ liệu.

Các mốc log:

| Log | Ý nghĩa |
|---|---|
| FIXTURE_TEST | Kiểm tra các trường hợp dữ liệu lỗi |
| ETL_START | Bắt đầu quy trình ETL |
| QUALITY_METRICS | Thống kê chất lượng dữ liệu |
| PARQUET_VALIDATION | Kiểm tra dữ liệu Parquet |
| ETL_COMPLETE | Hoàn thành xử lý |

Khi xảy ra lỗi, kiểm tra log stream tương ứng Job Run ID, trạng thái Job và quyền truy cập S3.

## 6. Kết quả kiểm tra chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Input rows | 10100 |
| Duplicates removed | 100 |
| Invalid rows removed | 133 |
| Trimmed fields | 40 |
| Output rows | 9867 |
| Unique orders | 9867 |
| Retention rate | 97,69% |
| Invalid amounts | 0 |
| Invalid partitions | 0 |

FIXTURE_TEST và PARQUET_VALIDATION đều PASS trong lần chạy tối ưu.

## 7. Giám sát Workflow

Workflow: retail-etl-workflow.

Kết quả kiểm thử tự động:

- Bắt đầu: 00:30:09.137 ngày 22/12/2026.
- Kết thúc: 00:34:39.703.
- Runtime: 270,566 giây.
- Status: COMPLETED.
- TotalActions: 3.
- SucceededActions: 3.
- FailedActions: 0.

Kết quả xác nhận Workflow đã chạy thành công theo lịch.

## 8. Theo dõi hiệu suất Glue Job

| Lần chạy | Runtime (giây) | DPUSeconds |
|---|---:|---:|
| Bản gốc 1 | 120 | 240 |
| Bản gốc 2 | 123 | 246 |
| Bản gốc 3 | 204 | 409 |
| Bản tối ưu | 122 | 244 |
| Tổng | 569 | 1139 |

Đây là bốn lần chạy Job đã được thống kê trước lần Scheduled Workflow.

Runtime của toàn bộ Workflow không được sử dụng thay cho runtime của riêng Glue Job.

## 9. Ước tính chi phí

Tổng DPU-hours:

1139 / 3600 = 0,3164 DPU-hours.

Giả định đơn giá 0,44 USD/DPU-hour:

0,3164 × 0,44 ≈ 0,1392 USD.

Đây là chi phí ước tính của bốn lần chạy Glue Job đã thống kê.

Chưa bao gồm:

- Glue Job trong lần Scheduled Workflow mới.
- Glue Crawler.
- Amazon S3.
- Amazon Athena.
- Amazon CloudWatch.

Kết quả trên không phải hóa đơn thực tế của AWS.

## 10. Minh chứng

Thư mục: ../evidence/vinh/.

- Ảnh 27–28: CloudWatch và Runtime/DPU.
- Ảnh 30–33: S3 Security và IAM.
- Ảnh 44: Scheduled Workflow.
- Ảnh 55–60: Kiểm tra bảo mật.
- Ảnh 61–69: Giám sát và ước tính chi phí.
- Ảnh 70–71: Kết quả tối ưu và Data Quality.

![S3 Security](../evidence/vinh/55-s3-public-access-audit.png)

![CloudWatch](../evidence/vinh/61-cloudwatch-log-groups.png)

## 11. Giới hạn và quản lý tài nguyên

- Chưa xác minh tag của Glue Job tối ưu riêng.
- Không khẳng định đã tạo CloudWatch Alarm hoặc dashboard riêng.
- Chưa tổng hợp chi phí của lần Scheduled Workflow mới.
- Cleanup được thực hiện sau khi hoàn tất bàn giao và lưu minh chứng.

## 12. Kết luận

Hệ thống đã được kiểm tra cấu hình bảo mật S3, IAM Role và khả năng giám sát bằng CloudWatch.

Workflow chạy thành công theo lịch và dữ liệu đầu ra đáp ứng các kiểm tra chất lượng đã xây dựng.

## 13. Công cụ hỗ trợ

ChatGPT hỗ trợ hướng dẫn AWS CLI, kiểm tra cấu hình, phân tích log và tính toán chi phí ước tính.