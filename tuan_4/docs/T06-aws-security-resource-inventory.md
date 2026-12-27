# TUẦN 4 – T06: KIỂM TRA BẢO MẬT AWS, GIÁM SÁT VÀ THỐNG KÊ TÀI NGUYÊN

**Sinh viên:** Trần Nguyễn Tân Tiến  
**MSSV:** 24110061  
**Đề tài:** ETL Pipeline with AWS Glue (PySpark)  
**AWS Region:** us-east-1  
**AWS Account:** 895744494442  
**Ngày thực hiện:** 27/12/2026

---

## 1. Mục tiêu

Các mục tiêu của nhiệm vụ này bao gồm:

- Kiểm tra quyền IAM và cấu hình bảo mật của các AWS Glue Job.
- Kiểm tra cấu hình AWS Glue Crawler và trạng thái thực thi.
- Xác minh các thiết lập bảo mật của Amazon S3, mã hóa dữ liệu và hạn chế truy cập công khai.
- Kiểm tra việc gắn thẻ tài nguyên (Resource Tags) trên các dịch vụ AWS.
- Kiểm tra cơ sở dữ liệu và các bảng trong AWS Glue Data Catalog.
- Kiểm tra cấu hình Amazon Athena và giám sát thông qua CloudWatch.
- Thống kê các tài nguyên AWS và đối tượng S3 được sử dụng trong ETL Pipeline.

## 2. Kiểm tra IAM và bảo mật AWS Glue Job

Dự án sử dụng IAM Role có sẵn với tên `LabRole`.

**IAM Role ARN:**

`arn:aws:iam::895744494442:role/LabRole`

Đã tiến hành kiểm tra hai Glue Job của dự án:

| Cấu hình | Baseline Job | Optimized Job |
|---|---|---|
| Tên Job | retail-csv-to-parquet | retail-csv-to-parquet-optimized |
| IAM Role | LabRole | LabRole |
| Glue Version | 5.0 | 5.0 |
| Worker Type | G.1X | G.1X |
| Số lượng Worker | 2 | 2 |
| Số lần chạy đồng thời tối đa | 1 | 1 |
| Thời gian chờ tối đa | 15 phút | 15 phút |
| Số lần thử lại tối đa | 0 | 0 |

Cả hai Glue Job đều sử dụng chung IAM Role và giới hạn tài nguyên đã cấu hình.

## 3. Kiểm tra bảo mật AWS Glue Crawler

Dự án có hai Crawler được kiểm tra:

| Crawler | IAM Role | Database | Trạng thái |
|---|---|---|---|
| retail-raw-crawler | LabRole | retail_etl_db | READY |
| retail-curated-crawler | LabRole | retail_etl_db | READY |

Đường dẫn S3 mục tiêu:

- Raw Crawler: `s3://aws-glue-etl-24110066-24110061/raw/sales/`
- Curated Crawler: `s3://aws-glue-etl-24110066-24110061/curated/sales/`

Cả hai Crawler đều có trạng thái lần thu thập dữ liệu gần nhất là `SUCCEEDED`, cho thấy quá trình thu thập và cập nhật thông tin dữ liệu đã hoàn thành thành công.

## 4. Kiểm tra bảo mật Amazon S3

Bucket S3 của dự án:

`aws-glue-etl-24110066-24110061`

### 4.1. Kiểm tra vị trí Bucket

Kết quả lệnh kiểm tra trả về `LocationConstraint: null`, cho biết Bucket được tạo tại khu vực AWS mặc định US East (N. Virginia), tương ứng với `us-east-1`.

### 4.2. Kiểm tra Block Public Access

Cả bốn thiết lập hạn chế truy cập công khai đều được bật:

- BlockPublicAcls: true
- IgnorePublicAcls: true
- BlockPublicPolicy: true
- RestrictPublicBuckets: true

Các thiết lập này giúp ngăn chặn việc cấp quyền truy cập công khai ngoài ý muốn đối với dữ liệu trong Bucket.

### 4.3. Kiểm tra mã hóa mặc định

Bucket sử dụng cơ chế mã hóa phía máy chủ SSE-S3 với khóa do Amazon S3 quản lý.

Thuật toán mã hóa: `AES256`

Đồng thời, loại mã hóa SSE-C bị chặn theo cấu hình hiện tại.

### 4.4. Kiểm tra trạng thái Bucket Policy

Lệnh `GetBucketPolicyStatus` trả về lỗi `NoSuchBucketPolicy`, cho biết Bucket hiện không có Bucket Policy được cấu hình.

Điều này không đồng nghĩa với việc Bucket đang công khai. Cả bốn thiết lập Block Public Access vẫn được bật, góp phần bảo vệ dữ liệu khỏi truy cập công khai ngoài ý muốn.

## 5. Kiểm tra Resource Tags

Dự án sử dụng hệ thống gắn thẻ tài nguyên thống nhất:

| Khóa (Key) | Giá trị (Value) |
|---|---|
| Project | aws-glue-etl |
| Environment | Week4 |
| Owner | 24110066-24110061 |

Các thẻ đã được xác minh trên:

- Amazon S3 Bucket.
- Baseline Glue Job.
- Optimized Glue Job.
- Raw Glue Crawler.
- Curated Glue Crawler.
- CloudFormation Stack.

Việc sử dụng Resource Tags giúp phân loại, nhận diện chủ sở hữu và quản lý tài nguyên AWS thuận tiện hơn.

## 6. Kiểm tra AWS Glue Data Catalog

Tên Database: `retail_etl_db`

