# AWS GLUE ETL PIPELINE – CHUYỂN ĐỔI CSV SANG PARQUET BẰNG PYSPARK

<p align="center">
  <strong>PROJECT: ETL PIPELINE WITH AWS GLUE</strong><br>
  <strong>DATA & ANALYTICS</strong><br>
  Học kỳ 1 – Năm học 2026–2027
</p>

---

## 1. GIỚI THIỆU ĐỀ TÀI

**Tên đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.

**Nhóm:** Data & Analytics.

**Môn học:** Cloud Computing.

**Giảng viên hướng dẫn:** Huỳnh Xuân Phụng.

**Học kỳ:** HK1 năm học 2026–2027.

**AWS Region:** US East (N. Virginia) – `us-east-1`.

Đề tài tập trung xây dựng một quy trình ETL (Extract – Transform – Load) sử dụng Amazon Web Services (AWS), trong đó AWS Glue và PySpark đảm nhiệm việc xử lý, chuyển đổi dữ liệu từ định dạng CSV sang Parquet.

Dữ liệu sau khi xử lý được lưu trữ trên Amazon S3, quản lý metadata thông qua AWS Glue Data Catalog và khai thác bằng Amazon Athena.

Dự án được triển khai theo từng giai đoạn trong 4 tuần, từ nghiên cứu kiến trúc, xây dựng môi trường, triển khai ETL, kiểm thử dữ liệu, tối ưu hiệu suất đến tự động hóa và dọn dẹp tài nguyên AWS.

## 2. THÀNH VIÊN THỰC HIỆN

| STT | MSSV | Họ và tên | Vai trò |
|---|---|---|---|
| 1 | 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – AWS Infrastructure |
| 2 | 24110061 | Trần Nguyễn Tân Tiến | Data & Analytics – Testing và Validation |

### Phân công chính

**Nguyễn Hữu Vinh – 24110066**
- Nghiên cứu và thiết kế kiến trúc AWS.
- Thiết lập và quản lý tài nguyên AWS.
- Cấu hình IAM, Amazon S3 và AWS Glue.
- Khôi phục Glue Jobs và Crawlers.
- Triển khai AWS CloudFormation và Glue Workflow.
- Kiểm tra quá trình thực thi ETL.
- Sao lưu dữ liệu và thực hiện Cleanup.
- Tổng hợp tài liệu hạ tầng.

**Trần Nguyễn Tân Tiến – 24110061**
- Kiểm tra môi trường phát triển và repository.
- Kiểm thử dữ liệu bằng PySpark.
- Kiểm thử Baseline và Optimized Glue Job.
- Xác thực dữ liệu bằng Amazon Athena.
- Phân tích dữ liệu và kiểm tra tính tương đương.
- So sánh hiệu suất và DPU-seconds.
- Kiểm tra bảo mật, CloudWatch và Glue Data Catalog.
- Tổng hợp kết quả kiểm thử và báo cáo.

## 3. MỤC TIÊU DỰ ÁN

Các mục tiêu chính:

1. Xây dựng quy trình ETL xử lý dữ liệu bán hàng từ CSV sang Parquet.
2. Sử dụng Amazon S3 để lưu trữ dữ liệu nguồn và dữ liệu sau chuyển đổi.
3. Sử dụng AWS Glue Crawler để tự động khám phá cấu trúc dữ liệu.
4. Sử dụng AWS Glue Data Catalog quản lý metadata.
5. Sử dụng PySpark để xử lý và biến đổi dữ liệu.
6. Phân vùng dữ liệu Parquet theo năm và tháng.
7. Sử dụng Amazon Athena để truy vấn và xác thực dữ liệu.
8. So sánh hiệu suất giữa hai phiên bản Glue Job.
9. Tự động hóa quy trình ETL bằng AWS Glue Workflow và Trigger.
10. Sử dụng AWS CloudFormation để triển khai hạ tầng.
11. Kiểm tra IAM, bảo mật S3 và khả năng giám sát.
12. Thực hiện sao lưu và dọn dẹp tài nguyên AWS sau khi hoàn thành.

