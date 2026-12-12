
# TRIỂN KHAI AWS GLUE ETL – TUẦN 2

## 1. Thông tin sinh viên

- Sinh viên: Nguyễn Hữu Vinh
- MSSV: 24110066
- Vai trò: Trưởng nhóm, AWS Infrastructure & ETL Development
- GVHD: Huỳnh Xuân Phụng

## 2. Môi trường triển khai

- AWS Academy Learner Lab
- Region: us-east-1
- IAM Role: LabRole
- S3 Bucket: aws-glue-etl-24110066-24110061
- Glue Database: retail_etl_db
- Project: aws-glue-etl
- Owner: 24110066-24110061

## 3. Cấu hình Glue Job

- Job: retail-csv-to-parquet
- Glue Version: 5.0
- Worker Type: G.1X
- Number of Workers: 2
- Maximum Concurrency: 1
- Execution Class: STANDARD
- Timeout: 15 phút
- Auto Scaling: Disabled

## 4. Quy trình ETL

1. Đọc dữ liệu CSV từ Amazon S3.
2. Chuẩn hóa khoảng trắng.
3. Loại bỏ bản ghi trùng lặp.
4. Chuyển đổi kiểu dữ liệu.
5. Loại bỏ dữ liệu không hợp lệ.
6. Tính total_amount, year và month.
7. Ghi Parquet nén Snappy lên S3.
8. Kiểm tra dữ liệu Parquet đầu ra.
9. Ghi Quality Metrics vào CloudWatch Logs.

## 5. Kết quả triển khai thực tế

| Thành phần | Kết quả thực tế |
|---|---|
| S3 | |
| Glue Database | |
| Raw Crawler | |
| Glue Job | |
| CloudWatch Logs | |
| Parquet Output | |
| Curated Crawler | |

## 6. Data Quality Metrics

| Chỉ số | Kỳ vọng | Thực tế |
|---|---:|---:|
| Input rows | 10100 | |
| Duplicate rows removed | 100 | |
| Invalid rows removed | 133 | |
| Output rows | 9867 | |
| Total rows removed | 233 | |
| Trimmed fields | 40 | |
| Retention rate | 97.69% | |

## 7. Minh chứng

- [Khôi phục nền tảng](../evidence/01-foundation.png)
- [Upload CSV và script](../evidence/01b-upload-csv-script.png)
- [Raw Crawler](../evidence/02-raw-crawler.png)
- [Glue Job Config](../evidence/03-glue-job-config.png)
- [Glue Job Run](../evidence/04-glue-job-succeeded.png)
- [CloudWatch Logs](../evidence/05-cloudwatch-quality.png)
- [Parquet Output](../evidence/06-s3-parquet.png)
- [Curated Crawler](../evidence/07-curated-crawler.png)
- [Resource Tags](../evidence/07b-glue-resource-tags.png)
- [Runtime và DPU](../evidence/12-runtime-dpu.png)

## 8. Mã nguồn và cấu hình

- [PySpark ETL Script](../scripts/glue_etl.py)
- [Glue Job Config](../infra/job-config.json)
- [Job Run Result](../evidence/job-run.json)
- [CloudWatch Output](../evidence/cloudwatch-output.json)

## 9. Khai báo AI

ChatGPT hỗ trợ xây dựng mã nguồn PySpark,
quy tắc làm sạch, kiểm thử nhanh, lệnh AWS CLI
và hướng dẫn triển khai.

Sinh viên trực tiếp thực hiện trên AWS Learner Lab,
kiểm tra kết quả và chịu trách nhiệm giải thích
mã nguồn, cấu hình đã sử dụng.

## 10. Kết luận

Kết luận được cập nhật sau khi Glue Job thực tế
chạy thành công và các kết quả được xác minh.
