# BÁO CÁO TỔNG HỢP – TUẦN 2

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – CLCO332779 – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng | **Nhóm:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab, `us-east-1`

## 1. Thành viên

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – hạ tầng AWS, ETL, cleanup và tổng hợp |
| 24110061 | Trần Nguyễn Tân Tiến | Kiểm thử nguồn, PySpark, Athena và Data Quality |

## 2. Mục tiêu và phạm vi

Implement the core features on AWS and test each component. Theo góp ý tuần 1, nhóm phải chạy Glue Job thật, xử lý năm nhóm lỗi CSV, ghi Parquet, có minh chứng CloudWatch/Glue, có commit của cả hai và đo 2–3 chỉ số quality. Workflow và Schedule dự kiến triển khai tuần 3.

## 3. Kiến trúc

```mermaid
flowchart TD
    A[CSV nguồn] --> B[S3 raw]
    B --> C[Raw Crawler]
    C --> D[Catalog raw_sales]
    B --> E[Glue Job PySpark]
    E --> F[Parquet Snappy year/month]
    E --> G[CloudWatch Logs]
    F --> H[Curated Crawler]
    H --> I[Catalog curated_sales]
    D --> J[Athena]
    I --> J
    J --> K[Đối chiếu chất lượng]
    G --> K
```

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

## 4. Công việc của Vinh

Khôi phục nền tảng AWS, upload CSV và script; chạy Raw Crawler, viết PySpark, triển khai Job, thu thập log, kiểm tra Parquet, chạy Curated Crawler, bàn giao cho Tiến, sao lưu và cleanup. Chi tiết: [Triển khai Glue ETL](trien_khai_glue_etl.md).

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

Năm nhóm lỗi: thiếu product, quantity âm, thiếu unit_price, khoảng trắng thừa và trùng lặp. PySpark chuẩn hóa chuỗi, loại trùng, chuyển kiểu, lọc dòng sai, tính total_amount và phân vùng year/month. Kiểm tra ID xung đột và ngày tháng là bổ sung. Fixture trên AWS và đọc lại Parquet đều PASS.

## 5. Kết quả Glue Job

| Thuộc tính | Kết quả |
|---|---|
| Run ID | `jr_c27e6b100fc550e61e04188b138973ef35b669dc0dfcd29c15b137ae090bad22` |
| Job status | SUCCEEDED |
| Started On (UTC) | 2026-12-12 15:39:35.999 |
| Completed On (UTC) | 2026-12-12 15:41:47.972 |
| Started On (UTC+7) | 12/12/2026 22:39:35.999 |
| Completed On (UTC+7) | 12/12/2026 22:41:47.972 |
| Execution Time | 119 giây |
| DPUSeconds | 239.0 |
| DPU Hours | 0.066389 |
| Worker type | G.1X |
| Allocated Capacity | 2 DPU |
| Execution class | STANDARD |

Nguồn [Job Run JSON](../evidence/job-run.json), [Runtime/DPU](runtime_dpu.md). CloudWatch xác nhận `FIXTURE_TEST PASS`, `QUALITY_METRICS`, `PARQUET_VALIDATION PASS` và `ETL_COMPLETE`.

## 6. Công việc của Tiến

Rà soát thiết kế nguồn và generator tuần 1; viết bộ kiểm thử Python độc lập; kiểm thử `clean_sales()` bằng PySpark; thực hiện SQL Athena cùng Vinh trên Lab của trưởng nhóm; đối chiếu metrics và lưu kết quả, báo cáo và commit riêng.

| Kiểm thử | Kết quả thực tế |
|---|---|
| CSV nguồn | 9/9 PASS (0.051 giây) |
| PySpark | 11/11 PASS (14.028 giây) |
| Đối chiếu nguồn/CloudWatch | 7/7 PASS |
| Athena | Các chỉ số bên dưới PASS |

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

| Năm | Tháng | Số bản ghi |
|---:|---:|---:|
| 2026 | 1 | 885 |
| 2026 | 2 | 824 |
| 2026 | 3 | 895 |
| 2026 | 4 | 868 |
| 2026 | 5 | 895 |
| 2026 | 6 | 853 |
| 2026 | 7 | 942 |
| 2026 | 8 | 907 |
| 2026 | 9 | 909 |
| 2026 | 10 | 965 |
| 2026 | 11 | 893 |
| 2026 | 12 | 31 |
| | **Tổng** | **9867** |

Chi tiết [Test Report](test_report.md) và [SQL](../sql/quality_checks.sql).

## 7. Data Quality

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

1. **Số bản ghi bị loại:** 233 = 100 bản sao + 133 bản ghi không hợp lệ sau loại trùng. Không có dòng xung đột ID trong bộ dữ liệu này.
2. **Số trường được chuẩn hóa khoảng trắng:** 40 trường, đếm trước khi loại trùng và lọc lỗi; không đồng nghĩa tất cả 40 dòng được giữ lại.
3. **Tỷ lệ giữ lại:** 9867 / 10100 × 100 = 97.69% (làm tròn hai chữ số).

Nguồn: [CloudWatch](../evidence/cloudwatch-output.json), [so sánh độc lập](../evidence/16-data-quality-metrics.png), [Athena CSV](../evidence/08-athena-quality.csv). Lỗi có thể chồng lấp; 100 dòng thiếu product, 66 dòng quantity âm và 50 dòng thiếu giá không cộng trực tiếp thành 133.

## 8. Đóng góp GitHub

