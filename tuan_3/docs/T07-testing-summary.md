# T07 - Báo cáo tổng hợp kiểm thử tuần 3

## 1. Thông tin sinh viên

- Họ và tên: Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Vai trò: Kiểm thử và xác minh hệ thống
- Đề tài: ETL Pipeline with AWS Glue (PySpark)
- Nhóm: Data & Analytics
- Region: us-east-1

## 2. Mục tiêu kiểm thử

Xác minh tính chính xác, toàn vẹn, khả năng tích hợp,
bảo mật, giám sát và hiệu quả tối ưu của hệ thống ETL.

Thực hiện kiểm thử độc lập đối với các thành phần
do trưởng nhóm triển khai trên AWS Learner Lab.

## 3. Phạm vi kiểm thử

- Kiểm tra mã nguồn và repository.
- Kiểm thử dữ liệu CSV đầu vào.
- Kiểm thử PySpark phiên bản gốc.
- Kiểm thử PySpark phiên bản tối ưu.
- Kiểm tra tính tương đương của hai phiên bản.
- Kiểm thử dữ liệu thực tế bằng AWS Athena.
- Kiểm thử Workflow và Trigger.
- Kiểm tra cấu hình bảo mật Amazon S3.
- Kiểm tra IAM Role của Glue Job và Crawler.
- Kiểm tra CloudWatch.
- Kiểm tra CloudFormation Template.

## 4. Kết quả kiểm thử PySpark

| Nhóm kiểm thử | Số test | PASS | FAIL |
|---|---:|---:|---:|
| Source quality | 9 | 9 | 0 |
| Baseline PySpark | 11 | 11 | 0 |
| Optimized PySpark | 11 | 11 | 0 |
| Full data equivalence | 12 | 12 | 0 |
| Tổng cộng | 43 | 43 | 0 |

Tỷ lệ kiểm thử thành công: 100%.

## 5. Kết quả kiểm thử chất lượng dữ liệu

| Chỉ số | Kết quả |
|---|---:|
| Input rows | 10100 |
| Duplicate rows removed | 100 |
| Invalid rows removed | 133 |
| Total removed rows | 233 |
| Output rows | 9867 |
| Unique orders | 9867 |
| Invalid output rows | 0 |
| Duplicate output rows | 0 |
| Invalid total amounts | 0 |
| Monthly partitions | 12 |
| Retention rate | 97.69% |

Kết quả kiểm thử Athena phù hợp với kết quả
kiểm thử PySpark cục bộ.

## 6. Kết quả kiểm thử tối ưu

| Chỉ số | Trước tối ưu | Sau tối ưu |
|---|---:|---:|
| Số bản ghi | 9867 | 9867 |
| Số partition | 12 | 12 |
| Số file Parquet | 96 | 12 |
| Dung lượng bytes | 383138 | 136181 |

- Giảm số lượng file: 87.50%.
- Giảm dung lượng lưu trữ: 64.46%.
- Số bản ghi khác biệt: 0.
- Tổng doanh thu: không thay đổi.
- Doanh thu từng tháng: 12/12 PASS.

Hai phiên bản dữ liệu tương đương theo các
truy vấn kiểm thử đã thực hiện.

## 7. Kiểm thử tích hợp Workflow

Workflow: retail-etl-workflow

Luồng xử lý:

Scheduled Trigger
-> Raw Crawler
-> ETL Conditional Trigger
-> Glue ETL Job
-> Curated Conditional Trigger
-> Curated Crawler
-> Glue Data Catalog.

Đã xác minh hai lần thực thi Workflow thành công.

Mỗi lần có 3/3 thành phần thực thi thành công,
không có thành phần thất bại.

Phát hiện ba Trigger từng ở trạng thái DEACTIVATED.

Đã kích hoạt lại và xác nhận cả ba Trigger
ở trạng thái ACTIVATED.

Scheduled Workflow:
PENDING - Chờ xác minh lần chạy tự động theo lịch.

## 8. Kiểm thử Security và Monitoring

| Tiêu chí | Trạng thái |
|---|---|
| S3 Block Public Access | PASS |
| S3 Encryption SSE-S3 | PASS |
| S3 Project và Owner Tags | PASS |
| Glue Job LabRole | PASS |
| Crawler LabRole | PASS |
| Giới hạn Worker | PASS |
| Giới hạn Concurrency | PASS |
| CloudWatch Log Groups | PASS |
| CloudWatch Quality Metrics | PASS |
| CloudFormation Template | PASS |
| cfn-lint | PASS |

CloudFormation chỉ được kiểm tra cấu hình
và cú pháp, chưa triển khai Stack mới.

## 9. Danh sách báo cáo chi tiết

- T01-repository-checklist.md
- T02-pyspark-testing.md
- T03-athena-validation.md
- T04-optimized-validation.md
- T05-workflow-trigger-validation.md (PENDING)
- T06-security-monitoring-iac.md

## 10. Thống kê minh chứng hiện tại

| Loại file | Số lượng |
|---|---:|
| PNG | 46 |
| CSV | 9 |
| TXT | 4 |
| Tổng cộng | 59 |

Thư mục minh chứng: ../evidence/tien/

Số lượng sẽ được cập nhật sau khi hoàn thành T05.

## 11. Đánh giá tổng thể

Các kiểm thử dữ liệu, tối ưu lưu trữ, bảo mật,
giám sát và cú pháp IaC đã đạt các tiêu chí
được xác minh trong phạm vi kiểm thử.

Cần hoàn tất kiểm thử Scheduled Workflow trước
khi kết luận toàn bộ hệ thống đạt yêu cầu.

## 12. Hạn chế

- Bộ dữ liệu thử nghiệm có quy mô nhỏ.
- Chưa kiểm thử khả năng mở rộng với dữ liệu lớn.
- coalesce(1) có thể tạo điểm nghẽn khi dữ liệu lớn.
- Chưa triển khai CloudFormation Stack thực tế.
- Scheduled Workflow đang chờ xác minh.

## 13. Sử dụng AI

AI hỗ trợ xây dựng test case, câu lệnh SQL,
câu lệnh AWS CLI và tổng hợp báo cáo.

Sinh viên trực tiếp thực hiện kiểm thử,
đối chiếu kết quả và thu thập minh chứng.

## 14. Trạng thái

Báo cáo tạm thời, chờ hoàn thành T05
và cập nhật kết quả Scheduled Workflow.