Đã xác minh ba bảng dữ liệu:

| Tên bảng | Định dạng | Khóa phân vùng |
|---|---|---|
| raw_sales | CSV | Không có |
| curated_sales | Parquet | year, month |
| curated_sales_optimized | Parquet | year, month |

Các bảng đều trỏ đến đúng vị trí lưu trữ tương ứng trên Amazon S3.

Trong đó:

- `raw_sales`: Lưu trữ dữ liệu CSV ban đầu.
- `curated_sales`: Lưu trữ dữ liệu đã xử lý theo phương pháp Baseline dưới định dạng Parquet.
- `curated_sales_optimized`: Lưu trữ dữ liệu đã tối ưu dưới định dạng Parquet.

Hai bảng Curated sử dụng phân vùng theo năm và tháng nhằm hỗ trợ truy vấn dữ liệu hiệu quả hơn.

## 7. Kiểm tra Amazon Athena và CloudWatch

### 7.1. Amazon Athena

Workgroup: `primary`

Trạng thái: `ENABLED`

Kết quả kiểm tra trường ResultConfiguration.OutputLocation trả về `null`. Do đó, chưa ghi nhận được vị trí lưu kết quả truy vấn thông qua trường cấu hình này.

### 7.2. Amazon CloudWatch

Đã kiểm tra các Log Group phục vụ giám sát AWS Glue Job:

| Log Group | Dung lượng đã lưu | Thời gian lưu trữ |
|---|---:|---|
| /aws-glue/jobs/error | 1.979.316 bytes | Chưa cấu hình |
| /aws-glue/jobs/logs-v2 | 0 bytes | Chưa cấu hình |
| /aws-glue/jobs/output | 3.366 bytes | Chưa cấu hình |

Các Log Group đã tồn tại và cung cấp vị trí để kiểm tra nhật ký thực thi của Glue Job.

Lưu ý: Giá trị Retention trả về `None`, nghĩa là chưa thiết lập thời gian lưu trữ nhật ký cụ thể.

### 7.3. Lịch sử thực thi Glue Job

| Glue Job | Trạng thái | Thời gian chạy | DPU Seconds |
|---|---|---:|---:|
| Baseline | SUCCEEDED | 99 giây | 199 |
| Optimized | SUCCEEDED | 88 giây | 177 |

Cả hai Glue Job đều thực thi thành công.

Kết quả cho thấy phiên bản Optimized có thời gian chạy và mức tiêu thụ DPU thấp hơn phiên bản Baseline.

## 8. Thống kê tài nguyên AWS

Các tài nguyên của dự án đã được kiểm tra:

| Tài nguyên | Số lượng | Trạng thái |
|---|---:|---|
| CloudFormation Stack | 1 | CREATE_COMPLETE |
| Glue Jobs | 2 | Khả dụng |
| Glue Crawlers | 2 | Khả dụng |
| Glue Workflows | 1 | Khả dụng |
| Glue Catalog Tables | 3 | Khả dụng |

### 8.1. Thống kê đối tượng S3

| Đường dẫn S3 | Số đối tượng | Tổng dung lượng |
|---|---:|---:|
| raw/sales/ | 2 | 545.887 bytes |
| curated/sales/ | 96 | 383.138 bytes |
| experimental/curated/sales/ | 12 | 136.181 bytes |

Kết quả cho thấy bộ dữ liệu Optimized có số lượng file Parquet ít hơn và dung lượng lưu trữ thấp hơn so với bộ dữ liệu Baseline.

### 8.2. Xuất kết quả thống kê

Các kết quả kiểm tra tài nguyên AWS được xuất thành các file JSON và TXT:

- stack-inventory.json
- glue-jobs.json
- glue-crawlers.json
- glue-workflows.json
- glue-tables.json
- s3-object-inventory.txt

Cả năm file JSON đều vượt qua bước kiểm tra cú pháp và phân tích dữ liệu JSON.

Các file được lưu tại:

`tuan_4/results/tien/T06/`

## 9. Minh chứng thực hiện

Các ảnh minh chứng được lưu tại:

`tuan_4/evidence/tien/`

| Ảnh minh chứng | Nội dung |
|---|---|
| 32 | Kiểm tra IAM và bảo mật Glue Job |
| 33 | Kiểm tra bảo mật Crawler |
| 34 | Kiểm tra bảo mật S3 |
| 35 | Kiểm tra Resource Tags |
| 36 | Kiểm tra Glue Data Catalog |
| 37 | Kiểm tra Athena và CloudWatch |
| 38 | Thống kê tài nguyên AWS |

Các kết quả AWS đã xuất được lưu tại:

`tuan_4/results/tien/T06/`

## 10. Kết luận

Nhiệm vụ T06 đã hoàn thành việc kiểm tra cấu hình bảo mật, quyền thực thi IAM, Glue Jobs, Crawlers, bảo vệ S3 Bucket, Resource Tags, Glue Data Catalog và thống kê tài nguyên AWS.

Cả hai Glue Job Baseline và Optimized đều thực thi thành công. Các tài nguyên của dự án đã được kiểm tra và xuất kết quả phục vụ công tác lưu trữ, báo cáo và đối chiếu.

Thông qua quá trình kiểm tra, nhóm cũng xác định được một số cấu hình có thể cải thiện trong tương lai, bao gồm thiết lập thời gian lưu trữ CloudWatch Logs và cấu hình vị trí lưu kết quả truy vấn Athena.

**Kết quả: Hoàn thành kiểm tra bảo mật AWS, giám sát và thống kê tài nguyên.**