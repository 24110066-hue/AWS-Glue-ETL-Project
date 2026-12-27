```powershell
# ===== V06 - COMPLETE README DOCUMENTATION =====

@'
# AWS Glue ETL Project – Retail Sales Pipeline

## 1. Giới thiệu
Dự án xây dựng quy trình ETL xử lý dữ liệu bán hàng bằng AWS Glue và PySpark. Mục tiêu là chuyển đổi dữ liệu CSV sang Parquet, tối ưu hiệu suất, phân vùng dữ liệu và khai thác kết quả bằng Amazon Athena.

## 2. Thành viên nhóm

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – AWS Infrastructure, Glue, CloudFormation và Cleanup |
| 24110061 | Trần Nguyễn Tân Tiến | Data & Analytics – PySpark, Athena, Optimization, Security và Validation |

## 3. Công nghệ sử dụng
- Amazon S3: Lưu trữ dữ liệu.
- AWS Glue: ETL, Crawlers và Data Catalog.
- PySpark: Xử lý dữ liệu.
- Apache Parquet: Lưu trữ dữ liệu đầu ra.
- Amazon Athena: Truy vấn SQL.
- AWS CloudFormation: Infrastructure as Code.
- AWS CloudWatch: Giám sát và log.
- Python, Git và GitHub.

## 4. Kiến trúc hệ thống

```text
Source CSV
    |
    v
Amazon S3 - Raw
    |
    v
AWS Glue Crawler
    |
    v
Glue Data Catalog
    |
    v
AWS Glue ETL Job (PySpark)
    |
    v
Transform and Partition
    |
    v
Amazon S3 - Curated (Parquet)
    |
    v
AWS Glue Crawler
    |
    v
Amazon Athena
    |
    v