## 4. CÔNG NGHỆ VÀ DỊCH VỤ SỬ DỤNG

| Công nghệ / Dịch vụ | Chức năng |
|---|---|
| Python | Ngôn ngữ lập trình |
| PySpark | Xử lý và biến đổi dữ liệu |
| AWS Glue | Thực hiện ETL |
| AWS Glue Crawler | Khám phá cấu trúc dữ liệu |
| Glue Data Catalog | Quản lý metadata |
| Amazon S3 | Lưu trữ dữ liệu |
| Amazon Athena | Truy vấn dữ liệu bằng SQL |
| AWS CloudFormation | Triển khai hạ tầng dưới dạng mã |
| AWS IAM | Quản lý quyền truy cập |
| Amazon CloudWatch | Theo dõi log và hoạt động |
| AWS CLI | Quản lý dịch vụ AWS |
| Git | Quản lý phiên bản mã nguồn |
| GitHub | Lưu trữ repository và tài liệu |
| Visual Studio Code | Môi trường phát triển |

## 5. KIẾN TRÚC TỔNG QUAN HỆ THỐNG

### 5.1. Sơ đồ kiến trúc ETL

![Kiến trúc hệ thống ETL](tuan_3/diagrams/week3-architecture.png)


```text
                 SALES DATA (CSV)
                        |
                        v
                  AMAZON S3
                   RAW ZONE
                        |
                        v
                AWS GLUE CRAWLER
                        |
                        v
               GLUE DATA CATALOG
                  (raw_sales)
                        |
                        v
                 AWS GLUE JOB
                    PySpark
                        |
                        v
              DATA TRANSFORMATION
           - Data Cleaning
           - Data Validation
           - Data Processing
           - Calculate Total Amount
                        |
                        v
                 AMAZON S3
                CURATED ZONE
                 PARQUET
                        |
                        v
                AWS GLUE CRAWLER
                        |
                        v
               GLUE DATA CATALOG
                 curated_sales
                        |
                        v
                  AMAZON ATHENA
                        |
                        v
              DATA ANALYSIS & QUERY
```

### 5.2. Kiến trúc tự động hóa

```text
             AWS GLUE WORKFLOW
                      |
                      v
              SCHEDULED TRIGGER
                      |
                      v
                RAW CRAWLER
                      |
                Crawl SUCCEEDED
                      |
                      v
             CONDITIONAL TRIGGER
                      |
                      v
                GLUE ETL JOB
                      |
                 Job SUCCEEDED
                      |
                      v
             CONDITIONAL TRIGGER
                      |
                      v
              CURATED CRAWLER
                      |
                      v
                DATA CATALOG
```

### 5.3. Luồng dữ liệu

Quy trình xử lý dữ liệu gồm:

- **Raw:** Lưu dữ liệu CSV ban đầu trên Amazon S3.
- **Extract:** AWS Glue Crawler khám phá cấu trúc và tạo metadata.
- **Transform:** AWS Glue Job sử dụng PySpark làm sạch và biến đổi dữ liệu.
- **Load:** Kết quả được lưu dưới dạng Parquet trên Amazon S3.
- **Catalog:** Glue Data Catalog quản lý thông tin bảng và phân vùng.
- **Query:** Amazon Athena thực hiện truy vấn và xác thực dữ liệu.

## 6. CẤU TRÚC DỮ LIỆU

### 6.1. Dữ liệu nguồn

Bộ dữ liệu bán hàng sử dụng định dạng CSV với các trường:

| Trường | Ý nghĩa |
|---|---|
| order_id | Mã đơn hàng |
| order_date | Ngày đặt hàng |
| product | Tên sản phẩm |
| category | Danh mục sản phẩm |
| quantity | Số lượng |
| unit_price | Đơn giá |
| city | Thành phố |

### 6.2. Dữ liệu sau ETL

