# WEEK 2 – CORE IMPLEMENTATION AND TESTING

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – CLCO332779 – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng | **Nhóm:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab, `us-east-1`

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – hạ tầng AWS, ETL, cleanup và tổng hợp |
| 24110061 | Trần Nguyễn Tân Tiến | Kiểm thử nguồn, PySpark, Athena và Data Quality |

## 1. Tổng quan kết quả

Tuần 2 triển khai chức năng cốt lõi và kiểm thử từng thành phần. Ba yêu cầu chính: Glue Job chạy thật và xử lý 5 nhóm lỗi; cả hai thành viên có commit riêng; có bộ test và 2–3 chỉ số Data Quality thực tế.

| Nội dung | Kết quả |
|---|---|
| Glue Job | SUCCEEDED |
| CSV → Parquet | 10100 → 9867 bản ghi |
| Số dòng bị loại | 233 (100 trùng, 133 không hợp lệ) |
| Trimmed fields | 40 |
| Retention rate | 97.69% |
| Runtime / DPU | 119 giây / 239 DPUSeconds / 0.066389 DPU-hour |
| Test nguồn / PySpark | 9/9 PASS / 11/11 PASS |
| Đối chiếu nguồn – CloudWatch | 7/7 PASS |
| Athena | 9867 ID duy nhất, các kiểm tra lỗi đều 0 |
| Partition | 12 tháng, tổng 9867 bản ghi, 0 dòng sai phân vùng |
| Cleanup S3/Glue | Đã xác nhận 13/12/2026 03:40:36 UTC+7 |
| End Lab | Ảnh hiển thị Used $0 of $50; không phải hóa đơn cuối |

## 2. Kiến trúc

```mermaid
flowchart TD
    A[CSV] --> B[S3 raw]
    B --> C[Raw Crawler]
    C --> D[raw_sales]
    B --> E[Glue PySpark]
    E --> F[S3 Parquet year/month]
    E --> G[CloudWatch]
    F --> H[Curated Crawler]
    H --> I[curated_sales]
    D --> J[Athena]
    I --> J
    J --> K[Data Quality]
    G --> K
```

Tuần 2 chạy các thành phần riêng. Workflow, Trigger, Schedule thuộc tuần 3.

## 3. Phân công và kết quả

**Vinh:** hạ tầng S3/Glue và bảo mật, phát triển ETL, Crawler, chạy Job, CloudWatch, kiểm tra Parquet, runtime/DPU, bàn giao và cleanup. [Báo cáo triển khai](docs/trien_khai_glue_etl.md) · [Runtime/DPU](docs/runtime_dpu.md).

**Tiến:** rà soát CSV/generator, kiểm thử độc lập, PySpark, Athena, đối chiếu chất lượng, lưu kết quả và commit. [Data Quality](docs/data_quality.md) · [Test Report](docs/test_report.md). Athena được kiểm thử chung trên môi trường AWS của Vinh.

[Phân công nhiệm vụ](docs/phan_cong_cong_viec.md) · [Báo cáo tổng hợp](docs/bao_cao_tuan_2.md) · [Worklog](docs/worklog.csv).

## 4. Kết quả ETL và cấu hình AWS

| Thuộc tính | Giá trị |
|---|---|
| Glue Job | `retail-csv-to-parquet` |
| Glue version | 5.0 |
| IAM Role | `LabRole` |
| Worker type / workers | G.1X / 2 |
| Allocated capacity | 2 DPU |
| Maximum concurrency | 1 |
| Timeout | 15 phút |
| Execution class | STANDARD |
| Auto Scaling | Disabled |
| Input | CSV tại `raw/sales/sales.csv` |
| Output | Parquet Snappy tại `curated/sales/`, partition `year/month` |

| Thành phần | Cấu hình / kết quả |
|---|---|
| S3 Bucket | `aws-glue-etl-24110066-24110061` |
| Prefix | `raw/sales/`, `curated/sales/`, `scripts/`, `temp/`, `athena-results/` |
| Bảo mật | Block Public Access, SSE-S3 (AES256) |
| Glue Database | `retail_etl_db` |
| Raw Crawler | `retail-raw-crawler` → `raw_sales` |
| Curated Crawler | `retail-curated-crawler` → `curated_sales` |
| CloudWatch | `/aws-glue/jobs/output` |
| Athena | `primary`, `AwsDataCatalog` |
| Tags | `Project=aws-glue-etl`, `Owner=24110066-24110061` |

