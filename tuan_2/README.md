# WEEK 2 – CORE IMPLEMENTATION AND TESTING

**ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet**

## 1. Thông tin đề tài

| Nội dung | Thông tin |
|---|---|
| Môn học | Cloud Computing |
| Lớp học phần | CLCO332779 |
| Giảng viên hướng dẫn | Huỳnh Xuân Phụng |
| Học kỳ | HK1 – Năm học 2026–2027 |
| Nhóm đề tài | Data & Analytics |
| Môi trường | AWS Academy Learner Lab |
| AWS Region | `us-east-1` (N. Virginia) |
| Repository | [AWS-Glue-ETL-Project](https://github.com/24110066-hue/AWS-Glue-ETL-Project) |

### Thành viên

| MSSV | Họ và tên | Vai trò tuần 2 |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – AWS Infrastructure, ETL Development, Cleanup |
| 24110061 | Trần Nguyễn Tân Tiến | Data Quality, Testing, Athena Validation |

## 2. Mục tiêu tuần 2

> Implement the core features on AWS and test each component.

Tiếp nối kết quả thiết kế dữ liệu và xây dựng nền tảng của tuần 1, nhóm triển khai các thành phần cốt lõi của pipeline, chạy Glue Job thực tế, kiểm thử từng thành phần và đánh giá chất lượng dữ liệu đầu ra.

Ba yêu cầu trọng tâm theo góp ý của giảng viên:

- Glue Job PySpark chạy thành công, đọc CSV, xử lý 5 nhóm lỗi và ghi Parquet lên S3; có minh chứng Glue Console và CloudWatch Logs.
- Cả hai thành viên có commit riêng trên repository; Tiến bổ sung phần kiểm chứng dữ liệu nguồn và bộ kiểm thử.
- Xây dựng bộ test và đo 2–3 chỉ số Data Quality thực tế.

## 3. Kiến trúc triển khai

```mermaid
flowchart TD
    A[CSV nguồn - 10100 bản ghi] --> B[Amazon S3 - raw/sales/]
    B --> C[Raw Crawler]
    C --> D[Glue Data Catalog - raw_sales]
    B --> E[AWS Glue Job - PySpark]
    E --> F[Chuẩn hóa, loại trùng, lọc lỗi]
    F --> G[S3 - Curated Parquet]
    G --> I[Curated Crawler]
    I --> J[Glue Data Catalog - curated_sales]
    E --> H[CloudWatch Logs - Quality Metrics]
    D --> K[Amazon Athena]
    J --> K
    K --> L[Kiểm thử và phân tích dữ liệu]
    H --> L
```

Parquet được nén Snappy, phân vùng theo `year/month`. Tuần 2 chạy các thành phần riêng biệt; Glue Workflow, Trigger và Schedule được dành cho tuần 3.

## 4. Công việc của Nguyễn Hữu Vinh – 24110066

| Hạng mục | Công việc và kết quả |
|---|---|
| Nền tảng AWS | Khôi phục S3 Bucket, kiểm tra LabRole, cấu hình Block Public Access, SSE-S3, Glue Database và Tags |
| Dữ liệu và script | Upload `sales.csv` từ tuần 1 và `glue_etl.py` lên S3 |
| Raw Crawler | Tạo bảng `raw_sales` trong Glue Data Catalog |
| Phát triển ETL | Xây dựng logic PySpark đọc CSV, chuẩn hóa chuỗi, loại trùng, kiểm tra dữ liệu, tính thành tiền và tạo partition |
| Thực thi Glue Job | Chạy thành công `retail-csv-to-parquet` trên AWS Learner Lab |
| CloudWatch | Ghi log kiểm thử, Data Quality Metrics và xác minh Parquet |
| Curated Crawler | Tạo bảng `curated_sales`, kiểm tra schema và 12 partition |
| Báo cáo | Lưu cấu hình, metadata, log, kết quả runtime và minh chứng AWS |
| Bàn giao và cleanup | Bàn giao pipeline cho Tiến kiểm thử; xóa các tài nguyên S3 và Glue sau khi kết quả được sao lưu |

### 4.1. Xử lý năm nhóm lỗi

| STT | Nhóm lỗi | Cách xử lý |
|---:|---|---|
| 1 | Thiếu `product` | Loại bản ghi không hợp lệ |
| 2 | `quantity` âm | Loại bản ghi có số lượng không hợp lệ |
| 3 | Thiếu `unit_price` | Loại bản ghi không hợp lệ |
| 4 | Khoảng trắng thừa | Chuẩn hóa chuỗi bằng `trim` |
| 5 | Bản ghi trùng lặp | Loại các bản sao sau chuẩn hóa |

ETL còn kiểm tra `order_id` xung đột, ngày tháng, kiểu dữ liệu và tính `total_amount = quantity × unit_price`. Các nhóm lỗi có thể chồng lấp trên cùng một bản ghi, nên không cộng trực tiếp số lỗi riêng lẻ để tính số bản ghi không hợp lệ.

**Mã nguồn:** [glue_etl.py](scripts/glue_etl.py) · [Tài liệu triển khai](docs/trien_khai_glue_etl.md)

### 4.2. Cấu hình Glue Job

| Thuộc tính | Giá trị |
|---|---|
| Job name | `retail-csv-to-parquet` |
| Glue version | 5.0 |
| Framework | Spark / PySpark |
| IAM Role | `LabRole` |
| Worker type | G.1X |
| Workers | 2 |
| Max concurrency | 1 |
| Timeout | 15 phút |
| Execution class | STANDARD |
| Input | CSV |
| Output | Parquet, Snappy |
| Partition keys | `year`, `month` |

### 4.3. Kết quả thực thi trên AWS

| Chỉ số | Kết quả thực tế |
|---|---:|
| Ngày chạy (giờ Việt Nam) | 12/12/2026 |
| Job Run State | **SUCCEEDED** |
| Execution time | 119 giây |
| DPU Hours | 0.066389 |
| Input rows | 10.100 |
| Output rows | 9.867 |
| Partitions | 12 tháng của năm 2026 |
| FIXTURE_TEST | PASS – 5 nhóm lỗi |
| PARQUET_VALIDATION | PASS |
| ETL_COMPLETE | Hoàn thành |

Run ID: `jr_c27e6b100fc550e61e04188b138973ef35b669dc0dfcd29c15b137ae090bad22`

Nguồn: [Glue Job Run](evidence/job-run.json), [CloudWatch Logs](evidence/cloudwatch-output.json), [Runtime và DPU](docs/runtime_dpu.md).

## 5. Công việc của Trần Nguyễn Tân Tiến – 24110061

| Hạng mục | Công việc và kết quả |
|---|---|
| Môi trường kiểm thử | Python 3.11.9, Java 17, PySpark 3.5.4, virtual environment và Git cá nhân |
| CSV nguồn | Rà soát thiết kế và kiểm chứng dữ liệu tuần 1 bằng bộ test Python độc lập |
| PySpark | Xây dựng và chạy 11 bài unit test cho logic ETL, kiểm tra cả trường hợp dữ liệu sai và ID xung đột |
| Athena | Viết SQL kiểm thử CSV/Parquet, trùng lặp, dữ liệu lỗi, thành tiền và partition |
| Phân tích nghiệp vụ | Truy vấn doanh thu theo category và theo tháng |
| Data Quality | Đối chiếu kết quả kiểm thử nguồn, CloudWatch và Athena |
| Tài liệu | Hoàn thiện báo cáo Data Quality, test report, ảnh và CSV kết quả truy vấn |
| GitHub | Push hai commit riêng bằng tài khoản của Tiến |

Do Learner Lab của hai thành viên thuộc hai AWS Account khác nhau, kiểm thử Athena được thực hiện chung trên môi trường AWS của trưởng nhóm Vinh. Tiến phụ trách các truy vấn SQL, kiểm thử, tổng hợp kết quả và commit phần việc của mình.

### 5.1. Kiểm thử CSV nguồn

Mã nguồn: [test_source_quality.py](tests/test_source_quality.py).

Bộ kiểm thử gồm 9 test case, sử dụng thư viện Python tiêu chuẩn, độc lập với hàm làm sạch của Glue Job:

1. Tổng số bản ghi đầu vào.
2. Bản ghi trùng lặp.
3. Thiếu `product`.
4. `quantity` âm.
5. Thiếu `unit_price`.
6. Khoảng trắng thừa.
7. Bản ghi không hợp lệ.
8. Số bản ghi hợp lệ và ID duy nhất.
9. Các chỉ số Data Quality.

Minh chứng: [Kết quả test CSV](evidence/10-source-tests.png), [Báo cáo kiểm thử](docs/test_report.md).

### 5.2. Kiểm thử PySpark

Mã nguồn: [test_glue_etl.py](tests/test_glue_etl.py).

| Test case | Nội dung | Kết quả |
|---|---|---|
| TC01 | Missing product | PASS |
| TC02 | Negative quantity | PASS |
| TC03 | Missing price | PASS |
| TC04 | Trim city | PASS |
| TC05 | Duplicates | PASS |
| TC06 | Keep valid rows | PASS |
| TC07 | Total amount | PASS |
| TC08 | Partition columns | PASS |
| TC09 | Data types | PASS |
| TC10 | Quality metrics | PASS |
| TC11 | Invalid types and conflicts | PASS |

**Kết quả xác nhận từ Terminal: 11/11 test PASS, 0 thất bại, thời gian 14.028 giây.**

Minh chứng: [Kết quả PySpark Tests](evidence/15-pyspark-tests.png).

### 5.3. Kiểm thử Amazon Athena

Mã nguồn: [quality_checks.sql](sql/quality_checks.sql).

Các kết quả dưới đây đã được đối chiếu trực tiếp từ file CSV Athena sau khi Vinh đồng bộ phần việc của Tiến từ GitHub.

| Chỉ số kiểm tra | Kỳ vọng | Thực tế | Kết quả |
|---|---:|---:|---|
| Raw rows | 10.100 | 10.100 | PASS |
| Curated rows | 9.867 | 9.867 | PASS |
| Removed rows | 233 | 233 | PASS |
| Retention rate | 97,69% | 97,69% | PASS |
| Unique orders | 9.867 | 9.867 | PASS |
| Duplicates còn lại | 0 | 0 | PASS |
| Missing product | 0 | 0 | PASS |
| Invalid quantity | 0 | 0 | PASS |
| Invalid price | 0 | 0 | PASS |
| Invalid city | 0 | 0 | PASS |
| Invalid total amount | 0 | 0 | PASS |
| Other invalid fields | 0 | 0 | PASS |
| Invalid partitions | 0 | 0 | PASS |

Curated Crawler xác nhận 12 partition; kết quả truy vấn theo tháng được lưu trong file [09-athena-partitions.csv](evidence/09-athena-partitions.csv).

Bên cạnh các kiểm tra chất lượng, Tiến còn lưu truy vấn phân tích doanh thu theo nhóm sản phẩm và theo tháng.

**Tài liệu:** [Data Quality](docs/data_quality.md) · [Test Report](docs/test_report.md).

## 6. Ba chỉ số Data Quality

Số liệu thực tế ghi nhận từ CloudWatch của Glue Job:

| Chỉ số | Giá trị |
|---|---:|
| Input rows | 10.100 |
| After dedup rows | 10.000 |
| Duplicates removed | 100 |
| Conflict rows removed | 0 |
| Invalid rows removed | 133 |
| Trimmed fields | 40 |
| Output rows | 9.867 |
| Removed rows | 233 |
| Retention rate | 97,69% |

### Metric 1 – Tổng số bản ghi bị loại

**233 bản ghi = 100 bản ghi trùng lặp + 133 bản ghi không hợp lệ.**

### Metric 2 – Số trường được chuẩn hóa khoảng trắng

**40 trường.** Chỉ số được đo trước khi loại trùng và lọc lỗi; không đồng nghĩa 40 bản ghi đó đều được giữ lại.

### Metric 3 – Tỷ lệ dữ liệu giữ lại

**(9.867 / 10.100) × 100% = 97,69%** (làm tròn hai chữ số thập phân).

### Đối chiếu CloudWatch với Athena

| Chỉ số | CloudWatch | Athena |
|---|---:|---:|
| Input rows | 10.100 | 10.100 |
| Output rows | 9.867 | 9.867 |
| Removed rows | 233 | 233 |
| Retention rate | 97,69% | 97,69% |
| Unique orders | 9.867 | 9.867 |
| Invalid amounts | 0 | 0 |
| Invalid partitions | 0 | 0 |

Các số liệu trên thống nhất giữa Glue Job và Athena. Số trường được trim và số dòng trùng bị loại được đo ở bước ETL, không suy ra trực tiếp từ bảng Parquet đầu ra.

Nguồn: [CloudWatch JSON](evidence/cloudwatch-output.json) · [Athena Quality CSV](evidence/08-athena-quality.csv) · [Minh chứng đối chiếu Metrics](evidence/16-data-quality-metrics.png).

## 7. Tài nguyên AWS đã triển khai

| Tài nguyên | Tên / cấu hình |
|---|---|
| S3 Bucket | `aws-glue-etl-24110066-24110061` |
| S3 prefixes | `raw/sales/`, `curated/sales/`, `scripts/`, `temp/`, `athena-results/` |
| Glue Database | `retail_etl_db` |
| Raw Crawler | `retail-raw-crawler` |
| Curated Crawler | `retail-curated-crawler` |
| Glue Job | `retail-csv-to-parquet` |
| Data Catalog tables | `raw_sales`, `curated_sales` |
| CloudWatch output | `/aws-glue/jobs/output` |
| Athena Workgroup | `primary` |
| IAM Role | `LabRole` |

Resource Tags:

| Key | Value |
|---|---|
| Project | `aws-glue-etl` |
| Owner | `24110066-24110061` |

Các tên tài nguyên trên là cấu hình đã triển khai và được lưu để tái lập pipeline khi cần; S3 và Glue đã được cleanup sau kiểm thử.

## 8. Danh sách minh chứng

### 8.1. Vinh – Triển khai và vận hành AWS

| Nội dung | Minh chứng |
|---|---|
| Nền tảng và bảo mật | [01-01](evidence/01-foundation-01.png), [01-02](evidence/01-foundation-02.png) |
| Upload CSV và script | [01b](evidence/01b-upload-csv-script.png) |
| Raw Crawler | [02](evidence/02-raw-crawler.png) |
| Cấu hình Glue Job | [03-01](evidence/03-glue-job-config-01.png), [03-02](evidence/03-glue-job-config-02.png) |
| Glue Job SUCCEEDED | [04](evidence/04-glue-job-succeeded.png) |
| CloudWatch Logs | [05-01](evidence/05-cloudwatch-quality-01.png), [05-02](evidence/05-cloudwatch-quality-02.png) |
| Parquet trên S3 | [06](evidence/06-s3-parquet.png) |
| Curated Crawler và schema | [07](evidence/07-curated-crawler.png) |
| Resource Tags | [07b](evidence/07b-glue-resource-tags.png) |
| Runtime và DPU | [12](evidence/12-runtime-dpu.png) |

### 8.2. Tiến – Kiểm thử và Data Quality

| Nội dung | Ảnh minh chứng | CSV kết quả |
|---|---|---|
| Athena Quality | [08](evidence/08-athena-quality.png) | [CSV](evidence/08-athena-quality.csv) |
| Doanh thu theo category | [08b](evidence/08b-athena-business-query.png) | [CSV](evidence/08b-athena-business-query.csv) |
| Doanh thu theo tháng | [08b-02](evidence/08b-athena-business-query-02.png) | [CSV](evidence/08b-athena-business-query-02.csv) |
| Dữ liệu theo partition | [09](evidence/09-athena-partitions.png) | [CSV](evidence/09-athena-partitions.csv) |
| Partition validation | [09-02](evidence/09-athena-partitions-02.png) | [CSV](evidence/09-athena-partitions-02.csv) |
| Test CSV | [10](evidence/10-source-tests.png) | — |
| Test PySpark | [15](evidence/15-pyspark-tests.png) | — |
| Đối chiếu Data Quality | [16](evidence/16-data-quality-metrics.png) | — |
| Kiểm tra trùng lặp | [17](evidence/17-athena-duplicates.png) | [CSV](evidence/17-athena-duplicates.csv) |
| Kiểm tra dữ liệu lỗi | [18](evidence/18-athena-invalid-records.png) | [CSV](evidence/18-athena-invalid-records.csv) |

### 8.3. Cấu hình và kết quả AWS đã xuất

- [Glue Job Configuration](infra/job-config.json)
- [Raw Crawler Configuration](infra/raw-crawler.json)
- [Curated Crawler Configuration](infra/curated-crawler.json)
- [Glue Job Run](evidence/job-run.json)
- [CloudWatch Output](evidence/cloudwatch-output.json)
- [Data Catalog Tables](evidence/catalog-tables.json)
- [Partitions](evidence/partitions.json)
- [Parquet Files](evidence/parquet-files.txt)

## 9. Đóng góp của hai thành viên trên GitHub

| Commit | Tác giả | Nội dung |
|---|---|---|
| [`3ab85d2`](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/3ab85d2) | Nguyễn Hữu Vinh | Implement PySpark ETL job and implementation plan |
| [`312f5e6`](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/312f5e6) | Nguyễn Hữu Vinh | Deploy AWS Glue ETL and verify Parquet output |
| [`1ff1241`](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/1ff1241) | Trần Nguyễn Tân Tiến | Validate source data and implement PySpark quality tests |
| [`cfe4f05`](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/cfe4f05) | Trần Nguyễn Tân Tiến | Complete Athena validation and data quality report |

Bốn commit trên đã được xác nhận trong lịch sử Git sau khi Vinh pull repository. Như vậy, cả hai thành viên đều có đóng góp riêng được ghi nhận.

- [Lịch sử commit trên GitHub](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commits/main/)
- Ảnh tổng hợp lịch sử commit: `evidence/11-git-commits.png` (kiểm tra đã lưu và push trước khi nộp).

## 10. Quản lý chi phí và cleanup

Glue Job sử dụng 2 worker G.1X, concurrency bằng 1 và timeout 15 phút. Runtime thực tế là 119 giây, mức sử dụng 0.066389 DPU Hours. Nhóm lưu các kết quả kiểm thử và cấu hình trước khi cleanup để tránh phải duy trì tài nguyên không cần thiết.

### Kết quả cleanup thực tế

**Thời điểm xác minh:** 13/12/2026, 03:40:36 (UTC+7), Region `us-east-1`.

| Tài nguyên | Trạng thái sau cleanup |
|---|---|
| S3 Bucket của đề tài | Không còn |
| Glue Jobs | Danh sách rỗng |
| Glue Crawlers | Danh sách rỗng |
| Glue Database `retail_etl_db` | Không còn; giữ nguyên `default` |
| Glue Workflows | Danh sách rỗng |
| Glue Triggers | Danh sách rỗng |

Kết quả xác nhận bằng AWS CLI. Không xóa LabRole, VPC mặc định hoặc Athena Workgroup `primary`.

- Minh chứng cleanup: `evidence/13-cleanup.png` (kiểm tra đã lưu và push trước khi nộp).
- CloudWatch Logs: đã sao lưu log output của Glue Job; trạng thái các log stream sau cleanup chưa được xác nhận.
- End Lab và Budget: bổ sung kết quả thực tế từ `evidence/14-end-lab-budget.png` sau khi xác nhận ảnh.
- Chi phí AWS hiển thị trên Learner Lab: chưa có số liệu xác minh trong bản tổng hợp này; không suy ra chi phí bằng 0 từ kết quả cleanup hoặc DPU Hours.

## 11. Cấu trúc thư mục tuần 2

```text
tuan_2/
├── README.md
├── docs/
│   ├── data_quality.md
│   ├── runtime_dpu.md
│   ├── test_report.md
│   └── trien_khai_glue_etl.md
├── infra/
│   ├── job-config.json
│   ├── raw-crawler.json
│   └── curated-crawler.json
├── scripts/
│   └── glue_etl.py
├── tests/
│   ├── test_source_quality.py
│   └── test_glue_etl.py
├── sql/
│   └── quality_checks.sql
└── evidence/
    ├── *.png
    ├── *.csv
    ├── job-run.json
    ├── cloudwatch-output.json
    ├── catalog-tables.json
    ├── partitions.json
    └── parquet-files.txt
```

Không commit môi trường ảo `.venv-week2`, cache `__pycache__`, thông tin xác thực AWS hoặc file tải tạm.

## 12. Hướng dẫn kiểm thử lại

Sau khi clone repository, sử dụng Python 3.11, Java 17 và PySpark 3.5.4. Thiết lập `JAVA_HOME` trỏ đến JDK 17 trước khi chạy các lệnh PowerShell tại thư mục gốc:

```powershell
py -3.11 -m venv .venv-week2
.\.venv-week2\Scripts\python.exe -m pip install pyspark==3.5.4
$env:PYSPARK_PYTHON = (Resolve-Path .\.venv-week2\Scripts\python.exe).Path
$env:PYSPARK_DRIVER_PYTHON = $env:PYSPARK_PYTHON
$env:SPARK_LOCAL_IP = "127.0.0.1"
.\.venv-week2\Scripts\python.exe tuan_2/tests/test_source_quality.py
.\.venv-week2\Scripts\python.exe tuan_2/tests/test_glue_etl.py
```

Để tái kiểm thử Athena cần khôi phục tài nguyên AWS từ mã nguồn và cấu hình đã lưu; không thể truy vấn trực tiếp S3 hoặc Glue Database đã xóa. Chạy lần lượt từng câu SQL trong `sql/quality_checks.sql` sau khi thiết lập đúng Region, database và vị trí kết quả Athena.

## 13. Đối chiếu yêu cầu giảng viên

| Yêu cầu | Kết quả |
|---|---|
| Glue Job PySpark chạy được | SUCCEEDED |
| Xử lý 5 nhóm lỗi, ghi Parquet | FIXTURE_TEST PASS, PARQUET_VALIDATION PASS |
| Minh chứng Glue Console và CloudWatch | Đã lưu ảnh và JSON |
| Commit của cả hai thành viên | Đã xác nhận 2 commit của Vinh và 2 commit của Tiến |
| Bộ test độc lập | Đã có test CSV và PySpark; PySpark 11/11 PASS |
| 2–3 chỉ số Data Quality | Đã đo đủ 3 chỉ số thực tế |
| Kiểm thử Athena | Các CSV chất lượng, trùng lặp, dữ liệu lỗi và partition validation đã đối chiếu PASS |
| Runtime và DPU | 119 giây; 0.066389 DPU Hours |
| Cleanup S3 và Glue | Đã xác nhận bằng CLI |
| End Lab, chi phí và worklog | Cập nhật theo minh chứng và giờ làm thực tế trước khi nộp |

## 14. Worklog và khai báo AI

Hai thành viên ghi nhận công việc, thời gian thực hiện thực tế và minh chứng tương ứng trong worklog chung của nhóm. Yêu cầu tối thiểu 8 giờ/người/tuần; không tự điền số giờ chưa thực hiện.

Nhóm sử dụng ChatGPT để hỗ trợ nghiên cứu dịch vụ AWS, xây dựng mã PySpark, mã kiểm thử, truy vấn SQL, xử lý lỗi và tổng hợp tài liệu. Các thành viên trực tiếp triển khai, chạy kiểm thử, đối chiếu số liệu, lưu minh chứng và commit bằng tài khoản cá nhân. Các kết quả báo cáo được lấy từ lần chạy thực tế, không sử dụng kết quả dự kiến thay thế kết quả thực nghiệm.

## 15. Kết luận và kế hoạch tuần 3

Nhóm đã triển khai và kiểm thử thành công các chức năng cốt lõi của ETL Pipeline trên AWS. Glue Job xử lý 10.100 bản ghi CSV, loại 233 bản ghi, chuẩn hóa 40 trường và ghi 9.867 bản ghi Parquet với tỷ lệ giữ lại 97,69%. Dữ liệu được phân vùng theo 12 tháng năm 2026. PySpark đạt 11/11 test và kết quả Athena đã đối chiếu khớp với CloudWatch. Cả hai thành viên đều có commit riêng trên GitHub. S3 và Glue đã được cleanup sau kiểm thử.

Tuần 3 dự kiến tích hợp Raw Crawler → Glue Job → Curated Crawler thành Glue Workflow, cấu hình Trigger và Schedule, tăng cường giám sát và bảo mật, tiếp tục đánh giá runtime/DPU và tối ưu pipeline theo phạm vi được giảng viên duyệt.
