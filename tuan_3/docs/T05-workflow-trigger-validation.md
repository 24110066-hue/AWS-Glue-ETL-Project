# T05 - Kiểm thử tích hợp Workflow và Trigger

## 1. Thông tin thực hiện

- Sinh viên: Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Region: us-east-1
- Workflow: retail-etl-workflow

## 2. Mục tiêu

Kiểm tra khả năng tích hợp giữa AWS Glue Crawler,
Glue ETL Job và các Trigger trong quy trình ETL.

Xác minh khả năng thực thi tự động theo lịch
và theo điều kiện thành công của từng thành phần.

## 3. Kiểm tra cấu hình Workflow

| Thành phần | Loại |
|---|---|
| retail-scheduled-trigger | SCHEDULED |
| retail-raw-crawler | CRAWLER |
| retail-etl-trigger | CONDITIONAL |
| retail-csv-to-parquet | JOB |
| retail-curated-trigger | CONDITIONAL |
| retail-curated-crawler | CRAWLER |

Workflow được giới hạn MaxConcurrentRuns = 1.

## 4. Kiểm tra điều kiện Trigger

- Scheduled Trigger kích hoạt Raw Crawler.
- ETL Trigger kích hoạt Glue Job khi Raw Crawler SUCCEEDED.
- Curated Trigger kích hoạt Curated Crawler khi Glue Job SUCCEEDED.

Lịch chạy:

cron(30 17 21 12 ? 2026)

Thời gian UTC: 17:30 ngày 21/12/2026.
Thời gian Việt Nam: 00:30 ngày 22/12/2026.

## 5. Phát hiện và xử lý vấn đề

Trong quá trình kiểm thử, phát hiện cả ba Trigger
ở trạng thái DEACTIVATED.

Sử dụng AWS CLI start-trigger để kích hoạt lại
Scheduled Trigger và hai Conditional Trigger.

Sau khi xử lý, cả ba Trigger đều ACTIVATED.

Chưa xác định được nguyên nhân ban đầu khiến
các Trigger bị vô hiệu hóa.

## 6. Kết quả kiểm thử tích hợp

| Tiêu chí | Kết quả | Trạng thái |
|---|---|---|
| Workflow tồn tại | Có | PASS |
| Cấu hình Trigger | Đúng | PASS |
| Điều kiện kích hoạt | SUCCEEDED | PASS |
| Trigger sau khắc phục | 3/3 ACTIVATED | PASS |
| Workflow đã thực thi | 2 lần | PASS |
| Workflow thành công | 2/2 | PASS |
| Thành phần thành công mỗi lần | 3/3 | PASS |
| Thành phần thất bại | 0 | PASS |
| Scheduled Workflow | Chờ xác minh | PENDING |

## 7. Kiểm thử chạy tự động theo lịch

PENDING - Chờ kết quả thực thi Scheduled Workflow.

Chưa kết luận kiểm thử chạy theo lịch thành công
chỉ dựa trên trạng thái ACTIVATED của Trigger.

## 8. Minh chứng

- 025-workflow-graph-verification.png
- 026-workflow-configuration.png
- 027-trigger-configuration-verification.png
- 028-workflow-run-history.png
- 029-scheduled-trigger-verification.png
- 029b-all-triggers-activated.png
- 030-etl-conditional-trigger.png
- 031-curated-conditional-trigger.png
- 032-workflow-execution-validation.png
- 033-workflow-execution-graph.png

Minh chứng cần bổ sung:

- 034-scheduled-workflow-execution.png

Thư mục: ../evidence/tien/

## 9. Kết luận

Cấu hình tích hợp Workflow và Trigger đã được kiểm tra.

Hai lần thực thi Workflow trước đó đều hoàn thành
với 3/3 thành phần thành công.

Cần xác minh lần chạy tự động theo lịch trước khi
hoàn tất nhiệm vụ T05.

## 10. Sử dụng AI

AI hỗ trợ xây dựng câu lệnh AWS CLI,
phân tích trạng thái Trigger và tổng hợp báo cáo.

Sinh viên trực tiếp thực hiện kiểm thử,
khắc phục cấu hình và thu thập minh chứng.
