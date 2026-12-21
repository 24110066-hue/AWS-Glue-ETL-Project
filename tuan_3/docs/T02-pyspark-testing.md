# T02 - Kiểm thử PySpark và chất lượng dữ liệu

## 1. Thông tin thực hiện

- Sinh viên: Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Ngày thực hiện: 21/12/2026
- Python: 3.11.9
- Java: OpenJDK 17
- PySpark: 3.5.4
- Môi trường: Local Windows

## 2. Mục tiêu

Kiểm thử độc lập mã nguồn ETL gốc và mã nguồn tối ưu
nhằm xác nhận tính chính xác, toàn vẹn và tương đương
của dữ liệu sau quá trình Transform.

## 3. Phương pháp kiểm thử

- Kiểm tra chất lượng dữ liệu CSV đầu vào.
- Chạy lại bộ kiểm thử PySpark tuần 2.
- Kiểm thử hồi quy trên mã nguồn ETL tối ưu.
- Đối chiếu toàn bộ dữ liệu bằng exceptAll hai chiều.
- Kiểm tra schema, doanh thu, mã đơn hàng và partition.

## 4. Kết quả kiểm thử

| Bộ kiểm thử | Số test PASS | Thời gian |
|---|---:|---:|
| Source Quality | 9/9 | 0.040s |
| PySpark gốc | 11/11 | 26.964s |
| PySpark tối ưu | 11/11 | 14.417s |
| Data Equivalence | 12/12 | 11.094s |
| Tổng cộng | 43/43 | 52.515s |

## 5. Đối chiếu chất lượng dữ liệu

| Chỉ số | ETL gốc | ETL tối ưu |
|---|---:|---:|
| Input rows | 10100 | 10100 |
| Duplicates removed | 100 | 100 |
| After dedup rows | 10000 | 10000 |
| Conflict rows removed | 0 | 0 |
| Invalid rows removed | 133 | 133 |
| Trimmed fields | 40 | 40 |
| Output rows | 9867 | 9867 |
| Removed rows | 233 | 233 |
| Retention rate | 97.69% | 97.69% |

## 6. Kết quả kiểm tra tính toàn vẹn

- Mã đơn hàng duy nhất: 9867.
- Doanh thu không hợp lệ: 0.
- Partition không hợp lệ: 0.
- Số partition logic: 12.
- Schema giữa hai phiên bản: giống nhau.
- Số bản ghi khác biệt hai chiều: 0.

## 7. Minh chứng

- evidence/tien/01-local-environment-a.png
- evidence/tien/01-local-environment-b.png
- evidence/tien/02-source-quality-tests.png
- evidence/tien/03-baseline-pyspark-tests.png
- evidence/tien/04-optimized-pyspark-tests.png
- evidence/tien/05-full-data-equivalence-a.png
- evidence/tien/05-full-data-equivalence-b.png
- evidence/tien/T02-source-quality-results.txt
- evidence/tien/T02-baseline-pyspark-results.txt
- evidence/tien/T02-optimized-pyspark-results.txt
- evidence/tien/T02-equivalence-results.txt

## 8. Kết luận

Toàn bộ 43 bài kiểm thử đều thành công.
Hai phiên bản ETL cho kết quả Transform tương đương.

Các cảnh báo Hadoop và socket trên Windows không
làm thất bại bài kiểm thử.

Kết quả chưa xác nhận trực tiếp dữ liệu Parquet trên S3.
Việc kiểm thử dữ liệu lưu trữ thực tế được thực hiện
trong T03 và T04 bằng AWS Athena.

Thời gian chạy test cục bộ không đại diện cho
hiệu suất thực tế của AWS Glue.

## 9. Sử dụng AI

AI hỗ trợ xây dựng mã kiểm thử, hướng dẫn thao tác
và tổng hợp báo cáo. Sinh viên trực tiếp thực hiện
kiểm thử và xác minh kết quả.

