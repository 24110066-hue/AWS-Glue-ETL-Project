# TRIỂN KHAI AWS GLUE ETL – TUẦN 2

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – CLCO332779 – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng | **Nhóm:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab, `us-east-1`

## 1. Thông tin sinh viên

- Sinh viên: Nguyễn Hữu Vinh – 24110066.
- Vai trò: Trưởng nhóm, AWS Infrastructure & ETL Development.

## 2. Môi trường triển khai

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

Sử dụng LabRole có sẵn, không tạo IAM user/role mới. Tái tạo nền tảng đã cleanup tuần 1. CSV nguồn lấy từ [tuần 1](../../tuan_1/data/sales.csv).

## 3. Cấu hình Glue Job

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

## 4. Quy trình ETL

1. Upload CSV và script; chạy Raw Crawler để đăng ký bảng nguồn.
2. Đọc CSV bằng PySpark, chuẩn hóa chuỗi và chuyển giá trị rỗng thành NULL.
3. Loại trùng sau chuẩn hóa; loại các ID xung đột; chuyển kiểu ngày, quantity và unit_price.
4. Lọc dòng thiếu product, quantity không dương, thiếu/không hợp lệ unit_price và trường bắt buộc khác. Khoảng trắng được trim.
5. Tính `total_amount = quantity × unit_price`; tạo year và month.
6. Ghi Parquet Snappy vào S3, phân vùng theo year/month; đọc lại để xác minh.
7. Ghi metrics và kết quả test vào CloudWatch; chạy Curated Crawler và bàn giao hai bảng cho Tiến.

## 5. Kết quả triển khai thực tế

| Thành phần | Kết quả thực tế |
|---|---|
| S3 | Tạo bucket, cấu hình bảo mật và upload thành công CSV 545887 bytes và script |
| Glue Database | retail_etl_db |
| Raw Crawler | Có bảng raw_sales và schema nguồn 7 cột |
| Glue Job | SUCCEEDED; 119 giây; 2 DPU |
| CloudWatch Logs | FIXTURE_TEST PASS, QUALITY_METRICS, PARQUET_VALIDATION PASS, ETL_COMPLETE |
| Parquet Output | 9867 dòng, 9867 ID duy nhất; 0 thành tiền sai, 0 partition sai |
| Curated Crawler | READY, LastCrawl SUCCEEDED; curated_sales, 12 partition |

Schema đích: order_id string, order_date date, product string, category string, quantity int, unit_price decimal(18,0), city string, total_amount decimal(28,0). Partition keys year/month được Catalog nhận diện là string. Athena chuyển kiểu khi so sánh ngày tháng.

## 6. Data Quality Metrics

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

Nguồn: [CloudWatch JSON](../evidence/cloudwatch-output.json). Tiến xác nhận độc lập bằng test CSV, PySpark và Athena; xem [Data Quality](data_quality.md).

## 7. Minh chứng

- [Nền tảng AWS](../evidence/01-foundation-01.png)
- [Bảo mật S3](../evidence/01-foundation-02.png)
- [Upload CSV và script](../evidence/01b-upload-csv-script.png)
- [Raw Crawler](../evidence/02-raw-crawler.png)
- [Cấu hình Job 01](../evidence/03-glue-job-config-01.png)
- [Cấu hình Job 02](../evidence/03-glue-job-config-02.png)
- [Glue Job SUCCEEDED](../evidence/04-glue-job-succeeded.png)
- [CloudWatch Console](../evidence/05-cloudwatch-quality-01.png)
- [CloudWatch CLI](../evidence/05-cloudwatch-quality-02.png)
- [S3 Parquet](../evidence/06-s3-parquet.png)
- [Curated Crawler, schema và partition](../evidence/07-curated-crawler.png)
- [Resource Tags](../evidence/07b-glue-resource-tags.png)
- [Runtime/DPU](../evidence/12-runtime-dpu.png)
- [Cleanup S3/Glue](../evidence/13-cleanup.png)
- [End Lab và ngân sách](../evidence/14-end-lab-budget.png)

## 8. Mã nguồn và cấu hình

- [Glue ETL](../scripts/glue_etl.py)
- [Job config](../infra/job-config.json) · [Raw crawler](../infra/raw-crawler.json) · [Curated crawler](../infra/curated-crawler.json)
- [Job run](../evidence/job-run.json) · [Catalog](../evidence/catalog-tables.json) · [Partitions](../evidence/partitions.json) · [Parquet files](../evidence/parquet-files.txt)
- [Runtime và DPU](runtime_dpu.md)
- [Commit triển khai](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/312f5e6)

## 9. Cleanup và khai báo AI

Ngày 13/12/2026 lúc 03:40:36 (UTC+7), CLI xác nhận danh sách S3 bucket, Glue Job, Crawler, Workflow và Trigger rỗng; Glue Database chỉ còn `default`. Giữ nguyên LabRole, VPC mặc định và Athena Workgroup `primary`. Ảnh End Lab cho thấy chấm AWS đỏ, bộ đếm 00:00 và `Used $0 of $50`. Đây là ngân sách hiển thị tại thời điểm chụp, không phải hóa đơn cuối cùng. Trạng thái xóa log stream CloudWatch chưa có minh chứng; không kết luận đã xóa toàn bộ CloudWatch.

ChatGPT hỗ trợ đề xuất mã nguồn, test, SQL, lệnh CLI, xử lý lỗi và biên tập tài liệu. Thành viên trực tiếp thực thi, đối chiếu kết quả, lưu minh chứng, rà soát nội dung và chịu trách nhiệm giải thích. Giờ thực tế do từng thành viên xác nhận.

### Cleanup CloudWatch Logs

Sau khi hoàn thành ETL, kiểm thử Athena và lưu toàn bộ
minh chứng cần thiết, nhóm thực hiện xóa các CloudWatch
Log Stream thuộc dự án.

| Log Group | Trước cleanup | Sau cleanup |
|---|---:|---:|
| /aws-glue/crawlers | 2 | 0 |
| /aws-glue/jobs/error | 2 | 0 |
| /aws-glue/jobs/output | 1 | 0 |
| Tổng cộng | 5 | 0 |

Nhóm chỉ xóa các log stream thuộc dự án, không xóa
các log group dùng chung.

Kết quả kiểm tra sau cleanup xác nhận cả ba danh sách
log stream đều rỗng.

Minh chứng: [CloudWatch Cleanup](../evidence/21-cloudwatch-cleanup.png).

## 10. Kết luận

Glue Job đã chạy thành công, xử lý đủ năm nhóm lỗi và tạo 9867 bản ghi Parquet từ 10100 bản ghi nguồn. Catalog nhận diện đủ 12 partition; log xác nhận kiểm thử fixture và kiểm tra Parquet đạt. Kết quả Athena của Tiến khớp với số liệu ETL. S3 và Glue đã được dọn sau khi sao lưu. Workflow, Trigger và Schedule chưa triển khai trong tuần 2, dành cho tuần 3.
