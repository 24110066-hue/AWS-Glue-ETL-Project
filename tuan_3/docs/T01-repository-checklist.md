# TUẦN 3 – RÀ SOÁT REPOSITORY VÀ TIẾP NHẬN HỆ THỐNG

**Người thực hiện:** Trần Nguyễn Tân Tiến – 24110061

**Mã nhiệm vụ:** T01

## 1. Mục tiêu

Tiếp nhận mã nguồn, tài liệu và cấu hình ETL Pipeline từ trưởng nhóm để chuẩn bị thực hiện các nhiệm vụ kiểm thử tuần 3.

## 2. Môi trường làm việc

- Hệ điều hành: Windows.
- Công cụ quản lý mã nguồn: Git.
- Repository: AWS-Glue-ETL-Project.
- Branch: main.
- Công cụ kiểm thử: Python, PySpark, AWS CLI và Amazon Athena.
- AWS Region: us-east-1.

## 3. Kiểm tra cấu trúc repository

| Thành phần | Nội dung |
|---|---|
| tuan_1/data/ | Dữ liệu CSV đầu vào |
| tuan_1/scripts/ | Mã nguồn tạo dữ liệu |
| tuan_2/ | Mã nguồn và kết quả triển khai ETL |
| tuan_3/scripts/ | Script ETL tối ưu |
| tuan_3/infra/ | CloudFormation template |
| tuan_3/docs/ | Tài liệu triển khai và kiểm thử |
| tuan_3/diagrams/ | Sơ đồ kiến trúc |
| tuan_3/evidence/vinh/ | Minh chứng triển khai |
| tuan_3/evidence/tien/ | Minh chứng kiểm thử |

## 4. Thông tin hệ thống tiếp nhận

| Tài nguyên | Tên |
|---|---|
| S3 Bucket | aws-glue-etl-24110066-24110061 |
| Glue Database | retail_etl_db |
| Raw Crawler | retail-raw-crawler |
| Glue Job | retail-csv-to-parquet |
| Curated Crawler | retail-curated-crawler |
| Workflow | retail-etl-workflow |
| Optimized Job | retail-csv-to-parquet-optimized |

## 5. Kế hoạch kiểm thử

- Kiểm thử dữ liệu CSV đầu vào.
- Kiểm thử logic xử lý PySpark.
- Đối chiếu dữ liệu CSV và Parquet bằng Athena.
- Kiểm thử tính tương đương trước và sau tối ưu.
- Kiểm tra Workflow và Trigger.
- Rà soát bảo mật, giám sát và IaC.
- Tổng hợp kết quả kiểm thử và minh chứng.

## 6. Kết quả

Repository đã được tiếp nhận để phục vụ quá trình kiểm thử.

Việc kiểm tra sự tồn tại của mã nguồn và tài liệu không thay thế cho kiểm thử chức năng thực tế. Các kết quả kiểm thử chi tiết được trình bày trong T02–T07.

## 7. Minh chứng

![Repository Verification](../evidence/tien/01-repository-verification.png)

## 8. Công cụ hỗ trợ

ChatGPT hỗ trợ hướng dẫn Git, xây dựng checklist và trình bày tài liệu.