
# BÁO CÁO KIỂM THỬ TUẦN 2

## 1. Sinh viên thực hiện

- Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Đề tài: ETL Pipeline with AWS Glue (PySpark)

## 2. Kiểm thử CSV nguồn

- [Mã test](../tests/test_source_quality.py)
- [Minh chứng](../evidence/10-source-tests.png)

| Nội dung | Kỳ vọng | Thực tế | Trạng thái |
|---|---:|---:|---|
| Tổng bản ghi | 10100 | | |
| Dòng trùng | 100 | | |
| Thiếu product | 100 | | |
| Quantity âm | 66 | | |
| Thiếu unit_price | 50 | | |
| Trimmed fields | 40 | | |
| Invalid rows | 133 | | |
| Valid rows | 9867 | | |

## 3. Kiểm thử PySpark

- [Mã test](../tests/test_glue_etl.py)
- [Minh chứng](../evidence/15-pyspark-tests.png)

| Test case | Kết quả |
|---|---|
| TC01 - Missing product | PASS |
| TC02 - Negative quantity | PASS |
| TC03 - Missing price | PASS |
| TC04 - Trim city | PASS |
| TC05 - Duplicates | PASS |
| TC06 - Valid rows | PASS |
| TC07 - Total amount | PASS |
| TC08 - Partition columns | PASS |
| TC09 - Data types | PASS |
| TC10 - Quality metrics | PASS |
| TC11 - Invalid types and conflicts | PASS |

Tổng số test: 11.
Số test đạt: 11.
Số test thất bại: 0.
Thời gian lần chạy đã xác nhận: 14.028 giây.

## 4. Kiểm thử Athena

| Nội dung | Kỳ vọng | Thực tế | Trạng thái |
|---|---:|---:|---|
| Raw rows | 10100 | | |
| Curated rows | 9867 | | |
| Unique orders | 9867 | | |
| Duplicates | 0 | | |
| Missing product | 0 | | |
| Invalid quantity | 0 | | |
| Invalid price | 0 | | |
| Invalid city | 0 | | |
| Invalid total amount | 0 | | |
| Other invalid fields | 0 | | |
| Number of partitions | 12 | | |
| Invalid partitions | 0 | | |

## 5. Minh chứng

- [Athena Quality](../evidence/08-athena-quality.png)
- [Athena Partitions](../evidence/09-athena-partitions.png)
- [Partition validation](../evidence/09-athena-partitions-02.png)
- [Duplicate check](../evidence/17-athena-duplicates.png)
- [Invalid records](../evidence/18-athena-invalid-records.png)
- [Quality Metrics](../evidence/16-data-quality-metrics.png)

## 6. Tổng hợp

- Kết quả kiểm thử CSV:
- Kết quả kiểm thử PySpark: 11/11 PASS.
- Kết quả kiểm thử Athena:
- Kết quả đối chiếu CloudWatch:
- Lỗi còn tồn tại:

## 7. Khai báo AI

ChatGPT hỗ trợ xây dựng mã kiểm thử,
câu lệnh SQL và mẫu báo cáo.

## 8. Kết luận

Cập nhật theo kết quả thực tế sau kiểm thử.
