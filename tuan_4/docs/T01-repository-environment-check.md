# TUẦN 4 – T01: KIỂM TRA REPOSITORY VÀ MÔI TRƯỜNG THỰC HIỆN

## 1. Thông tin thực hiện

- **Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- **Nhóm:** Data & Analytics.
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng.
- **Sinh viên thực hiện:** Trần Nguyễn Tân Tiến.
- **MSSV:** 24110061.
- **Mã nhiệm vụ:** T01.
- **Ngày thực hiện:** 27/12/2026.
- **Vai trò:** Kiểm thử và xác minh hệ thống.

## 2. Mục tiêu

- Đồng bộ mã nguồn và tài liệu mới nhất từ GitHub.
- Kiểm tra kết quả triển khai V01–V04 của thành viên Nguyễn Hữu Vinh.
- Xác minh môi trường Python, Java và PySpark.
- Kiểm tra sự tồn tại của các tài nguyên AWS phục vụ kiểm thử tuần 4.
- Đảm bảo môi trường sẵn sàng trước khi thực hiện kiểm thử tổng thể.

## 3. Kiểm tra repository

Repository: https://github.com/24110066-hue/AWS-Glue-ETL-Project

Nhánh làm việc: `main`.

Commit V04 được sử dụng làm cơ sở kiểm thử:

`efdbb09ac170997302d015cec2b789db9c4f8aac`

[Commit V04](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/efdbb09ac170997302d015cec2b789db9c4f8aac)

Trong quá trình đồng bộ, lịch sử commit trên máy cá nhân có sự khác biệt so với GitHub. Sinh viên đã tạo nhánh dự phòng `backup-tien-before-week4-sync`, kiểm tra các thay đổi và đồng bộ nhánh main về phiên bản mới nhất trên GitHub.

Kết quả:

| Hạng mục | Kết quả |
|---|---|
| Branch | main |
| Working tree | Clean |
| Commit chênh lệch | 0 – 0 |
| V04 ancestor check | 0 |
| Báo cáo của Vinh | 3 file Markdown |
| Minh chứng của Vinh | 33 ảnh PNG |
| File SQL tuần 4 | 2 file |

**Đánh giá:** PASS.

**Minh chứng:**

![Repository verification](../evidence/tien/01-repository-verification.png)

## 4. Kiểm tra môi trường Local

Thời điểm kiểm tra: 23:16:52 ngày 27/12/2026 (UTC+7).

| Thành phần | Phiên bản | Trạng thái |
|---|---|---|
| Python | 3.11.9 | PASS |
| Java | OpenJDK Temurin 17.0.21.1 | PASS |
| PySpark | 3.5.4 | PASS |
| Virtual Environment | .venv-week2 | PASS |

Các file Python phục vụ kiểm thử và đối chiếu dữ liệu được xác nhận tồn tại:

- `compare_quality_metrics.py`
- `test_glue_etl.py`
- `test_source_quality.py`
- `test_etl_equivalence.py`
- `test_glue_etl_optimized.py`

Môi trường kiểm thử từ tuần trước vẫn hoạt động, không cần cài đặt lại các công cụ.

**Đánh giá:** PASS.

**Minh chứng:**

![Local environment verification](../evidence/tien/02-local-environment-verification.png)

## 5. Kiểm tra môi trường AWS

Thời điểm kiểm tra:

- UTC: 16:19:30 ngày 27/12/2026.
- Việt Nam: 23:19:30 ngày 27/12/2026.

Thông tin môi trường:

| Thành phần | Giá trị |
|---|---|
| AWS Account ID | 895744494442 |
| Region | us-east-1 |
| Môi trường | AWS Academy Learner Lab |
| Glue Database | retail_etl_db |

### 5.1. CloudFormation Stack

| Stack | Trạng thái |
|---|---|
| retail-etl-week4-stack | CREATE_COMPLETE |

### 5.2. AWS Glue Jobs

- `retail-csv-to-parquet`
- `retail-csv-to-parquet-optimized`

Tổng số: 2 Glue Jobs.

### 5.3. AWS Glue Crawlers

- `retail-raw-crawler`
- `retail-curated-crawler`

Tổng số: 2 Crawlers.

### 5.4. AWS Glue Workflow

- `retail-etl-workflow`

Tổng số: 1 Workflow.

### 5.5. AWS Glue Data Catalog

- `raw_sales`
- `curated_sales`
- `curated_sales_optimized`

Tổng số: 3 bảng.

**Đánh giá:** PASS. Các tài nguyên cần thiết cho những nhiệm vụ kiểm thử tiếp theo đều tồn tại trong môi trường AWS.

**Minh chứng:**

![AWS environment verification](../evidence/tien/03-aws-environment-verification.png)

## 6. Đánh giá và kiểm soát chi phí

Nhiệm vụ T01 chỉ thực hiện kiểm tra repository, môi trường Local và truy vấn thông tin cấu hình tài nguyên AWS.

Không thực hiện:

- Tạo thêm Glue Job hoặc Crawler.
- Khởi chạy Glue Job.
- Khởi chạy Workflow.
- Tạo thêm CloudFormation Stack.
- Xóa tài nguyên đang phục vụ kiểm thử.

Việc sử dụng lại môi trường đã triển khai giúp hạn chế các lần triển khai không cần thiết và giảm nguy cơ phát sinh chi phí.

## 7. Khai báo sử dụng AI

ChatGPT được sử dụng để hỗ trợ hướng dẫn thao tác Git, xây dựng lệnh kiểm tra môi trường, phân tích kết quả và trình bày báo cáo.

Các kết quả kiểm tra được ghi nhận từ Terminal PowerShell và AWS CloudShell trong quá trình thực hiện thực tế.

## 8. Kết luận

Nhiệm vụ T01 hoàn thành với các kết quả kiểm tra đạt yêu cầu. Repository đã được đồng bộ với phiên bản V04, môi trường Python, Java và PySpark hoạt động bình thường, đồng thời các tài nguyên AWS cần thiết đều tồn tại.

Hệ thống sẵn sàng chuyển sang nhiệm vụ T02 – Kiểm thử tổng thể PySpark ETL.

**Trạng thái: COMPLETED – PASS.**