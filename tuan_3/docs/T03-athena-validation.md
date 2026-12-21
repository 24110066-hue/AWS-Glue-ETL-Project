# TUẦN 3 – KIỂM THỬ DỮ LIỆU BẰNG AMAZON ATHENA

**Người thực hiện:** Trần Nguyễn Tân Tiến – 24110061

**Mã nhiệm vụ:** T03

## 1. Mục tiêu

Sử dụng Amazon Athena để kiểm tra dữ liệu thực tế được lưu trữ trên Amazon S3 và đăng ký trong AWS Glue Data Catalog.

Đối chiếu dữ liệu CSV đầu vào với dữ liệu Parquet sau xử lý ETL.

## 2. Môi trường kiểm thử

- AWS Region: us-east-1.
- Database: retail_etl_db.
- Bảng đầu vào: raw_sales.
- Bảng đầu ra: curated_sales.
- Công cụ truy vấn: Amazon Athena.

File SQL:

[T03-athena-validation.sql](../sql/T03-athena-validation.sql)

## 3. Kiểm tra Data Catalog

Hai bảng dữ liệu chính được sử dụng:

| Bảng | Định dạng | Chức năng |
|---|---|---|
| raw_sales | CSV | Dữ liệu đầu vào |
| curated_sales | Parquet | Dữ liệu sau ETL |

## 4. Kiểm tra số lượng bản ghi

| Chỉ tiêu | Kết quả |
|---|---:|
| Raw records | 10100 |
| Curated records | 9867 |
| Removed records | 233 |

Số bản ghi bị loại bỏ phù hợp với kết quả xử lý ETL:

100 bản ghi trùng lặp + 133 bản ghi không hợp lệ = 233 bản ghi.

## 5. Kiểm tra dữ liệu trùng lặp

| Chỉ tiêu | Kết quả |
|---|---:|
| Tổng số bản ghi | 9867 |
| Số order_id duy nhất | 9867 |
| Số bản ghi trùng lặp | 0 |

Kết quả: PASS.

## 6. Kiểm tra dữ liệu không hợp lệ

Các trường hợp được kiểm tra:

- order_id bị thiếu.
- order_date bị thiếu.
- product bị thiếu hoặc rỗng.
- category bị thiếu.
- city bị thiếu.
- quantity không hợp lệ.
- unit_price không hợp lệ.

Số bản ghi không hợp lệ sau ETL: 0.

Kết quả: PASS.

## 7. Kiểm tra total_amount

Điều kiện:

total_amount = quantity × unit_price.

Số bản ghi có total_amount không hợp lệ: 0.

Kết quả: PASS.

## 8. Kiểm tra phân vùng

Dữ liệu Parquet được phân vùng theo year và month.

Kết quả truy vấn ghi nhận 12 nhóm dữ liệu theo tháng trong năm 2026.

Kết quả: PASS.

## 9. Tỷ lệ giữ lại dữ liệu

Retention rate = 9867 / 10100 × 100.

Kết quả: 97,69%.

Tỷ lệ này phù hợp với thống kê QUALITY_METRICS trong CloudWatch.

## 10. Tổng hợp kết quả

| Nội dung kiểm thử | Kết quả |
|---|---|
| Data Catalog | PASS |
| Raw và Curated row count | PASS |
| Duplicate validation | PASS |
| Invalid data validation | PASS |
| Total amount validation | PASS |
| Monthly partition validation | PASS |
| Data retention validation | PASS |

## 11. Minh chứng

![Row Count](../evidence/tien/07-raw-curated-row-count.png)

![Duplicate Validation](../evidence/tien/08-duplicate-validation.png)

![Invalid Data](../evidence/tien/09-invalid-data-validation.png)

![Monthly Partition](../evidence/tien/011-monthly-partition-validation.png)

Các file CSV kết quả:

- [Row Count](../evidence/tien/07-raw-curated-row-count.csv)
- [Duplicate Validation](../evidence/tien/08-duplicate-validation.csv)
- [Invalid Data](../evidence/tien/09-invalid-data-validation.csv)
- [Monthly Partition](../evidence/tien/011-monthly-partition-validation.csv)
- [Data Retention](../evidence/tien/012-data-retention-validation.csv)

## 12. Kết luận

Dữ liệu Parquet sau ETL có 9867 bản ghi hợp lệ, không còn order_id trùng lặp và không phát hiện sai lệch total_amount trong các kiểm tra đã thực hiện.

Kết quả Athena nhất quán với kết quả kiểm thử PySpark và CloudWatch.

## 13. Công cụ hỗ trợ

ChatGPT hỗ trợ xây dựng câu lệnh SQL, hướng dẫn kiểm thử và trình bày báo cáo.