| Commit | Thành viên | Nội dung |
|---|---|---|
| [3ab85d2](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/3ab85d2) | Nguyễn Hữu Vinh | Implement PySpark ETL job and implementation plan |
| [312f5e6](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/312f5e6) | Nguyễn Hữu Vinh | Deploy AWS Glue ETL and verify Parquet output |
| [1ff1241](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/1ff1241) | Trần Nguyễn Tân Tiến | Validate source data and implement PySpark quality tests |
| [cfe4f05](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/cfe4f05) | Trần Nguyễn Tân Tiến | Complete Athena validation and data quality report |

[Minh chứng đóng góp](../evidence/11-git-commits.png). [Phân công](phan_cong_cong_viec.md). Tiến có commit cho công việc kiểm chứng dữ liệu tuần 1 và test tuần 2; không tuyên bố đã có commit generator của Tiến ở tuần 1.

## 9. Quản lý chi phí và cleanup

Ngày 13/12/2026 lúc 03:40:36 (UTC+7), CLI xác nhận danh sách S3 bucket, Glue Job, Crawler, Workflow và Trigger rỗng; Glue Database chỉ còn `default`. Giữ nguyên LabRole, VPC mặc định và Athena Workgroup `primary`. Ảnh End Lab cho thấy chấm AWS đỏ, bộ đếm 00:00 và `Used $0 of $50`. Đây là ngân sách hiển thị tại thời điểm chụp, không phải hóa đơn cuối cùng. Trạng thái xóa log stream CloudWatch chưa có minh chứng; không kết luận đã xóa toàn bộ CloudWatch.

- [Cleanup](../evidence/13-cleanup.png) · [End Lab](../evidence/14-end-lab-budget.png).

### Kết quả cleanup tài nguyên AWS

Nhóm đã hoàn thành cleanup các tài nguyên được triển khai
trong tuần 2 trên AWS Academy Learner Lab, region us-east-1.

| Tài nguyên | Trạng thái |
|---|---|
| S3 Bucket | Đã xóa |
| Glue Job | Đã xóa |
| Raw Crawler | Đã xóa |
| Curated Crawler | Đã xóa |
| Glue Database | Đã xóa database dự án |
| Glue Workflow | Không có |
| Glue Trigger | Không có |
| CloudWatch Log Streams | Đã xóa 5 log stream thuộc dự án |

Sau khi thực hiện cleanup CloudWatch, nhóm đã kiểm tra
lại ba log group và xác nhận không còn log stream.

Giữ nguyên LabRole, VPC mặc định, Athena Workgroup primary
và các log group dùng chung của AWS Glue.

Minh chứng:

- [Cleanup S3 và Glue](../evidence/13-cleanup.png)
- [End Lab và ngân sách](../evidence/14-end-lab-budget.png)
- [Cleanup CloudWatch](../evidence/21-cloudwatch-cleanup.png)

## 10. Minh chứng và hạn chế

- [Danh mục minh chứng đầy đủ](../README.md)
- [Glue Job](../evidence/04-glue-job-succeeded.png) · [CloudWatch](../evidence/05-cloudwatch-quality-02.png) · [Parquet](../evidence/06-s3-parquet.png) · [Catalog](../evidence/07-curated-crawler.png)
- [Test nguồn](../evidence/10-source-tests.png) · [PySpark test](../evidence/15-pyspark-tests.png) · [Athena](../evidence/08-athena-quality.png)

Một số ảnh Athena không thể hiện đủ Account ID, Region hoặc thời gian. Bối cảnh kiểm thử được ghi trong báo cáo và đối chiếu với minh chứng AWS/CSV đã lưu; không khẳng định ảnh có metadata không hiển thị. Không cần chạy lại pipeline chỉ để bổ sung hình thức, trừ khi giảng viên yêu cầu.

## 11. Worklog và khai báo AI

[Worklog của hai thành viên](worklog.csv) ghi kế hoạch và nhiệm vụ, minh chứng, trạng thái. Kế hoạch 8 giờ/người; chưa có giờ thực tế được xác nhận. Hai thành viên cần hoàn thiện trước khi nộp.

ChatGPT hỗ trợ đề xuất mã nguồn, test, SQL, lệnh CLI, xử lý lỗi và biên tập tài liệu. Thành viên trực tiếp thực thi, đối chiếu kết quả, lưu minh chứng, rà soát nội dung và chịu trách nhiệm giải thích. Giờ thực tế do từng thành viên xác nhận.

## 12. Đối chiếu yêu cầu và kết luận

| Yêu cầu | Kết quả |
|---|---|
| Job chạy thật và 5 nhóm lỗi | Đạt |
| Ghi Parquet có partition | Đạt |
| Console/CloudWatch | Có minh chứng |
| Commit hai người | Có minh chứng |
| Test và 3 chỉ số quality | Đạt |
| Cleanup S3/Glue và End Lab | Có minh chứng |
| Giờ thực tế ≥8 giờ/người | Chờ thành viên xác nhận |
| Xóa log stream CloudWatch | Chưa xác minh |

Nhóm đã hoàn thành phần kỹ thuật tuần 2: 10100 dòng CSV được xử lý thành 9867 dòng Parquet; runtime 119 giây, 0.066389 DPU-hour; 20 bài test local đều đạt (9 CSV + 11 PySpark), Athena khớp dữ liệu. Tuần 3 tích hợp Crawler → Job → Crawler bằng Workflow/Trigger, schedule, monitoring, bảo mật và đánh giá tối ưu/IaC trong giới hạn Learner Lab. Không ghi nhận các chức năng tuần 3 đã triển khai.
