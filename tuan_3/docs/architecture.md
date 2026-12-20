# TUẦN 3 – KIẾN TRÚC HỆ THỐNG ETL

## 1. Tổng quan dự án

**Tên đề tài:** Xây dựng quy trình ETL sử dụng AWS Glue Job (PySpark) để chuyển đổi dữ liệu CSV sang Parquet.

**Khu vực AWS:** us-east-1

**Thành viên nhóm:**
- 24110066 – Nguyễn Hữu Vinh (Trưởng nhóm).
- 24110061 – Trần Nguyễn Tân Tiến.

### Mục tiêu dự án

- Xây dựng quy trình ETL sử dụng dịch vụ AWS Glue.
- Chuyển đổi dữ liệu bán hàng từ định dạng CSV sang Parquet.
- Làm sạch và kiểm tra chất lượng dữ liệu.
- Loại bỏ dữ liệu trùng lặp và dữ liệu không hợp lệ.
- Phân vùng dữ liệu đầu ra nhằm tối ưu khả năng truy vấn.
- Tự động hóa quy trình ETL bằng AWS Glue Workflow.
- Theo dõi hoạt động và hiệu suất bằng Amazon CloudWatch.

## 2. Các dịch vụ AWS sử dụng

| Dịch vụ | Chức năng |
|---|---|
| Amazon S3 | Lưu trữ dữ liệu đầu vào và đầu ra |
| AWS Glue Crawler | Phát hiện cấu trúc và kiểu dữ liệu |
| AWS Glue Data Catalog | Quản lý metadata và bảng dữ liệu |
| AWS Glue Job | Thực thi chương trình ETL bằng PySpark |
| AWS Glue Workflow | Điều phối quy trình ETL |
| AWS Glue Trigger | Kích hoạt các tác vụ tự động |
| Amazon CloudWatch | Theo dõi log và hiệu suất |
| AWS CloudFormation | Quản lý hạ tầng bằng mã |
| Amazon Athena | Truy vấn dữ liệu Parquet |

## 3. Kiến trúc dữ liệu

### 3.1. Dữ liệu đầu vào

Đường dẫn dữ liệu:

`s3://aws-glue-etl-24110066-24110061/raw/sales/sales.csv`

- Định dạng: CSV.
- Tổng số bản ghi đầu vào: 10.100.
- Dữ liệu thuộc lĩnh vực bán hàng bán lẻ.

### 3.2. Quy trình xử lý ETL

AWS Glue Job sử dụng PySpark để thực hiện các công việc:

1. Đọc dữ liệu CSV từ Amazon S3.
2. Chuẩn hóa và loại bỏ khoảng trắng không cần thiết.
3. Kiểm tra các trường dữ liệu bắt buộc.
4. Loại bỏ các bản ghi không hợp lệ.
5. Phát hiện và loại bỏ bản ghi trùng lặp.
6. Phân vùng dữ liệu theo năm và tháng.
7. Chuyển đổi dữ liệu sang định dạng Parquet.
8. Kiểm tra tính hợp lệ của dữ liệu đầu ra.

### 3.3. Dữ liệu đầu ra

Đường dẫn:

`s3://aws-glue-etl-24110066-24110061/curated/sales/`

- Định dạng: Parquet.
- Phương thức nén: Snappy.
- Tổng số bản ghi đầu ra: 9.867.
- Số lượng phân vùng: 12.

### 3.4. Kết quả kiểm tra chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Tổng bản ghi đầu vào | 10.100 |
| Bản ghi sau khi loại trùng | 10.000 |
| Bản ghi trùng lặp đã loại bỏ | 100 |
| Bản ghi không hợp lệ đã loại bỏ | 133 |
| Tổng bản ghi đầu ra | 9.867 |
| Tỷ lệ dữ liệu được giữ lại | 97,69% |

## 4. Kiến trúc AWS Glue Workflow

Tên Workflow: `retail-etl-workflow`

Quy trình hoạt động:

1. Scheduled Trigger kích hoạt quy trình theo lịch đã cấu hình.
2. Raw Crawler quét dữ liệu CSV trong thư mục raw/sales.
3. AWS Glue Data Catalog đăng ký bảng raw_sales.
4. Conditional Trigger kiểm tra trạng thái Raw Crawler. Nếu thành công, Glue Job được kích hoạt.
5. Glue Job retail-csv-to-parquet thực hiện xử lý và chuyển đổi dữ liệu.
6. Khi Glue Job hoàn thành thành công, Curated Trigger kích hoạt Curated Crawler.
7. Curated Crawler quét dữ liệu Parquet và cập nhật bảng curated_sales trong Glue Data Catalog.

## 5. AWS Glue Data Catalog

Tên Database: `retail_etl_db`

Các bảng dữ liệu:

- `raw_sales`: Lưu metadata của dữ liệu CSV đầu vào.
- `curated_sales`: Lưu metadata của dữ liệu Parquet sau xử lý.

Kết quả:
- Có 2 bảng dữ liệu.
- Bảng curated_sales có 12 phân vùng.
- Dữ liệu đầu ra được đăng ký trong Glue Data Catalog.
- Có thể sử dụng Amazon Athena để truy vấn dữ liệu.

## 6. Kiến trúc bảo mật

### 6.1. Bảo mật Amazon S3

- Bật Block Public Access để ngăn truy cập công khai.
- Sử dụng mã hóa phía máy chủ SSE-S3 với thuật toán AES256.
- Gắn thẻ Project và Owner để quản lý tài nguyên.
- Tách riêng thư mục dữ liệu đầu vào, đầu ra, mã nguồn và dữ liệu tạm thời.

### 6.2. Quản lý quyền IAM

Các tài nguyên sử dụng IAM Role:

- Glue Job: LabRole.
- Raw Crawler: LabRole.
- Curated Crawler: LabRole.

IAM Role cung cấp quyền cần thiết để các dịch vụ AWS Glue truy cập và xử lý dữ liệu trên Amazon S3.

## 7. Giám sát và hiệu suất

Amazon CloudWatch được sử dụng để lưu trữ và theo dõi log thực thi AWS Glue.

### Kết quả hiệu suất

| Chỉ tiêu | Lần chạy 1 | Lần chạy 2 |
|---|---:|---:|
| Trạng thái | SUCCEEDED | SUCCEEDED |
| Thời gian chạy | 120 giây | 123 giây |
| DPUSeconds | 240 | 246 |
| Worker Type | G.1X | G.1X |
| Số lượng Worker | 2 | 2 |

Các thông tin trên được sử dụng để đánh giá hiệu suất xử lý và tài nguyên