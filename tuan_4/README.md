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
- Nguyễn Hữu Vinh: 39 ảnh minh chứng.

Kết quả JSON, TXT và dữ liệu sao lưu được lưu trong thư mục results.

## 7. Dọn dẹp và bàn giao

Quá trình Cleanup được thực hiện theo hai giai đoạn:

**Giai đoạn 1 – T07: CloudFormation Cleanup**
- Xóa CloudFormation Stack `retail-etl-week4-stack`.
- Xóa Glue Workflow và ba Trigger liên quan.
- Giữ lại hai Glue Jobs, hai Glue Crawlers, Glue Database và S3 Bucket để bảo toàn dữ liệu ETL.

**Giai đoạn 2 – V05: Final AWS Resource Cleanup**
- Sao lưu toàn bộ dữ liệu S3 trước khi xóa.
- Xóa hai Glue Jobs và hai Glue Crawlers.
- Xóa các bảng và Glue Database.
- Xóa S3 Bucket của dự án.
- Kiểm tra trạng thái tài nguyên sau Cleanup.

Dữ liệu sao lưu của Nguyễn Hữu Vinh được lưu tại:
`tuan_4/results/vinh/V05/`

## 8. Kết luận
Tuần 4 đã hoàn thành các nội dung kiểm thử, xác thực dữ liệu, tối ưu ETL, tự động hóa Workflow, kiểm tra bảo mật và dọn dẹp tài nguyên.

Các báo cáo, kết quả và ảnh minh chứng được lưu trong repository để phục vụ kiểm tra, đánh giá và bàn giao dự án.
