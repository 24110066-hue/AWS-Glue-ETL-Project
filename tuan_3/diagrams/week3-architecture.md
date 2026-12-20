# TUẦN 3 – SƠ ĐỒ KIẾN TRÚC QUY TRÌNH ETL

## 1. Sơ đồ tổng quan

```text
                 AWS CLOUD (us-east-1)
                          |
                          v
                    AMAZON S3
                          |
                  raw/sales/sales.csv
                          |
                          v
                     RAW CRAWLER
                          |
                          v
                  GLUE DATA CATALOG
                      raw_sales
                          |
                          v
                   GLUE WORKFLOW
                          |
                          v
                     ETL TRIGGER
                          |
                          v
                AWS GLUE JOB (PySpark)
                          |
                 +--------------------+
                 |    XỬ LÝ DỮ LIỆU   |
                 +--------------------+
                          |
                 - Làm sạch dữ liệu
                 - Kiểm tra dữ liệu
                 - Loại bỏ dữ liệu trùng
                 - Loại bỏ dữ liệu lỗi
                 - Phân vùng dữ liệu
                          |
                          v
                  PARQUET + SNAPPY
                          |
                          v
                     CURATED S3
                          |
                          v
                   CURATED CRAWLER
                          |
                          v
                  GLUE DATA CATALOG
                     curated_sales
                          |
                          v
                    AMAZON ATHENA
```

## 2. Các dịch vụ hỗ trợ

- Amazon S3: Lưu trữ dữ liệu đầu vào và đầu ra.
- AWS Glue Crawler: Phát hiện cấu trúc dữ liệu.
- AWS Glue Data Catalog: Quản lý metadata.
- AWS Glue Job: Xử lý dữ liệu bằng PySpark.
- AWS Glue Workflow: Điều phối quy trình ETL.
- AWS Glue Trigger: Kích hoạt các tác vụ tự động.
- Amazon CloudWatch: Giám sát log và hiệu suất.
- AWS IAM: Quản lý quyền truy cập.
- AWS CloudFormation: Quản lý hạ tầng bằng mã.
- Amazon Athena: Truy vấn dữ liệu đầu ra.

## 3. Mô tả luồng dữ liệu

1. Dữ liệu bán hàng CSV được tải lên Amazon S3.
2. Raw Crawler quét dữ liệu và đăng ký bảng raw_sales.
3. Glue Workflow điều phối quy trình xử lý.
4. Glue Job sử dụng PySpark để làm sạch và chuyển đổi dữ liệu.
5. Dữ liệu sau xử lý được lưu dưới dạng Parquet trong thư mục curated/sales.
6. Curated Crawler quét dữ liệu đầu ra và cập nhật bảng curated_sales.
7. Amazon Athena sử dụng metadata từ Glue Data Catalog để truy vấn dữ liệu.

## 4. Cơ chế giám sát và bảo mật

- CloudWatch: Theo dõi log thực thi Glue Job và Crawler.
- IAM: Kiểm soát quyền truy cập tài nguyên AWS.
- S3 Encryption: Mã hóa dữ liệu bằng SSE-S3.
- S3 Block Public Access: Ngăn truy cập công khai.
- CloudFormation: Mô tả và quản lý tài nguyên hạ tầng.