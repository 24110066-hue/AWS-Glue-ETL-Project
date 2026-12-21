# TUẦN 3 – TÍCH HỢP VÀ TỰ ĐỘNG HÓA WORKFLOW

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

## 1. Mục tiêu

Tích hợp các thành phần ETL của tuần 2 thành một quy trình tự động trên AWS Glue tại Region us-east-1.

## 2. Khôi phục môi trường

Các tài nguyên được sử dụng:

| Tài nguyên | Tên |
|---|---|
| S3 Bucket | aws-glue-etl-24110066-24110061 |
| Glue Database | retail_etl_db |
| Raw Crawler | retail-raw-crawler |
| Glue Job | retail-csv-to-parquet |
| Curated Crawler | retail-curated-crawler |
| Workflow | retail-etl-workflow |

## 3. Cấu hình Glue Job

| Thông số | Giá trị |
|---|---|
| Glue Version | 5.0 |
| Worker Type | G.1X |
| Workers | 2 |
| Execution Class | STANDARD |
| Max Concurrent Runs | 1 |
| Timeout | 15 phút |
| IAM Role | LabRole |

## 4. Cấu hình Trigger

| Trigger | Loại | Điều kiện và tác vụ |
|---|---|---|
| retail-scheduled-trigger | SCHEDULED | Kích hoạt Raw Crawler theo lịch |
| retail-etl-trigger | CONDITIONAL | Raw Crawler SUCCEEDED → Glue Job |
| retail-curated-trigger | CONDITIONAL | Glue Job SUCCEEDED → Curated Crawler |

## 5. Sơ đồ tích hợp

![Kiến trúc Workflow](../diagrams/week3-architecture.png)

Luồng điều phối:

Scheduled Trigger → Raw Crawler → ETL Trigger → Glue Job → Curated Trigger → Curated Crawler.

Luồng dữ liệu:

S3 CSV → Glue Job PySpark → S3 Parquet.

## 6. Kiểm thử Workflow thủ công

Hai lần kiểm thử thủ công đều có trạng thái COMPLETED.

| Lần chạy | Bắt đầu UTC | Kết thúc UTC | Thành công |
|---|---|---|---|
| 1 | 20/12/2026 16:44:34 | 20/12/2026 16:48:21 | 3/3 |
| 2 | 20/12/2026 18:38:46 | 20/12/2026 18:45:56 | 3/3 |

Run ID lần thứ nhất:

wr_6e277b52b876f22d3f45aca0c6174b5d630e72921a6779635289d2772aeae36d

Run ID lần thứ hai:

wr_1a3b1ef4af54ce0379a08936fd4d9d2e633f6e5f4cfab35ecc53a103fb3d4e60

Glue Job trong lần kiểm thử thứ hai có runtime 204 giây và tiêu thụ 409 DPU-seconds.



## 7. Kiểm thử Scheduled Workflow

Biểu thức lịch:

cron(30 17 21 12 ? 2026)

Lịch dự kiến:

- UTC: 17:30 ngày 21/12/2026.
- Việt Nam: 00:30 ngày 22/12/2026.

Kết quả thực tế:

| Thông số | Kết quả |
|---|---|
| Bắt đầu UTC | 21/12/2026 17:30:09.137 |
| Kết thúc UTC | 21/12/2026 17:34:39.703 |
| Bắt đầu Việt Nam | 22/12/2026 00:30:09.137 |
| Kết thúc Việt Nam | 22/12/2026 00:34:39.703 |
| Runtime | 270,566 giây |
| Status | COMPLETED |
| TotalActions | 3 |
| SucceededActions | 3 |
| FailedActions | 0 |
| TimeoutActions | 0 |
| StoppedActions | 0 |
| ErroredActions | 0 |
| RunningActions | 0 |
| WaitingActions | 0 |
| Kết quả | PASS |

Run ID:

wr_08d780d6b7a8bb907275b08fe65cfb74dd695cb58d7967125db8b99fe105efe3

Workflow bắt đầu sau thời điểm dự kiến khoảng 9 giây và hoàn thành cả ba tác vụ.

## 8. Kiểm tra dữ liệu

Kết quả kiểm thử Pipeline:

- Dữ liệu đầu vào: 10100 bản ghi.
- Loại bỏ 100 bản ghi trùng lặp.
- Loại bỏ 133 bản ghi không hợp lệ.
- Dữ liệu đầu ra: 9867 bản ghi.
- Số phân vùng: 12.
- Tỷ lệ giữ lại: 97,69%.

## 9. Cleanup tài nguyên

Sau khi xác minh Scheduled Workflow thực thi thành công với 3/3 actions, nhóm tiến hành xóa các tài nguyên Glue không còn sử dụng.

Đã xóa:
- Workflow và 3 Triggers.
- Raw Crawler và Curated Crawler.
- Glue Job gốc và Glue Job tối ưu.

Kết quả kiểm tra AWS CLI xác nhận Jobs, Crawlers, Workflows và Triggers đều không còn tài nguyên.

S3 Bucket và dữ liệu dự án được giữ lại.

Minh chứng: `../evidence/vinh/72-aws-glue-cleanup-completed.webp`.

## 10. Minh chứng

Thư mục: ../evidence/vinh/.

- Ảnh 00–23: Khôi phục và tích hợp hệ thống.
- Ảnh 24–29: Cấu hình lịch và giám sát.
- Ảnh 34–43: Kiểm tra cấu hình Workflow và Trigger.
- Ảnh 44: Kết quả Scheduled Workflow.
- Ảnh 45–54: Kiểm thử tích hợp và chất lượng dữ liệu.

![Scheduled Workflow](../evidence/vinh/44-scheduled-workflow-execution.png)

## 11. Kết luận

Workflow đã hoàn thành ba lần thực thi, gồm hai lần kiểm thử thủ công và một lần chạy theo lịch.

Cả Raw Crawler, Glue Job và Curated Crawler đều thực thi thành công trong lần chạy theo lịch.

Biểu thức cron được sử dụng cho một thời điểm kiểm thử cụ thể, không phải lịch định kỳ hằng ngày.

## 12. Công cụ hỗ trợ

ChatGPT hỗ trợ hướng dẫn AWS CLI, cấu hình Workflow, phân tích kết quả và trình bày báo cáo.