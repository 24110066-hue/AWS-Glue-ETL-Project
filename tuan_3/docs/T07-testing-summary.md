# TUẦN 3 – BÁO CÁO TỔNG HỢP KIỂM THỬ HỆ THỐNG

**Người thực hiện:** Trần Nguyễn Tân Tiến – 24110061

**Mã nhiệm vụ:** T07

## 1. Thông tin đề tài

- Đề tài: ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- Giảng viên hướng dẫn: Huỳnh Xuân Phụng.
- Nhóm: Data & Analytics.
- Học kỳ: HK1 2026–2027.
- AWS Region: us-east-1.

## 2. Thành viên

| MSSV | Họ tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm, triển khai AWS |
| 24110061 | Trần Nguyễn Tân Tiến | Kiểm thử và xác minh hệ thống |

## 3. Mục tiêu kiểm thử

- Kiểm tra chất lượng dữ liệu nguồn.
- Kiểm thử logic ETL bằng PySpark.
- Đối chiếu dữ liệu bằng Athena.
- Kiểm thử tính tương đương trước và sau tối ưu.
- Kiểm thử Workflow và Trigger.
- Rà soát bảo mật, giám sát và IaC.
- Tổng hợp kết quả và minh chứng.

## 4. Kiến trúc hệ thống

![AWS ETL Architecture](../diagrams/week3-architecture.png)

Hệ thống sử dụng Amazon S3, AWS Glue, Athena, CloudWatch, IAM và CloudFormation.

## 5. Tổng hợp kết quả theo nhiệm vụ

| Mã | Nội dung | Kết quả |
|---|---|---|
| T01 | Rà soát repository | Đã thực hiện |
| T02 | Kiểm thử PySpark | 43/43 test PASS |
| T03 | Kiểm thử Athena | PASS |
| T04 | Kiểm thử dữ liệu tối ưu | PASS |
| T05 | Workflow và Scheduled Trigger | PASS |
| T06 | Security, Monitoring và IaC | Đã rà soát, có giới hạn |
| T07 | Tổng hợp kết quả kiểm thử | Đã lập báo cáo |
| T08 | Worklog và bàn giao | Đối chiếu theo Worklog thực tế |

## 6. Kết quả kiểm thử tự động

| Nhóm kiểm thử | Số test | PASS | FAIL |
|---|---:|---:|---:|
| Source Quality | 9 | 9 | 0 |
| Baseline PySpark | 11 | 11 | 0 |
| Optimized PySpark | 11 | 11 | 0 |
| Data Equivalence | 12 | 12 | 0 |
| Tổng | 43 | 43 | 0 |

Tỷ lệ test thành công: 100%.

Tổng thời gian chạy các nhóm test local: 52,515 giây.

## 7. Kết quả chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Input records | 10100 |
| Duplicates removed | 100 |
| Invalid records removed | 133 |
| Output records | 9867 |
| Unique orders | 9867 |
| Retention rate | 97,69% |
| Invalid amounts | 0 |
| Invalid partitions | 0 |
| Partitions | 12 |

Kết quả kiểm thử PySpark, Athena và CloudWatch nhất quán.

## 8. Kết quả kiểm thử tối ưu

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| Số file Parquet | 96 | 12 |
| Dung lượng (byte) | 383138 | 136181 |
| Số bản ghi | 9867 | 9867 |
| Số phân vùng | 12 | 12 |

- Giảm số file: 87,50%.
- Giảm dung lượng: 64,46%.
- Dữ liệu khác biệt theo EXCEPT ALL: 0.
- Đối chiếu doanh thu: PASS.
- Đối chiếu dữ liệu theo tháng: PASS.

## 9. Kết quả Workflow

| Nội dung | Kết quả |
|---|---|
| Workflow thủ công lần 1 | COMPLETED |
| Workflow thủ công lần 2 | COMPLETED |
| Scheduled Workflow | COMPLETED |
| SucceededActions của lần chạy theo lịch | 3/3 |
| FailedActions | 0 |

Scheduled Workflow:

- Lịch dự kiến: 00:30 ngày 22/12/2026.
- Bắt đầu thực tế: 00:30:09.137.
- Kết thúc: 00:34:39.703.
- Runtime: 270,566 giây.

Run ID:

wr_08d780d6b7a8bb907275b08fe65cfb74dd695cb58d7967125db8b99fe105efe3

![Scheduled Workflow](../evidence/tien/034-scheduled-workflow-execution.png)

## 10. Kết quả bảo mật và giám sát

| Nội dung | Kết quả |
|---|---|
| S3 Block Public Access | Đã xác minh |
| S3 SSE-S3 AES256 | Đã xác minh |
| IAM LabRole | Đã xác minh |
| Project và Owner Tags | Đã kiểm tra theo minh chứng |
| CloudWatch Logs | Đã xác minh |
| Data Quality Metrics | PASS |
| Tag của Job tối ưu | Cần xác minh bổ sung |

## 11. Kết quả Infrastructure as Code

- CloudFormation YAML đã được rà soát.
- cfn-lint: PASS theo kết quả kiểm tra của nhóm.
- CloudFormation validate-template: PASS.
- CloudFormation stack: Chưa triển khai.

Workflow được kiểm thử thành công trên AWS thực tế nhưng không được tạo bằng CloudFormation stack trong phạm vi thử nghiệm này.

## 12. Tổng hợp minh chứng

Thư mục: ../evidence/tien/.

| Loại minh chứng | Số lượng dự kiến sau bàn giao |
|---|---:|
| PNG | 51 |
| CSV | 9 |
| TXT | 5 |
| Tổng cộng | 65 |

Số lượng cuối cùng được kiểm tra lại bằng PowerShell trước khi commit.

## 13. Danh sách báo cáo

- [T01 - Repository Checklist](T01-repository-checklist.md)
- [T02 - PySpark Testing](T02-pyspark-testing.md)
- [T03 - Athena Validation](T03-athena-validation.md)
- [T04 - Optimized Validation](T04-optimized-validation.md)
- [T05 - Workflow Validation](T05-workflow-trigger-validation.md)
- [T06 - Security, Monitoring và IaC](T06-security-monitoring-iac.md)
- [Worklog](worklog.csv)

## 14. Giới hạn và công việc còn lại

- Chưa triển khai CloudFormation stack.
- Chưa kiểm thử hiệu suất trên tập dữ liệu lớn.
- Chưa đủ số lần chạy để kết luận cải thiện runtime ổn định.
- Cần xác minh tag của Glue Job tối ưu.
- Cần tổng hợp chi phí AWS đầy đủ.
- Cần xác nhận thời gian làm việc thực tế.
- Cleanup được thực hiện sau khi nhóm hoàn tất bàn giao.

## 15. Kết luận

Các kiểm thử chức năng và chất lượng dữ liệu chính đều đạt kết quả PASS.

Phiên bản ETL tối ưu giữ nguyên dữ liệu đầu ra, đồng thời giảm số lượng file và dung lượng lưu trữ.

Workflow đã chạy thành công theo lịch với ba tác vụ hoàn thành và không có tác vụ thất bại.

Hệ thống đáp ứng các mục tiêu kiểm thử kỹ thuật chính của tuần 3 trong phạm vi đã thực hiện.

## 16. Công cụ AI hỗ trợ

ChatGPT hỗ trợ xây dựng mã kiểm thử, câu lệnh SQL, AWS CLI, phân tích kết quả và trình bày tài liệu.

Các kết quả kiểm thử được thu thập từ môi trường thực tế của nhóm.