Sau quá trình xử lý, dữ liệu được bổ sung trường:

- `total_amount`: Tổng giá trị đơn hàng, được tính từ số lượng nhân với đơn giá.

Dữ liệu đầu ra được lưu theo định dạng Parquet và phân vùng theo:

- `year`: Năm.
- `month`: Tháng.

### 6.3. Các bảng trong Glue Data Catalog

| Bảng | Định dạng | Mô tả |
|---|---|---|
| raw_sales | CSV | Dữ liệu bán hàng gốc |
| curated_sales | Parquet | Dữ liệu đã xử lý |
| curated_sales_optimized | Parquet | Dữ liệu từ phiên bản tối ưu |

## 7. TIẾN ĐỘ THỰC HIỆN THEO 4 TUẦN

### TUẦN 1 – NGHIÊN CỨU VÀ THIẾT LẬP HẠ TẦNG

**Mục tiêu:** Nghiên cứu kiến trúc, chuẩn bị môi trường và thiết lập các dịch vụ AWS cần thiết.

Các công việc:

- Nghiên cứu AWS Glue, Amazon S3 và Amazon Athena.
- Tìm hiểu quy trình ETL và định dạng Parquet.
- Thiết kế sơ đồ kiến trúc tổng quan.
- Chuẩn bị tài khoản AWS Academy Learner Lab.
- Thiết lập IAM Role và quyền truy cập.
- Tạo Amazon S3 Bucket.
- Tổ chức các thư mục lưu trữ raw, curated, scripts, temp và athena-results.
- Tạo Glue Database.
- Thiết lập Athena Query Result Location.
- Chuẩn bị bộ dữ liệu CSV và repository GitHub.

**Kết quả:** Hoàn thành nền tảng AWS và cấu trúc ban đầu cho dự án ETL.

### TUẦN 2 – XÂY DỰNG QUY TRÌNH ETL

**Mục tiêu:** Xây dựng và triển khai quy trình chuyển đổi dữ liệu bằng AWS Glue và PySpark.

Các công việc:

- Chuẩn bị dữ liệu CSV.
- Upload dữ liệu lên Amazon S3.
- Tạo Glue Crawler cho dữ liệu nguồn.
- Khám phá metadata thông qua Glue Data Catalog.
- Xây dựng Glue Job bằng PySpark.
- Đọc dữ liệu CSV và thực hiện biến đổi.
- Làm sạch dữ liệu và bổ sung trường tính toán.
- Xuất dữ liệu Parquet.
- Lưu dữ liệu vào thư mục curated trên S3.
- Kiểm tra kết quả chuyển đổi và cấu trúc dữ liệu.

**Kết quả:** Xây dựng được quy trình ETL CSV sang Parquet và lưu trữ dữ liệu sau xử lý trên Amazon S3.

### TUẦN 3 – TRUY VẤN VÀ PHÂN TÍCH DỮ LIỆU

**Mục tiêu:** Kiểm tra khả năng truy vấn, phân tích và quản lý dữ liệu sau ETL.

Các công việc:

- Sử dụng Glue Crawler khám phá dữ liệu đầu ra.
- Cập nhật Glue Data Catalog.
- Tạo và kiểm tra các bảng dữ liệu.
- Sử dụng Amazon Athena thực hiện truy vấn SQL.
- Kiểm tra số lượng bản ghi.
- Kiểm tra dữ liệu trùng lặp.
- Kiểm tra dữ liệu không hợp lệ.
- Phân tích doanh thu.
- Kiểm tra dữ liệu phân vùng.
- Kiểm tra khả năng truy vấn trên dữ liệu Parquet.

**Kết quả:** Hoàn thiện quy trình truy vấn và xác thực dữ liệu thông qua Amazon Athena.

### TUẦN 4 – KIỂM THỬ, TỐI ƯU VÀ HOÀN THIỆN DỰ ÁN

**Mục tiêu:** Đánh giá toàn bộ quy trình ETL, tối ưu hiệu suất, tự động hóa và hoàn thiện tài liệu bàn giao.

