# TUẦN 3 – TÍCH HỢP, BẢO MẬT, GIÁM SÁT VÀ TỰ ĐỘNG HÓA

## 1. Thông tin đề tài

- Đề tài: ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- Giảng viên hướng dẫn: Huỳnh Xuân Phụng.
- Nhóm: Data & Analytics.
- Học kỳ: HK1 2026–2027.
- AWS Region: us-east-1.
- Môi trường: AWS Academy Learner Lab.

## 2. Thành viên nhóm

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm, triển khai và tích hợp AWS |
| 24110061 | Trần Nguyễn Tân Tiến | Kiểm thử và đối chiếu dữ liệu |

## 3. Mục tiêu tuần 3

- Khôi phục môi trường ETL của tuần 2.
- Tích hợp các thành phần AWS Glue thành Workflow.
- Tự động hóa quy trình bằng Scheduled Trigger và Conditional Trigger.
- Kiểm tra bảo mật Amazon S3 và IAM.
- Giám sát hệ thống bằng Amazon CloudWatch.
- Xây dựng và kiểm tra CloudFormation template.
- Thử nghiệm tối ưu số lượng file Parquet.
- Kiểm thử chất lượng và tính tương đương dữ liệu.
- Tổng hợp tài liệu, minh chứng và Worklog.

## 4. Kiến trúc hệ thống

![Kiến trúc AWS ETL](diagrams/week3-architecture.png)

- [Sơ đồ Draw.io](diagrams/week3-architecture.drawio)
- [Tài liệu kiến trúc](docs/architecture.md)

## 5. Kết quả triển khai

| Hạng mục | Kết quả |
|---|---|
| Amazon S3 | Đã triển khai |
| Glue Database | Đã triển khai |
| Raw Crawler | SUCCEEDED |
| Glue ETL Job | SUCCEEDED |
| Curated Crawler | SUCCEEDED |
| Workflow thủ công | 2 lần COMPLETED |
| Scheduled Workflow | 1 lần COMPLETED |
| S3 Block Public Access | Đã kiểm tra |
| S3 SSE-S3 | Đã kiểm tra |
| IAM LabRole | Đã kiểm tra |
| CloudWatch Logs | Đã kiểm tra |
| cfn-lint | PASS |
| CloudFormation validate-template | PASS |
| CloudFormation stack | Chưa triển khai |

## 6. Kết quả chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Tổng bản ghi đầu vào | 10100 |
| Bản ghi trùng lặp bị loại bỏ | 100 |
| Bản ghi không hợp lệ bị loại bỏ | 133 |
| Tổng bản ghi đầu ra | 9867 |
| Đơn hàng duy nhất | 9867 |
| Tỷ lệ giữ lại | 97,69% |
| Số phân vùng | 12 |

## 7. Kết quả tối ưu Parquet

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| Số file Parquet | 96 | 12 |
| Dung lượng (byte) | 383138 | 136181 |
| Số bản ghi | 9867 | 9867 |
| Số phân vùng | 12 | 12 |

- Giảm số lượng file: 87,50%.
- Giảm dung lượng lưu trữ: 64,46%.
- Kiểm thử tính tương đương dữ liệu: PASS.
- Chưa đủ số lần chạy để kết luận runtime luôn được cải thiện.

## 8. Kết quả Scheduled Workflow

| Thông số | Kết quả |
|---|---|
| Workflow | retail-etl-workflow |
| Scheduled Trigger | retail-scheduled-trigger |
| Cron | cron(30 17 21 12 ? 2026) |
| Lịch dự kiến | 00:30 ngày 22/12/2026 |
| Bắt đầu thực tế | 00:30:09.137 |
| Kết thúc | 00:34:39.703 |
| Runtime | 270,566 giây |
| Status | COMPLETED |
| SucceededActions | 3/3 |
| FailedActions | 0 |
| Kết quả | PASS |

Thời gian trên được trình bày theo múi giờ Việt Nam UTC+7.

![Scheduled Workflow](evidence/vinh/44-scheduled-workflow-execution.png)

## 9. Tài liệu triển khai

- [Phân công công việc](docs/phan_cong_cong_viec.md)
- [Kiến trúc hệ thống](docs/architecture.md)
- [Tích hợp Workflow](docs/workflow-integration.md)
- [Infrastructure as Code](docs/infrastructure-as-code.md)
- [Bảo mật và giám sát](docs/security-monitoring.md)
- [Tối ưu hiệu suất](docs/performance-optimization.md)

## 10. Tài liệu kiểm thử

- [T01 - Kiểm tra repository](docs/T01-repository-checklist.md)
- [T02 - Kiểm thử PySpark](docs/T02-pyspark-testing.md)
- [T03 - Kiểm thử Athena](docs/T03-athena-validation.md)
- [T04 - Kiểm thử tối ưu](docs/T04-optimized-validation.md)
- [T05 - Workflow và Trigger](docs/T05-workflow-trigger-validation.md)
- [T06 - Security, Monitoring và IaC](docs/T06-security-monitoring-iac.md)
- [T07 - Tổng hợp kiểm thử](docs/T07-testing-summary.md)

## 11. Mã nguồn và minh chứng

- [Infrastructure as Code](infra/)
- [ETL Scripts](scripts/)
- [SQL kiểm thử](sql/)
- [PySpark Tests](tests/)
- [Minh chứng Nguyễn Hữu Vinh](evidence/vinh/)
- [Minh chứng Trần Nguyễn Tân Tiến](evidence/tien/)
- [Worklog tuần 3](docs/worklog.csv)

## 12. Giới hạn và bàn giao

- CloudFormation template đã được kiểm tra nhưng chưa triển khai stack.
- Scheduled Trigger đã được kiểm thử tại một thời điểm cụ thể.
- Kết quả tối ưu được xác minh trên tập dữ liệu thử nghiệm.
- Cần xác nhận thời gian làm việc thực tế của từng thành viên.
- Cần tổng hợp chi phí và cleanup tài nguyên AWS sau khi bàn giao.

## 13. Công cụ AI hỗ trợ

ChatGPT hỗ trợ hướng dẫn triển khai, xây dựng mã kiểm thử, phân tích kết quả và trình bày tài liệu.

Các kết quả thực thi và minh chứng được thu thập từ quá trình thực hiện thực tế của nhóm.