Run ID: `jr_c27e6b100fc550e61e04188b138973ef35b669dc0dfcd29c15b137ae090bad22`. Job chạy ngày 12/12/2026; [Job Run JSON](evidence/job-run.json).

Năm nhóm lỗi được xử lý: thiếu product, quantity âm, thiếu unit_price, khoảng trắng thừa, trùng lặp. Bổ sung kiểm tra ID xung đột, kiểu dữ liệu, total_amount và partition; CloudWatch xác nhận fixture và Parquet validation PASS.

| Chỉ số | Kỳ vọng | Thực tế |
|---|---:|---:|
| Input rows | 10100 | 10100 |
| After dedup rows | 10000 | 10000 |
| Duplicates removed | 100 | 100 |
| Conflict rows removed | 0 | 0 |
| Invalid rows removed | 133 | 133 |
| Trimmed fields | 40 | 40 |
| Output rows | 9867 | 9867 |
| Removed rows | 233 | 233 |
| Retention rate | 97.69% | 97.69% |

1. **Số bản ghi bị loại:** 233 = 100 bản sao + 133 bản ghi không hợp lệ sau loại trùng. Không có dòng xung đột ID trong bộ dữ liệu này.
2. **Số trường được chuẩn hóa khoảng trắng:** 40 trường, đếm trước khi loại trùng và lọc lỗi; không đồng nghĩa tất cả 40 dòng được giữ lại.
3. **Tỷ lệ giữ lại:** 9867 / 10100 × 100 = 97.69% (làm tròn hai chữ số).

## 5. Kiểm thử và đối chiếu

| Chỉ số | CloudWatch | Test nguồn | Athena |
|---|---:|---:|---:|
| Input rows | 10100 | 10100 | 10100 |
| Duplicates removed | 100 | 100 | N/A |
| Invalid rows removed | 133 | 133 | N/A |
| Trimmed fields | 40 | 40 | N/A |
| Output rows | 9867 | 9867 | 9867 |
| Removed rows | 233 | 233 | 233 |
| Retention rate | 97.69% | 97.69% | 97.69% |

N/A: không đo trực tiếp bằng các truy vấn Athena đã lưu; không có nghĩa là bằng 0. Bảy chỉ số test nguồn khớp CloudWatch. Athena xác nhận số dòng đầu vào/đầu ra, tổng số dòng bị loại và tỷ lệ giữ lại.

| Nội dung | Kỳ vọng | Thực tế | Trạng thái |
|---|---:|---:|---|
| Raw rows | 10100 | 10100 | PASS |
| Curated rows | 9867 | 9867 | PASS |
| Removed rows | 233 | 233 | PASS |
| Retention rate | 97.69% | 97.69% | PASS |
| Unique orders | 9867 | 9867 | PASS |
| Duplicates còn lại | 0 | 0 | PASS |
| Missing product | 0 | 0 | PASS |
| Invalid quantity | 0 | 0 | PASS |
| Invalid price | 0 | 0 | PASS |
| Invalid city | 0 | 0 | PASS |
| Invalid total amount | 0 | 0 | PASS |
| Other invalid fields | 0 | 0 | PASS |
| Number of partitions | 12 | 12 | PASS |
| Invalid partitions | 0 | 0 | PASS |

Tổng số bản ghi theo 12 tháng: 9867. Chi tiết trong [báo cáo test](docs/test_report.md). Các truy vấn doanh thu theo category và tháng cũng được lưu. 

## 6. Mã nguồn và tài liệu

- [CSV tuần 1](../tuan_1/data/sales.csv) · [Generator](../tuan_1/scripts/generate_data.py) · [Thiết kế dữ liệu](../tuan_1/docs/thiet_ke_du_lieu.md)
- [Glue ETL](scripts/glue_etl.py) · [Test CSV](tests/test_source_quality.py) · [Test PySpark](tests/test_glue_etl.py) · [SQL](sql/quality_checks.sql)
- [Job config](infra/job-config.json) · [Raw crawler config](infra/raw-crawler.json) · [Curated crawler config](infra/curated-crawler.json)
- [Báo cáo tổng hợp](docs/bao_cao_tuan_2.md) · [Phân công](docs/phan_cong_cong_viec.md) · [Worklog](docs/worklog.csv)
- [Mã nguồn đối chiếu Data Quality](tests/compare_quality_metrics.py)
- [Đối chiếu Data Quality tự động](tests/compare_quality_metrics.py)