Các công việc:

- Kiểm tra repository và môi trường phát triển.
- Kiểm thử dữ liệu bằng PySpark.
- Xác thực kết quả ETL bằng Athena.
- So sánh Baseline và Optimized Glue Job.
- Phân tích thời gian chạy và DPU-seconds.
- Triển khai AWS Glue Workflow.
- Triển khai hạ tầng bằng CloudFormation.
- Kiểm tra Scheduled Trigger và Conditional Trigger.
- Kiểm tra IAM, S3 và Glue Data Catalog.
- Kiểm tra CloudWatch Log Groups.
- Sao lưu dữ liệu và kết quả.
- Dọn dẹp tài nguyên AWS.
- Hoàn thiện README, báo cáo, phân công và Worklog.

**Kết quả:** Hoàn thiện kiểm thử, tối ưu, tự động hóa, sao lưu và bàn giao dự án.

## 8. KẾT QUẢ KIỂM THỬ VÀ TỐI ƯU

### 8.1. Kiểm thử PySpark

Theo báo cáo kiểm thử Week 4:

- Hoàn thành 43 bài kiểm thử.
- Kiểm tra chất lượng dữ liệu nguồn.
- Kiểm tra kết quả Baseline ETL.
- Kiểm tra kết quả Optimized ETL.
- Đối chiếu tính tương đương dữ liệu.

### 8.2. Xác thực bằng Amazon Athena

Thực hiện 7 truy vấn kiểm tra:

- Kiểm tra số lượng bản ghi.
- Kiểm tra dữ liệu trùng lặp.
- Kiểm tra dữ liệu không hợp lệ.
- Kiểm tra tổng doanh thu.
- Kiểm tra phân vùng năm và tháng.
- Kiểm tra dữ liệu sau tối ưu.
- Đối chiếu dữ liệu giữa hai phiên bản ETL.

### 8.3. So sánh hiệu suất

Kết quả chạy thử Glue Job:

| Tiêu chí | Baseline | Optimized |
|---|---:|---:|
| Trạng thái | SUCCEEDED | SUCCEEDED |
| Thời gian chạy | 99 giây | 88 giây |
| DPU-seconds | 199 | 177 |
| Worker Type | G.1X | G.1X |
| Số Workers | 2 | 2 |
| Max Concurrent Runs | 1 | 1 |

**Kết quả tối ưu:**

- Thời gian chạy giảm khoảng 11,11%.
- DPU-seconds giảm khoảng 11,06%.
- Hai phiên bản cho kết quả dữ liệu tương đương theo các truy vấn xác thực.

### 8.4. Kiểm thử AWS Glue Workflow

| Nội dung | Kết quả |
|---|---|
| CloudFormation Stack | CREATE_COMPLETE |
| Workflow | retail-etl-workflow |
| Max Concurrent Runs | 1 |
| Workflow Run | COMPLETED |
| Tổng số hành động | 3 |
| Thành công | 3 |
| Thất bại | 0 |

### 8.5. Kiểm tra bảo mật và giám sát

Các nội dung đã được kiểm tra:

- IAM Role LabRole.
- Cấu hình thực thi Glue Jobs.
- Cấu hình Glue Crawlers.
- S3 Block Public Access.
- S3 Server-Side Encryption AES256.
- Resource Tags.
- Glue Data Catalog.
- Athena Workgroup.
- CloudWatch Log Groups.
- Glue Job Execution History.

## 9. QUẢN LÝ TÀI NGUYÊN VÀ CHI PHÍ

Các tài nguyên AWS được sử dụng trong dự án:

| Dịch vụ | Chức năng |
|---|---|
| AWS Glue | ETL và Workflow |
| Amazon S3 | Lưu trữ dữ liệu |
| AWS Glue Data Catalog | Metadata |
| Amazon Athena | Truy vấn dữ liệu |
| AWS CloudFormation | Quản lý hạ tầng |
| Amazon CloudWatch | Giám sát |

