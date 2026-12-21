# TUẦN 3 – KIẾN TRÚC HỆ THỐNG ETL

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

## 1. Tổng quan

Hệ thống xây dựng quy trình ETL trên AWS Glue sử dụng PySpark để chuyển đổi dữ liệu bán hàng từ CSV sang Parquet.

Môi trường triển khai:

- AWS Academy Learner Lab.
- Region: us-east-1.
- Glue Version: 5.0.
- Worker Type: G.1X.
- Number of Workers: 2.
- IAM Role: LabRole.

## 2. Sơ đồ kiến trúc

![Kiến trúc hệ thống AWS ETL](../diagrams/week3-architecture.png)

File thiết kế: [week3-architecture.drawio](../diagrams/week3-architecture.drawio).

## 3. Các dịch vụ sử dụng

| Dịch vụ | Chức năng |
|---|---|
| Amazon S3 | Lưu trữ dữ liệu và mã nguồn |
| AWS Glue Crawler | Phát hiện cấu trúc dữ liệu |
| AWS Glue Data Catalog | Quản lý metadata |
| AWS Glue Job | Xử lý ETL bằng PySpark |
| AWS Glue Workflow | Điều phối các thành phần ETL |
| AWS Glue Trigger | Kích hoạt tác vụ theo lịch và điều kiện |
| Amazon Athena | Truy vấn dữ liệu bằng SQL |
| Amazon CloudWatch | Giám sát log và hoạt động |
| AWS IAM | Cung cấp quyền truy cập tài nguyên |
| AWS CloudFormation | Mô tả cấu hình hạ tầng bằng mã |

## 4. Kiến trúc lưu trữ

Tên bucket:

aws-glue-etl-24110066-24110061

| Thư mục | Chức năng |
|---|---|
| raw/sales/ | Lưu CSV đầu vào |
| curated/sales/ | Lưu Parquet đầu ra chính |
| scripts/ | Lưu script PySpark |
| temp/ | Lưu dữ liệu tạm |
| athena-results/ | Lưu kết quả truy vấn |
| experimental/curated/sales/ | Lưu kết quả tối ưu thử nghiệm |

Dữ liệu đầu vào:

s3://aws-glue-etl-24110066-24110061/raw/sales/sales.csv

Dữ liệu đầu ra:

s3://aws-glue-etl-24110066-24110061/curated/sales/

## 5. Quy trình ETL

### 5.1. Extract

Glue Job đọc dữ liệu CSV từ Amazon S3.

Raw Crawler quét cấu trúc dữ liệu và cập nhật bảng raw_sales trong Glue Data Catalog.

### 5.2. Transform

PySpark thực hiện:

1. Chuẩn hóa dữ liệu và khoảng trắng.
2. Kiểm tra các trường bắt buộc.
3. Phát hiện và loại bỏ bản ghi trùng lặp.
4. Loại bỏ bản ghi không hợp lệ.
5. Tính total_amount từ quantity và unit_price.
6. Tạo cột phân vùng year và month.
7. Kiểm tra chất lượng dữ liệu.

### 5.3. Load

Dữ liệu hợp lệ được ghi vào Amazon S3 dưới định dạng Parquet, sử dụng Snappy Compression và phân vùng theo năm, tháng.

Curated Crawler quét dữ liệu đầu ra và cập nhật bảng curated_sales.

Crawler chỉ quản lý metadata, không trực tiếp chuyển đổi CSV thành Parquet.

## 6. Kiến trúc Workflow

Workflow: retail-etl-workflow.

| Thành phần | Chức năng |
|---|---|
| retail-scheduled-trigger | Kích hoạt Raw Crawler theo lịch |
| retail-raw-crawler | Quét dữ liệu CSV |
| retail-etl-trigger | Kích hoạt Job khi Raw Crawler thành công |
| retail-csv-to-parquet | Xử lý ETL |
| retail-curated-trigger | Kích hoạt Curated Crawler khi Job thành công |
| retail-curated-crawler | Cập nhật metadata Parquet |

