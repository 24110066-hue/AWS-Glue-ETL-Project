
# BÁO CÁO DATA QUALITY – TUẦN 2

## 1. Thông tin sinh viên

- Sinh viên: Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Vai trò: Data Quality & Testing
- GVHD: Huỳnh Xuân Phụng

## 2. Mục tiêu

Kiểm tra dữ liệu CSV nguồn, kiểm thử năm nhóm
lỗi, xác minh kết quả PySpark ETL và đánh giá
chất lượng dữ liệu Parquet bằng Amazon Athena.

## 3. Môi trường

- Python 3.11.9
- Java JDK 17
- PySpark 3.5.4
- AWS Learner Lab của trưởng nhóm Nguyễn Hữu Vinh
- Region: us-east-1
- Database: retail_etl_db
- Raw table: raw_sales
- Curated table: curated_sales

Kiểm thử Athena được thực hiện chung trên
môi trường AWS của trưởng nhóm.

## 4. Kết quả đối chiếu

| Chỉ số | CloudWatch | Test nguồn | Athena |
|---|---:|---:|---:|
| Input rows | 10100 | | |
| Duplicates removed | 100 | | N/A |
| Invalid rows removed | 133 | | N/A |
| Trimmed fields | 40 | | N/A |
| Output rows | 9867 | | |
| Removed rows | 233 | | |
| Retention rate | 97.69% | | |

N/A: Không đo trực tiếp trong các truy vấn Athena
đã thực hiện.

## 5. Ba chỉ số Quality

- Tổng bản ghi bị loại: 233.
- Số trường được chuẩn hóa: 40.
- Tỷ lệ dữ liệu giữ lại: 97.69%.

Nguồn số liệu: CloudWatch Logs của Glue Job.

## 6. Minh chứng

- [Test CSV](../evidence/10-source-tests.png)
- [Test PySpark](../evidence/15-pyspark-tests.png)
- [Athena Quality](../evidence/08-athena-quality.png)
- [Partitions](../evidence/09-athena-partitions.png)
- [Partition validation](../evidence/09-athena-partitions-02.png)
- [Duplicates](../evidence/17-athena-duplicates.png)
- [Invalid records](../evidence/18-athena-invalid-records.png)
- [Quality Metrics](../evidence/16-data-quality-metrics.png)
- [SQL](../sql/quality_checks.sql)

## 7. Khai báo AI

ChatGPT hỗ trợ xây dựng mã kiểm thử,
truy vấn SQL và cấu trúc báo cáo.
Sinh viên trực tiếp rà soát, thực thi,
đối chiếu kết quả, lưu minh chứng và commit.

## 8. Kết luận

Cập nhật theo kết quả kiểm thử thực tế.