## 7. Minh chứng

### Vinh

- [Nền tảng AWS](evidence/01-foundation-01.png)
- [Bảo mật S3](evidence/01-foundation-02.png)
- [Upload CSV và script](evidence/01b-upload-csv-script.png)
- [Raw Crawler](evidence/02-raw-crawler.png)
- [Cấu hình Job 01](evidence/03-glue-job-config-01.png)
- [Cấu hình Job 02](evidence/03-glue-job-config-02.png)
- [Glue Job SUCCEEDED](evidence/04-glue-job-succeeded.png)
- [CloudWatch Console](evidence/05-cloudwatch-quality-01.png)
- [CloudWatch CLI](evidence/05-cloudwatch-quality-02.png)
- [S3 Parquet](evidence/06-s3-parquet.png)
- [Curated Crawler, schema và partition](evidence/07-curated-crawler.png)
- [Resource Tags](evidence/07b-glue-resource-tags.png)
- [Runtime/DPU](evidence/12-runtime-dpu.png)
- [Cleanup S3/Glue](evidence/13-cleanup.png)
- [End Lab và ngân sách](evidence/14-end-lab-budget.png)
- [Minh chứng cleanup CloudWatch Logs](evidence/21-cloudwatch-cleanup.png)

### Tiến

- [Test CSV](evidence/10-source-tests.png)
- [Test PySpark](evidence/15-pyspark-tests.png)
- [Đếm và so sánh dữ liệu](evidence/08-athena-quality.png)
- [12 partition](evidence/09-athena-partitions.png)
- [Partition validation](evidence/09-athena-partitions-02.png)
- [Kiểm tra ID trùng](evidence/17-athena-duplicates.png)
- [Kiểm tra trường lỗi](evidence/18-athena-invalid-records.png)
- [Đối chiếu 7 metrics](evidence/16-data-quality-metrics.png)
- [Doanh thu theo category](evidence/08b-athena-business-query.png)
- [Doanh thu theo tháng](evidence/08b-athena-business-query-02.png)
- [Kiểm thử đối chiếu tự động 7/7 PASS](evidence/19-compare-quality-metrics.png)
### Kết quả Athena CSV

- [08-athena-quality.csv](evidence/08-athena-quality.csv)
- [09-athena-partitions.csv](evidence/09-athena-partitions.csv)
- [09-athena-partitions-02.csv](evidence/09-athena-partitions-02.csv)
- [17-athena-duplicates.csv](evidence/17-athena-duplicates.csv)
- [18-athena-invalid-records.csv](evidence/18-athena-invalid-records.csv)
- [08b-athena-business-query.csv](evidence/08b-athena-business-query.csv)
- [08b-athena-business-query-02.csv](evidence/08b-athena-business-query-02.csv)

### Kết quả AWS JSON/TXT

- [Job run](evidence/job-run.json) · [CloudWatch](evidence/cloudwatch-output.json) · [Catalog](evidence/catalog-tables.json) · [Partitions](evidence/partitions.json) · [Parquet files](evidence/parquet-files.txt)

## 8. Đóng góp GitHub

| Commit | Thành viên | Nội dung |
|---|---|---|
| [3ab85d2](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/3ab85d2) | Nguyễn Hữu Vinh | Implement PySpark ETL job and implementation plan |
| [312f5e6](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/312f5e6) | Nguyễn Hữu Vinh | Deploy AWS Glue ETL and verify Parquet output |
| [1ff1241](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/1ff1241) | Trần Nguyễn Tân Tiến | Validate source data and implement PySpark quality tests |
| [cfe4f05](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/cfe4f05) | Trần Nguyễn Tân Tiến | Complete Athena validation and data quality report |

[Ảnh lịch sử commit](evidence/11-git-commits.png).
- [Lịch sử commit cuối cùng của hai thành viên](evidence/20-final-git-commits.png)
## 9. Cleanup và chi phí

## 9. Cleanup và chi phí