Các biện pháp tối ưu:

- Sử dụng định dạng Parquet để lưu trữ dữ liệu phân tích.
- Phân vùng dữ liệu theo năm và tháng.
- So sánh thời gian chạy và DPU-seconds.
- Giới hạn số lượng Worker phù hợp.
- Giới hạn số lần chạy đồng thời.
- Dọn dẹp tài nguyên không còn sử dụng.
- Sao lưu dữ liệu trước khi xóa tài nguyên.

## 10. SAO LƯU VÀ CLEANUP

Quá trình Cleanup được thực hiện theo hai giai đoạn.

### 10.1. T07 – CloudFormation Cleanup

- Xóa CloudFormation Stack `retail-etl-week4-stack`.
- Xác nhận Stack không còn tồn tại.
- Kiểm tra Glue Jobs và Crawlers vẫn còn.
- Kiểm tra Glue Database vẫn còn.
- Kiểm tra dữ liệu S3 vẫn được bảo toàn.

### 10.2. V05 – Final AWS Cleanup

Sau khi sao lưu dữ liệu:

- Xóa hai Glue Jobs.
- Xóa hai Glue Crawlers.
- Xóa ba Glue Catalog Tables.
- Xóa Glue Database `retail_etl_db`.
- Xóa S3 Bucket.
- Kiểm tra lại các tài nguyên sau Cleanup.

### 10.3. Dữ liệu backup

Dữ liệu backup được lưu tại:

` tuan_4/results/vinh/V05/ `

Thư mục chứa Đối chiếu thư mục tuan_4/results/vinh/V05/ trên GitHub, bản sao lưu có 207 tệp, tổng dung lượng 1.118.114 byte. Số tệp đã loại hai đối tượng đánh dấu thư mục S3 có kích thước 0 byte.

**Lưu ý:** Sau khi hoàn thành V05, các tài nguyên AWS của pipeline đã được dọn dẹp. Muốn chạy lại hệ thống cần triển khai và cấu hình lại các tài nguyên cần thiết.

## 11. CẤU TRÚC REPOSITORY

```text
AWS-Glue-ETL-Project/
│
├── README.md
│
├── tuan_1/
│   ├── docs/
│   ├── diagrams/
│   ├── scripts/
│   └── data/
│
├── tuan_2/
│   └── (Tài liệu và kết quả Tuần 2)
│
├── tuan_3/
│   └── (Tài liệu và kết quả Tuần 3)
│
└── tuan_4/
    │
    ├── README.md
    │
    ├── docs/
    │   ├── bao_cao_tuan_4.md
    │   ├── phan_cong_cong_viec.md
    │   ├── worklog.csv
    │   ├── T01-repository-environment-check.md
    │   ├── T02-pyspark-testing.md
    │   ├── T03-athena-validation.md
    │   ├── T04-optimization-validation.md
    │   ├── T05-workflow-cloudformation-validation.md
    │   ├── T06-aws-security-resource-inventory.md
    │   ├── T07-cloudformation-cleanup.md
    │   └── T08-testing-summary-handover.md
    │
    ├── evidence/
    │   ├── tien/
    │   └── vinh/
    │
    ├── infra/
    │   ├── v03/
    │   ├── v04/
    │   └── v05/
    │
    ├── results/
    │   ├── tien/
    │   └── vinh/
    │       └── V05/
    │
    └── sql/
```

## 12. HƯỚNG DẪN TRIỂN KHAI LẠI

Để triển khai lại dự án trong môi trường AWS mới:

**Bước 1:** Chuẩn bị tài khoản AWS và cấu hình AWS CLI.

**Bước 2:** Sử dụng IAM LabRole có sẵn trong AWS Academy Learner Lab. Không tạo IAM User hoặc IAM Role mới.

**Bước 3:** Tạo S3 Bucket và các thư mục raw, curated, scripts, temp và athena-results.

**Bước 4:** Upload dữ liệu CSV và các script PySpark lên S3.

