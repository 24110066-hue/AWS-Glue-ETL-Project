# T03 - Kiểm thử dữ liệu bằng AWS Athena

## 1. Thông tin thực hiện

- Sinh viên: Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Ngày thực hiện: 21/12/2026
- Region: us-east-1
- Database: retail_etl_db
- Engine: Athena v3

## 2. Mục tiêu

Kiểm thử độc lập dữ liệu CSV đầu vào và dữ liệu
Parquet đầu ra được lưu trữ thực tế trên Amazon S3.

Xác minh tính chính xác, toàn vẹn và chất lượng dữ liệu
sau khi thực hiện quy trình ETL bằng AWS Glue.

## 3. Phương pháp kiểm thử

Sử dụng AWS Athena để truy vấn dữ liệu thông qua
AWS Glue Data Catalog.

Thực hiện 7 truy vấn SQL để kiểm tra cấu trúc bảng,
số lượng bản ghi, dữ liệu trùng lặp, dữ liệu không
hợp lệ, doanh thu, partition và tỷ lệ giữ lại dữ liệu.

Mã nguồn SQL: ../sql/T03-athena-validation.sql

## 4. Kết quả kiểm thử

| Nội dung | Kết quả | Trạng thái |
|---|---:|---|
| Data Catalog | 2 bảng | PASS |
| Raw CSV | 10100 bản ghi | PASS |
| Curated Parquet | 9867 bản ghi | PASS |
| Unique orders | 9867 | PASS |
| Duplicate rows | 0 | PASS |
| Invalid rows | 0 | PASS |
| Invalid amounts | 0 | PASS |
| Monthly partitions | 12 | PASS |
| Removed rows | 233 | PASS |
| Retention rate | 97.69% | PASS |

## 5. Minh chứng thực hiện

### 5.1. Kiểm tra Data Catalog

- 06-athena-catalog-verification.png

### 5.2. Đối chiếu số lượng bản ghi

- 07-raw-curated-row-count.png
- 07-raw-curated-row-count.csv

### 5.3. Kiểm tra dữ liệu trùng lặp

- 08-duplicate-validation.png
- 08-duplicate-validation.csv

### 5.4. Kiểm tra dữ liệu không hợp lệ

- 09-invalid-data-validation.png
- 09-invalid-data-validation.csv

### 5.5. Kiểm tra tính chính xác của doanh thu

- 010-total-amount-validation.png

### 5.6. Kiểm tra partition theo tháng

- 011-monthly-partition-validation.png
- 011-monthly-partition-validation.csv

### 5.7. Kiểm tra tỷ lệ giữ lại dữ liệu

- 012-data-retention-validation.png
- 012-data-retention-validation.csv

Toàn bộ minh chứng được lưu tại: ../evidence/tien/

## 6. Đánh giá kết quả

Kết quả truy vấn Athena phù hợp với kết quả kiểm thử
PySpark cục bộ trong nhiệm vụ T02.

Từ 10100 bản ghi đầu vào, hệ thống giữ lại 9867
bản ghi hợp lệ và loại bỏ 233 bản ghi.

Dữ liệu Parquet không chứa bản ghi trùng lặp,
dữ liệu không hợp lệ hoặc sai lệch doanh thu
theo các điều kiện đã kiểm thử.

Dữ liệu được phân chia thành 12 nhóm partition
theo năm và tháng, hỗ trợ truy vấn phân tích
bằng AWS Athena.

## 7. Kết luận

Dữ liệu Parquet gốc đáp ứng các tiêu chí kiểm thử
về số lượng, tính duy nhất và chất lượng dữ liệu.

Nhiệm vụ T04 sẽ tiếp tục đối chiếu dữ liệu Parquet
gốc với dữ liệu Parquet sau tối ưu để xác minh
tính tương đương của hai phiên bản ETL.

## 8. Sử dụng AI

AI hỗ trợ xây dựng câu lệnh SQL, hướng dẫn thao tác
và tổng hợp báo cáo.

Sinh viên trực tiếp thực hiện truy vấn, kiểm tra
kết quả và lưu minh chứng trên AWS thực tế.