Luồng điều phối:

Scheduled Trigger → Raw Crawler → ETL Trigger → Glue Job → Curated Trigger → Curated Crawler.

Workflow giới hạn một lần thực thi đồng thời.

## 7. Glue Data Catalog và Athena

Database: retail_etl_db.

Các bảng chính:

- raw_sales: metadata dữ liệu CSV.
- curated_sales: metadata dữ liệu Parquet.

Bảng thử nghiệm:

- curated_sales_optimized: phục vụ kiểm thử nhánh tối ưu.

Athena được sử dụng để đối chiếu số bản ghi, dữ liệu trùng lặp, tổng doanh thu, phân vùng và tính tương đương dữ liệu.

## 8. Kết quả chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Input records | 10100 |
| Duplicates removed | 100 |
| Records after deduplication | 10000 |
| Invalid records removed | 133 |
| Output records | 9867 |
| Unique orders | 9867 |
| Retention rate | 97,69% |
| Partitions | 12 |

## 9. Kiến trúc bảo mật

- S3 Block Public Access được bật.
- Mã hóa SSE-S3 sử dụng AES256.
- Object Ownership: Bucket owner enforced.
- Sử dụng LabRole có sẵn của Learner Lab.
- Không tạo IAM user hoặc role mới.
- Quản lý tài nguyên bằng thẻ Project và Owner.
- Không lưu thông tin xác thực AWS trong repository.

Việc sử dụng LabRole không đồng nghĩa với việc đã chứng minh nguyên tắc quyền tối thiểu.

## 10. Giám sát hệ thống

CloudWatch được sử dụng để kiểm tra log thực thi Glue Job và các chỉ số chất lượng dữ liệu.

Các mốc log:

- FIXTURE_TEST.
- ETL_START.
- QUALITY_METRICS.
- PARQUET_VALIDATION.
- ETL_COMPLETE.

Runtime và DPU Consumption được sử dụng để đánh giá hiệu suất và ước tính chi phí.

## 11. Kiểm thử tự động hóa

Scheduled Trigger sử dụng biểu thức:

cron(30 17 21 12 ? 2026)

Kết quả thực tế theo giờ Việt Nam:

| Thông số | Kết quả |
|---|---|
| Lịch dự kiến | 00:30 ngày 22/12/2026 |
| Bắt đầu | 00:30:09.137 |
| Kết thúc | 00:34:39.703 |
| Runtime | 270,566 giây |
| Status | COMPLETED |
| SucceededActions | 3/3 |
| FailedActions | 0 |
| Kết quả | PASS |

![Scheduled Workflow](../evidence/vinh/44-scheduled-workflow-execution.png)

## 12. Kiến trúc thử nghiệm tối ưu

Job thử nghiệm: retail-csv-to-parquet-optimized.

Phương pháp: sử dụng coalesce(1) trước khi ghi Parquet.

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| File Parquet | 96 | 12 |
| Storage (byte) | 383138 | 136181 |
| Records | 9867 | 9867 |
| Partitions | 12 | 12 |

Nhánh thử nghiệm lưu dữ liệu riêng, không ghi đè đầu ra của Workflow chính.

## 13. Infrastructure as Code

Template: [glue-workflow.yaml](../infra/glue-workflow.yaml).

Template mô tả Workflow và ba Trigger, tham chiếu các crawler và job đã tồn tại.

- cfn-lint: PASS.
- CloudFormation validate-template: PASS.
- CloudFormation stack: Chưa triển khai.

## 14. Kết luận

Kiến trúc đã tích hợp các thành phần lưu trữ, xử lý dữ liệu, quản lý metadata, truy vấn, bảo mật, giám sát và điều phối tự động.

Workflow đã được kiểm thử thành công theo lịch. Nhánh tối ưu Parquet giảm số lượng file và dung lượng lưu trữ trên tập dữ liệu thử nghiệm.

Khả năng mở rộng và hiệu suất trên dữ liệu lớn cần được đánh giá thêm.