Data Validation and Analytics
```

## 5. Nội dung thực hiện

- Tuần 1: Nghiên cứu kiến trúc, cấu hình AWS, IAM, S3, Glue Database và Athena.
- Tuần 2: Xây dựng và kiểm thử quy trình ETL CSV sang Parquet.
- Tuần 3: Hoàn thiện Glue Job, phân vùng dữ liệu và truy vấn Athena.
- Tuần 4: Kiểm thử PySpark, xác thực dữ liệu, tối ưu hiệu suất, triển khai Workflow bằng CloudFormation, kiểm tra bảo mật và Cleanup.

## 6. Kết quả nổi bật
- PySpark: 43 bài kiểm thử thành công.
- Athena: 7 truy vấn kiểm tra thành công.
- Baseline ETL: 99 giây, 199 DPU-seconds.
- Optimized ETL: 88 giây, 177 DPU-seconds.
- Workflow: COMPLETED, 3/3 hành động thành công.
- Kiểm tra IAM, S3 Encryption, Block Public Access và Resource Tags.
- Hoàn thành sao lưu và dọn dẹp tài nguyên AWS.

## 7. Cấu trúc Repository

```text
AWS-Glue-ETL-Project/
├── tuan_1/
├── tuan_2/
├── tuan_3/
├── tuan_4/
│   ├── docs/
│   ├── evidence/
│   │   ├── tien/
│   │   └── vinh/
│   ├── infra/
│   ├── results/
│   │   ├── tien/
│   │   └── vinh/
│   └── sql/
├── README.md
└── .gitignore
```

## 8. Tài liệu và minh chứng
Báo cáo, kết quả kiểm thử, cấu hình hạ tầng và ảnh minh chứng được lưu trong thư mục tương ứng của từng tuần.

## 9. Trạng thái dự án
Dự án đã hoàn thành các nội dung triển khai, kiểm thử, xác thực, tối ưu hóa và dọn dẹp AWS theo phạm vi báo cáo.

Lưu ý: Tài nguyên AWS đã được dọn dẹp sau khi sao lưu. Muốn chạy lại hệ thống cần triển khai lại hạ tầng.

---
Project: ETL Pipeline with AWS Glue (PySpark)
Group: Data & Analytics
AWS Region: us-east-1
Academic Year: 2026–2027
'@ | Set-Content README.md -Encoding UTF8

@'
# TUẦN 4 – KIỂM THỬ, TỐI ƯU VÀ HOÀN THIỆN ETL PIPELINE

## 1. Thông tin nhóm

| MSSV | Họ và tên | Phụ trách |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | V01–V05 |
| 24110061 | Trần Nguyễn Tân Tiến | T01–T08 |

## 2. Mục tiêu
- Kiểm tra môi trường và repository.
- Kiểm thử ETL bằng PySpark.
- Xác thực dữ liệu bằng Athena.
- Đánh giá hiệu suất và chi phí.
- Triển khai Glue Workflow bằng CloudFormation.
- Kiểm tra IAM, S3, Glue Data Catalog và CloudWatch.
- Sao lưu và dọn dẹp tài nguyên AWS.

## 3. Phân công công việc

### Nguyễn Hữu Vinh

| Công việc | Nội dung |
|---|---|
| V01 | Kiểm tra môi trường AWS và tài nguyên |
| V02 | Khôi phục Glue Jobs, Crawlers và Tags |
| V03 | Triển khai CloudFormation và Workflow |
| V04 | Kiểm thử tổng thể và tối ưu hiệu suất |
| V05 | Sao lưu dữ liệu và dọn dẹp AWS |

### Trần Nguyễn Tân Tiến

| Công việc | Nội dung |
|---|---|
| T01 | Kiểm tra repository và môi trường |
| T02 | Kiểm thử PySpark và ETL |
| T03 | Xác thực dữ liệu bằng Athena |
| T04 | Kiểm tra tối ưu hiệu suất và chi phí |
| T05 | Kiểm tra CloudFormation và Workflow |
| T06 | Kiểm tra bảo mật, giám sát và tài nguyên |
| T07 | Kiểm tra Cleanup và bảo toàn tài nguyên |
| T08 | Tổng hợp kiểm thử và bàn giao |

## 4. Kết quả thực hiện
- PySpark: 43 bài kiểm thử thành công.
- Athena: 7 truy vấn kiểm tra thành công.
- Baseline: 99 giây, 199 DPU-seconds.
- Optimized: 88 giây, 177 DPU-seconds.
- Workflow: COMPLETED, 3/3 hành động thành công.
- CloudFormation: CREATE_COMPLETE trước khi Cleanup.
- Kiểm tra IAM, S3 Encryption, Block Public Access và Resource Tags.
- Hoàn thành sao lưu dữ liệu và dọn dẹp tài nguyên AWS.

## 5. Cấu trúc thư mục

```text
tuan_4/
├── README.md
├── docs/
│   ├── T01-repository-environment-check.md
│   ├── T02-pyspark-testing.md
│   ├── T03-athena-validation.md
│   ├── T04-optimization-validation.md
│   ├── T05-workflow-cloudformation-validation.md
│   ├── T06-aws-security-resource-inventory.md
│   ├── T07-cloudformation-cleanup.md
│   └── T08-testing-summary-handover.md
├── evidence/
│   ├── tien/
│   └── vinh/
├── infra/
├── results/
│   ├── tien/
│   └── vinh/
└── sql/
```

## 6. Minh chứng
- Trần Nguyễn Tân Tiến: 41 ảnh minh chứng.
- Nguyễn Hữu Vinh: 33 ảnh minh chứng.

Kết quả JSON, TXT và dữ liệu sao lưu được lưu trong thư mục results.

## 7. Dọn dẹp và bàn giao
- Xóa CloudFormation Workflow stack.
- Xóa Glue Jobs và Crawlers theo kế hoạch Cleanup.
- Xóa các bảng và Glue Database.
- Sao lưu dữ liệu S3 trước khi xóa bucket.
- Xác nhận tài nguyên AWS đã được dọn dẹp.

Dữ liệu sao lưu của Vinh được lưu trong results/vinh/V05/.

## 8. Kết luận
Tuần 4 đã hoàn thành các nội dung kiểm thử, xác thực dữ liệu, tối ưu ETL, tự động hóa Workflow, kiểm tra bảo mật và dọn dẹp tài nguyên.

Các báo cáo, kết quả và ảnh minh chứng được lưu trong repository để phục vụ kiểm tra, đánh giá và bàn giao dự án.
'@ | Set-Content tuan_4/README.md -Encoding UTF8

# ===== VALIDATION =====

Write-Host "`n===== README VALIDATION =====" -ForegroundColor Green

Get-Item README.md, tuan_4/README.md |
    Select-Object FullName, Length

Write-Host "`n===== GIT COMMIT AND PUSH =====" -ForegroundColor Cyan

git add README.md tuan_4/README.md
git diff --cached --stat
git commit -m "Week 4: Complete Vietnamese project documentation"
git push origin main

Write-Host "`n===== FINAL GIT STATUS =====" -ForegroundColor Green
git status
```