**Bước 5:** Tạo Glue Database và Glue Crawlers.

**Bước 6:** Triển khai Glue Jobs để thực hiện ETL.

**Bước 7:** Chạy Crawler và kiểm tra bảng trong Glue Data Catalog.

**Bước 8:** Sử dụng Athena để kiểm tra dữ liệu.

**Bước 9:** Triển khai Workflow và Trigger bằng CloudFormation.

**Bước 10:** Kiểm tra log, hiệu suất và kết quả ETL.

Lưu ý: Các tài nguyên đã được xóa trong giai đoạn Cleanup nên không thể sử dụng trực tiếp cấu hình AWS cũ nếu chưa triển khai lại.

## 13. TÀI LIỆU VÀ MINH CHỨNG

Các tài liệu và kết quả được lưu trong repository:

| Thư mục | Nội dung |
|---|---|
| tuan_1/docs | Nghiên cứu và thiết kế |
| tuan_1/diagrams | Sơ đồ kiến trúc |
| tuan_1/scripts | Script tạo dữ liệu |
| tuan_2 | Tài liệu và kết quả Tuần 2 |
| tuan_3 | Tài liệu và kết quả Tuần 3 |
| tuan_4/docs | Báo cáo và tài liệu kiểm thử |
| tuan_4/evidence | Ảnh minh chứng |
| tuan_4/infra | Cấu hình và kết quả hạ tầng |
| tuan_4/results | Kết quả thực nghiệm và backup |
| tuan_4/sql | Truy vấn SQL |

## 14. KẾT LUẬN

Qua 4 tuần thực hiện, nhóm đã nghiên cứu, xây dựng và kiểm thử quy trình ETL sử dụng AWS Glue và PySpark để chuyển đổi dữ liệu CSV sang Parquet.

Dự án đã thực hiện các nội dung chính:

- Thiết kế kiến trúc Data Pipeline.
- Xây dựng quy trình ETL.
- Lưu trữ dữ liệu trên Amazon S3.
- Quản lý metadata bằng Glue Data Catalog.
- Truy vấn dữ liệu bằng Amazon Athena.
- Kiểm thử và tối ưu Glue Job.
- Tự động hóa bằng AWS Glue Workflow.
- Triển khai hạ tầng bằng CloudFormation.
- Kiểm tra bảo mật và giám sát.
- Sao lưu dữ liệu và Cleanup tài nguyên.

Thông qua đề tài, các thành viên có cơ hội thực hành quy trình xử lý dữ liệu trên nền tảng Cloud Computing, hiểu rõ hơn cách kết hợp các dịch vụ AWS trong một hệ thống Data Engineering thực tế.

Repository được lưu trữ trên GitHub nhằm phục vụ việc quản lý mã nguồn, theo dõi tiến độ, lưu trữ minh chứng và bàn giao dự án.

---

## 15. THÔNG TIN REPOSITORY

**GitHub:** https://github.com/24110066-hue/AWS-Glue-ETL-Project

**Nhóm:** Data & Analytics

**Thành viên:**
- Nguyễn Hữu Vinh – 24110066
- Trần Nguyễn Tân Tiến – 24110061

**Giảng viên hướng dẫn:** Huỳnh Xuân Phụng

**Môn học:** Cloud Computing

**Học kỳ:** HK1 – 2026–2027

**KẾT THÚC DỰ ÁN**

## BÁO CÁO VÀ TÀI LIỆU NGHIỆM THU CUỐI KỲ

- [Báo cáo tổng kết cả 4 tuần](tuan_4/docs/bao_cao_cuoi_ky.md)
- [Báo cáo tuần 4 và SHA từng nhiệm vụ](tuan_4/docs/bao_cao_tuan_4.md)
- [Worklog tuần 4](tuan_4/docs/worklog.csv)
- [Sơ đồ kiến trúc](tuan_3/diagrams/week3-architecture.png)
- [Báo cáo Cleanup cuối kỳ](tuan_4/docs/final-resource-cleanup.md)

