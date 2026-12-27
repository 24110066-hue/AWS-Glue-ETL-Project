# V02 – Khôi phục tài nguyên AWS Glue

## 1. Thông tin thực hiện

- Sinh viên: Nguyễn Hữu Vinh
- MSSV: 24110066
- Ngày thực hiện: 27/12/2026
- AWS Account ID: 895744494442
- Region: us-east-1
- IAM Role: LabRole

## 2. Mục tiêu

Khôi phục các tài nguyên AWS Glue đã được cleanup ở tuần 3, chuẩn bị môi trường triển khai CloudFormation Stack và kiểm thử tổng thể ETL Pipeline trong tuần 4.

## 3. Kiểm tra tài nguyên hiện có

- S3 Bucket: aws-glue-etl-24110066-24110061.
- Dữ liệu nguồn sales.csv: 545.887 bytes.
- Hai script ETL gốc và tối ưu vẫn tồn tại trên S3.
- Glue Database: retail_etl_db.
- Các bảng raw_sales, curated_sales và curated_sales_optimized vẫn tồn tại.
- Trước khi khôi phục, số lượng Glue Jobs và Crawlers đều bằng 0.

## 4. Kết quả khôi phục

| Tài nguyên | Kết quả |
|---|---|
| retail-raw-crawler | READY |
| retail-curated-crawler | READY |
| retail-csv-to-parquet | Created |
| retail-csv-to-parquet-optimized | Created |

Cả hai Glue Jobs sử dụng Glue Version 5.0, Worker Type G.1X, 2 Workers, Execution Class STANDARD, Timeout 15 phút, Max Concurrent Runs bằng 1 và Max Retries bằng 0.

Glue Job tối ưu sử dụng thư mục đầu ra riêng biệt để tránh ghi đè dữ liệu của Glue Job gốc.

## 5. Kiểm tra quản lý tài nguyên

Cả bốn tài nguyên được gắn và xác minh đầy đủ các Tags:

- Project: aws-glue-etl
- Owner: 24110066-24110061
- Environment: Week4

Không tạo thêm IAM Role, không sử dụng tài nguyên vượt giới hạn Learner Lab.

## 6. Kiểm soát chi phí

Tái sử dụng S3 Bucket, dữ liệu nguồn, script ETL và Glue Database từ các tuần trước.

Không chạy Glue Jobs hoặc Crawlers trong V02 để tránh phát sinh chi phí kiểm thử trùng lặp. Kiểm thử thực tế sẽ được thực hiện thông qua Workflow ở nhiệm vụ V03.

## 7. Minh chứng

Thư mục minh chứng: tuan_4/evidence/vinh/

- 02-existing-resources-verification: Kiểm tra tài nguyên trước khi khôi phục.
- 03-crawlers-restored: Khôi phục thành công hai Crawlers.
- 04-glue-jobs-restored: Khôi phục thành công hai Glue Jobs.
- 05-resource-tags-verification: Xác minh Tags của bốn tài nguyên.

Các file cấu hình thực tế được lưu tại tuan_4/infra/.

## 8. Sử dụng AI

Sử dụng ChatGPT để hỗ trợ phân tích cấu hình, xây dựng lệnh AWS CLI và soạn thảo báo cáo. Sinh viên trực tiếp thực hiện các lệnh trên AWS Learner Lab và kiểm tra kết quả thực tế.

## 9. Kết luận

V02 đạt yêu cầu khôi phục và xác minh cấu hình tài nguyên. Hai Glue Jobs và hai Crawlers đã được tạo thành công, sẵn sàng cho V03 triển khai CloudFormation Stack. Kết quả thực thi ETL sẽ được xác minh ở nhiệm vụ tiếp theo.