Ngày 13/12/2026 lúc 03:40:36 (UTC+7), nhóm đã thực hiện
cleanup và xác minh các tài nguyên S3 và AWS Glue.

| Tài nguyên | Kết quả |
|---|---|
| S3 Bucket | Đã xóa |
| Glue Job | Đã xóa |
| Raw Crawler | Đã xóa |
| Curated Crawler | Đã xóa |
| Glue Database | Đã xóa database dự án, giữ default |
| Glue Workflow | Không có |
| Glue Trigger | Không có |
| CloudWatch Log Streams | Đã xóa 5 log stream thuộc dự án |

Nhóm đã kiểm tra bổ sung và xóa các log stream thuộc dự án
trong ba log group:

- `/aws-glue/crawlers`
- `/aws-glue/jobs/error`
- `/aws-glue/jobs/output`

Kết quả kiểm tra sau cleanup xác nhận cả ba danh sách log
stream đều rỗng. Các log group dùng chung được giữ nguyên.

Nhóm giữ nguyên LabRole, VPC mặc định và Athena Workgroup primary.

Ngân sách Learner Lab tại thời điểm chụp minh chứng End Lab
hiển thị Used $0 of $50. Đây không phải hóa đơn cuối kỳ.

### Minh chứng

- [Cleanup S3 và Glue](evidence/13-cleanup.png)
- [End Lab và ngân sách](evidence/14-end-lab-budget.png)
- [Cleanup CloudWatch](evidence/21-cloudwatch-cleanup.png)

## 10. Hướng dẫn kiểm thử lại

Từ thư mục gốc project, dùng Python 3.11, JDK 17, PySpark 3.5.4. Với Windows, cấu hình JAVA_HOME trỏ đến JDK 17, sau đó:

```powershell
py -3.11 -m venv .venv-week2
.\.venv-week2\Scripts\python.exe -m pip install pyspark==3.5.4
$env:PYSPARK_PYTHON = (Resolve-Path .\.venv-week2\Scripts\python.exe).Path
$env:PYSPARK_DRIVER_PYTHON = $env:PYSPARK_PYTHON
$env:SPARK_LOCAL_IP = "127.0.0.1"
.\.venv-week2\Scripts\python.exe tuan_2/tests/test_source_quality.py
.\.venv-week2\Scripts\python.exe tuan_2/tests/test_glue_etl.py
```

Athena cần tài nguyên AWS đã triển khai; tài nguyên tuần 2 đã cleanup. Không chạy lại nếu chỉ cần xem minh chứng. Các file JSON trong `infra/` là bản ghi cấu hình, không phải IaC tự động triển khai.

## 11. Worklog, giới hạn và khai báo AI

Giờ dự kiến 8 giờ/người. [Worklog](docs/worklog.csv) chưa có giờ làm thực tế được xác nhận; mỗi người tự điền và kiểm tra tổng tối thiểu 8 giờ. Một số ảnh Athena không thể hiện đủ Account ID, Region hoặc thời gian. Bối cảnh kiểm thử được ghi trong báo cáo và đối chiếu với minh chứng AWS/CSV đã lưu; không khẳng định ảnh có metadata không hiển thị. Không cần chạy lại pipeline chỉ để bổ sung hình thức, trừ khi giảng viên yêu cầu.

ChatGPT hỗ trợ đề xuất mã nguồn, test, SQL, lệnh CLI, xử lý lỗi và biên tập tài liệu. Thành viên trực tiếp thực thi, đối chiếu kết quả, lưu minh chứng, rà soát nội dung và chịu trách nhiệm giải thích. Giờ thực tế do từng thành viên xác nhận.

## 12. Kết luận và kế hoạch tuần 3

Nhóm đã hoàn thành các yêu cầu kỹ thuật của tuần 2,
bao gồm triển khai Glue ETL trên AWS Learner Lab, kiểm thử
dữ liệu, đối chiếu Data Quality và ghi nhận đóng góp
GitHub của cả hai thành viên.

Cleanup S3, Glue và các CloudWatch Log Stream thuộc dự án
đã được thực hiện và lưu minh chứng.

Tuần 3 tập trung triển khai Glue Workflow, Trigger, Schedule,
tích hợp bảo mật, giám sát CloudWatch và tự động hóa.