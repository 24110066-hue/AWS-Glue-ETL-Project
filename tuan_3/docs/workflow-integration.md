# Tuần 3 – Tích hợp và tự động hóa Workflow

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

## 1. Mục tiêu
Khôi phục môi trường tuần 2 và tích hợp các thành phần ETL thành một quy trình tự động trên AWS Glue tại us-east-1.

## 2. Triển khai
- Khôi phục bucket `aws-glue-etl-24110066-24110061`, database `retail_etl_db`, dữ liệu CSV và script ETL.
- Tạo `retail-raw-crawler`, job `retail-csv-to-parquet` và `retail-curated-crawler`.
- Job sử dụng Glue 5.0, 2 worker G.1X, STANDARD, concurrency 1, timeout 15 phút, LabRole.
- Tạo workflow `retail-etl-workflow` với ba trigger:

| Trigger | Loại | Điều kiện / tác vụ |
|---|---|---|
| retail-scheduled-trigger | Scheduled | Khởi động raw crawler theo lịch |
| retail-etl-trigger | Conditional | Raw crawler SUCCEEDED → Glue Job |
| retail-curated-trigger | Conditional | Glue Job SUCCEEDED → curated crawler |

```mermaid
flowchart TD
 A[Scheduled Trigger] --> B[Raw Crawler]
 B -->|SUCCEEDED| C[ETL Trigger]
 C --> D[Glue Job PySpark]
 D -->|SUCCEEDED| E[Curated Trigger]
 E --> F[Curated Crawler]
 F --> G[Glue Data Catalog]
```

Luồng dữ liệu: S3 raw CSV → Glue Job → S3 curated Parquet; crawler đọc metadata và cập nhật Data Catalog, không trực tiếp chuyển đổi dữ liệu.

## 3. Kiểm thử
Hai lần chạy workflow thủ công đã COMPLETED. Lần kiểm thử tích hợp sau có 3/3 thành phần thành công, run ID `wr_1a3b1ef4af54ce0379a08936fd4d9d2e633f6e5f4cfab35ecc53a103fb3d4e60`. Job tương ứng chạy 204 giây, tiêu thụ 409 DPU-seconds. Đầu ra có 9.867 dòng hợp lệ và 12 partition tháng.

## 4. Lịch chạy
Cron `cron(30 17 21 12 ? 2026)` tương ứng 17:30 UTC ngày 21/12/2026, tức 00:30 ngày 22/12/2026 giờ Việt Nam. Trigger đã ACTIVATED; chưa xác nhận workflow thực sự chạy theo lịch. Cần kiểm tra run history và bổ sung minh chứng 44 sau thời điểm trên nếu có kết quả.

## 5. Minh chứng
Thư mục `../evidence/vinh/`: nhóm ảnh 00–23 (khôi phục và tích hợp), 24–29 (lịch và giám sát), 39–43 (xác minh cấu hình), 45–54 (kiểm thử). Ảnh 44 chưa có.
