# Tuần 1 — Khảo sát, thiết kế và triển khai nền tảng

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng  
**Nhóm đề tài:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab – `us-east-1`

## 1. Thành viên nhóm

| MSSV | Họ và tên | Vai trò |
| --- | --- | --- |
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm |
| 24110061 | Trần Nguyễn Tân Tiến | Thành viên |

## 2. Mục tiêu tuần 1

Nghiên cứu các dịch vụ AWS, thiết kế kiến trúc ETL, vẽ sơ đồ hệ thống, chuẩn bị dữ liệu CSV và triển khai nền tảng trên AWS Learner Lab (IAM LabRole, VPC, S3, Glue Data Catalog, Athena và resource tags).

Phạm vi tuần 1 chưa bao gồm chạy Glue Crawler, PySpark ETL Job hoặc tự động hóa bằng Glue Workflow/Trigger. Những thành phần này được thể hiện trong sơ đồ thiết kế để chuẩn bị cho các tuần tiếp theo.

## 3. Nghiên cứu và thiết kế hệ thống

Nhóm xây dựng phương án xử lý dữ liệu đơn hàng bán linh kiện máy tính theo kiến trúc serverless. Các công nghệ được nghiên cứu gồm Amazon S3, AWS Glue, Glue Data Catalog, Glue Crawler, Glue Job, Glue Trigger, Glue Workflow, Amazon Athena, IAM, VPC, CloudWatch, PySpark và Apache Parquet.

![Sơ đồ kiến trúc AWS Glue ETL Pipeline](./diagrams/architecture.png)

[Sơ đồ Draw.io có thể chỉnh sửa](./diagrams/architecture.drawio) · [Tài liệu nghiên cứu dịch vụ](./docs/nghien_cuu_dich_vu.md) · [Thiết kế dữ liệu](./docs/thiet_ke_du_lieu.md)

Luồng hệ thống dự kiến:

1. Tải dữ liệu CSV lên vùng Raw của Amazon S3.
2. Raw Crawler quét dữ liệu và đăng ký metadata trong Glue Data Catalog.
3. Glue Job dùng PySpark đọc CSV, làm sạch, biến đổi và ghi Parquet lên S3, phân vùng theo `year` và `month`.
4. Curated Crawler cập nhật metadata và partition của dữ liệu Parquet.
5. Amazon Athena sử dụng Data Catalog để truy vấn dữ liệu trên S3.

Glue Workflow và các Trigger dự kiến điều phối theo trình tự Crawler → Job → Crawler. CloudWatch phục vụ giám sát và ghi log. Glue Job dự kiến dùng 2 worker G.1X, concurrency 1, không vượt giới hạn 10 worker của giảng viên.

## 4. Chuẩn bị dữ liệu đầu vào

Chương trình Python đã được chạy thành công trên máy tính bằng lệnh:

```powershell
py tuan_1/scripts/generate_data.py
```

Kết quả:

```text
Created: D:\AWS-Glue-ETL-Project\tuan_1\data\sales.csv
Total rows: 10100
```

Bộ dữ liệu giả lập gồm 10.000 bản ghi ban đầu và 100 bản ghi trùng lặp được bổ sung. Dữ liệu có chủ đích chứa giá trị thiếu, số lượng âm và khoảng trắng thừa để kiểm thử ETL. Tuần 1 chỉ chuẩn bị dữ liệu nguồn, chưa thực hiện làm sạch trên AWS Glue.

- [Mã nguồn sinh dữ liệu](./scripts/generate_data.py)
- [Dữ liệu CSV](./data/sales.csv)

## 5. Triển khai nền tảng trên AWS Learner Lab

### 5.1. Cấu hình tài nguyên

Ngày 05/12/2026, nhóm đã truy cập AWS Learner Lab, sử dụng Region `us-east-1`, tạo S3 Bucket, Glue Database và cấu hình Athena. Tên bucket thực tế đã được cập nhật trong file `foundation-config.json`.

| Thành phần | Thông số |
| --- | --- |
| Region | `us-east-1` (N. Virginia) |
| IAM Role | `LabRole` (role có sẵn, theo thiết kế) |
| VPC | Kiểm tra VPC hiện có; không yêu cầu tạo VPC mới cho kiến trúc S3–Glue–Athena |
| S3 Bucket | `aws-glue-etl-24110066-24110061` |
| Block Public Access | `true` (cấu hình ghi nhận, đối chiếu ảnh bảo mật) |
| Default encryption | `SSE-S3` (cấu hình ghi nhận, đối chiếu ảnh bảo mật) |
| Bucket versioning | `false` (cấu hình ghi nhận, đối chiếu thực tế) |
| Glue Database | `retail_etl_db` |
| Athena Workgroup | `primary` |
| Athena engine | Version 3 |
| Athena query result location | `s3://aws-glue-etl-24110066-24110061/athena-results/` |

Các giá trị cấu hình được lưu tại [foundation-config.json](./infra/foundation-config.json). Đây là tài liệu ghi nhận cấu hình, không phải template tự động triển khai tài nguyên.

### 5.2. Cấu trúc lưu trữ S3

```text
aws-glue-etl-24110066-24110061/
├── raw/
│   └── sales/
│       └── sales.csv
├── curated/
│   └── sales/
├── scripts/
├── temp/
└── athena-results/
```

Đường dẫn dữ liệu đầu vào: `s3://aws-glue-etl-24110066-24110061/raw/sales/sales.csv`.

Vùng `curated/sales/` được dành cho dữ liệu Parquet sẽ tạo ở tuần sau. Chi tiết các object đã upload được đối chiếu với ảnh minh chứng S3.

### 5.3. Resource tags

Bộ tags thống nhất trong file cấu hình:

| Key | Value |
| --- | --- |
| `Project` | `aws-glue-etl` |
| `Owner` | `24110061-24110066` |

Áp dụng cho tài nguyên do nhóm tạo có hỗ trợ tagging và được Learner Lab cấp quyền. Kiểm tra giá trị thực tế bằng minh chứng S3 tags; không mặc định Glue Database đã được gắn tags nếu chưa kiểm tra.

### 5.4. Kiểm thử Athena

Câu lệnh kiểm tra:

```sql
SHOW DATABASES;
```

Kết quả thực tế quan sát được trên Athena Query Editor:

```text
default
retail_etl_db
```

| Thông số | Kết quả |
| --- | --- |
| Trạng thái | Completed |
| Data source | AwsDataCatalog |
| Time in queue | 74 ms |
| Run time | 438 ms |
| Engine | Athena v3 |
| Số bảng / view hiển thị | 0 / 0 |

Kết quả xác nhận Athena truy cập được Glue Data Catalog và nhận diện Database `retail_etl_db`. Thời gian 438 ms là runtime của truy vấn Athena, không phải runtime hay DPU usage của Glue Job.

Câu lệnh kiểm tra bổ sung:

```sql
SHOW TABLES IN retail_etl_db;
```

Database được dự kiến chưa có bảng vì Glue Crawler chưa chạy. Đối chiếu kết quả với ảnh `013-athena-show-tables.png`.

## 6. Phân công công việc

Bảng dưới đây tóm tắt kế hoạch đã xây dựng trong [phan_cong_cong_viec.md](./docs/phan_cong_cong_viec.md). Giờ dự kiến không thay thế số giờ làm thực tế; mỗi thành viên xác nhận phần việc của mình trong worklog.

### Trần Nguyễn Tân Tiến — 24110061

| Mã | Công việc | Giờ dự kiến |
| --- | --- | ---: |
| T01 | Nghiên cứu S3, Data Catalog, Crawler, Athena, CSV và Parquet | 2.0 |
| T02 | Thiết kế schema, quy tắc làm sạch và phân vùng dữ liệu | 1.5 |
| T03 | Viết và kiểm tra chương trình sinh dữ liệu CSV | 2.0 |
| T04 | Upload CSV, kiểm tra Database, Athena, tags và bảo mật cùng trưởng nhóm | 1.5 |
| T05 | Tổng hợp minh chứng, rà soát tài liệu và cập nhật worklog | 1.0 |
| | **Tổng dự kiến** | **8.0** |

### Nguyễn Hữu Vinh — 24110066 (trưởng nhóm)

| Mã | Công việc | Giờ dự kiến |
| --- | --- | ---: |
| V01 | Nghiên cứu Glue Job, Trigger, Workflow, IAM, VPC và CloudWatch | 1.5 |
| V02 | Thiết kế kiến trúc, thống nhất cấu hình và vẽ sơ đồ | 2.0 |
| V03 | Kiểm tra Learner Lab, Region, LabRole, VPC; tạo S3 Bucket và tags | 1.5 |
| V04 | Tạo Glue Database, cấu hình Athena; kiểm tra chi phí và cleanup | 1.5 |
| V05 | Quản lý GitHub, tổng hợp báo cáo, rà soát worklog và kết quả nhóm | 1.5 |
| | **Tổng dự kiến** | **8.0** |

**Tổng kế hoạch của nhóm: 16 giờ.** Cả hai thành viên phối hợp kiểm tra kết quả, bảo mật tài nguyên và chuẩn bị nội dung vấn đáp. Số giờ thực tế được ghi riêng trong [worklog.md](./docs/worklog.md).

## 7. Minh chứng triển khai

Các liên kết bên dưới tương ứng với tên file trong thư mục `evidence/` của project. Nhóm cần kiểm tra nội dung từng ảnh, đảm bảo thể hiện Account ID, Region và thời gian theo yêu cầu giảng viên.

| STT | Nội dung minh chứng | File |
| ---: | --- | --- |
| 01–04 | Kiểm tra IAM LabRole | [01](./evidence/01-iam-labrole.png) · [02](./evidence/02-iam-labrole.png) · [03](./evidence/03-iam-labrole.png) · [04](./evidence/04-iam-labrole.png) |
| 05 | Kiểm tra VPC | [05-vpc.png](./evidence/05-vpc.png) |
| 06 | S3 Bucket | [06-s3-bucket.png](./evidence/06-s3-bucket.png) |
| 07 | Tags Project/Owner | [07-s3-tags.png](./evidence/07-s3-tags.png) |
| 08 | Bảo mật S3 | [08-s3-security.png](./evidence/08-s3-security.png) |
| 09 | Cấu trúc thư mục S3 | [09-s3-folders.png](./evidence/09-s3-folders.png) |
| 10 | Upload CSV | [010-upload-csv.png](./evidence/010-upload-csv.png) |
| 11 | Glue Database | [011-glue-database.png](./evidence/011-glue-database.png) |
| 12 | Cấu hình Athena | [012-athena-settings.png](./evidence/012-athena-settings.png) |
| 13 | Kiểm tra bảng Athena | [013-athena-show-tables.png](./evidence/013-athena-show-tables.png) |

Bổ sung ảnh riêng của `SHOW DATABASES;`, ngân sách Learner Lab và cleanup nếu chưa lưu. Không đưa Access Key, Secret Key, Session Token, mật khẩu hoặc mã xác thực vào ảnh công khai. Có thể giữ minh chứng đầy đủ theo yêu cầu của giảng viên ở nơi chỉ nhóm và giảng viên được truy cập.

## 8. Cấu trúc thư mục tuần 1

| Thư mục / file | Nội dung |
| --- | --- |
| [data/](./data/) | Dữ liệu CSV giả lập |
| [diagrams/](./diagrams/) | Sơ đồ kiến trúc đen trắng, file Draw.io và PNG |
| [docs/](./docs/) | Tài liệu nghiên cứu, thiết kế, phân công, báo cáo, worklog |
| [evidence/](./evidence/) | Ảnh minh chứng triển khai AWS |
| [infra/](./infra/) | Cấu hình nền tảng và các file hạ tầng đã chuẩn bị |
| [scripts/](./scripts/) | Script sinh dữ liệu và các script hỗ trợ đã chuẩn bị |
| README.md | Tổng quan tiến độ tuần 1 |

Các template và script triển khai/kiểm tra/cleanup (nếu có) cần được kiểm tra tên bucket, tags và quyền trước khi chạy. Không ghi nhận CloudFormation hay IaC đã triển khai nếu thực tế chỉ thao tác trên Console.

## 9. Tiến độ và các công việc cần hoàn tất

- [x] Soạn tài liệu nghiên cứu dịch vụ AWS.
- [x] Thiết kế kiến trúc và chuẩn bị sơ đồ.
- [x] Chạy chương trình tạo CSV (10.100 bản ghi).
- [x] Truy cập AWS Learner Lab ở `us-east-1`.
- [x] Tạo S3 Bucket.
- [x] Tạo Glue Database.
- [x] Cấu hình Athena và kiểm tra `SHOW DATABASES;` thành công.
- [x] Cập nhật file cấu hình nền tảng và đồng bộ GitHub.
- [ ] Rà soát ảnh IAM, VPC, tags, bảo mật S3, upload CSV và kết quả `SHOW TABLES;`.
- [ ] Xác nhận toàn bộ ảnh minh chứng đã được push lên GitHub.
- [ ] Cập nhật báo cáo theo kết quả triển khai thực tế và xác nhận worklog tối thiểu 8 giờ cho mỗi sinh viên.
- [ ] Ghi nhận chi phí, thực hiện cleanup theo quy định và lưu minh chứng.

Chi phí thực tế: chưa cập nhật. Không ghi chi phí bằng 0 khi chưa kiểm tra ngân sách. Sau mỗi phiên, dừng/xóa tài nguyên của nhóm theo quy định của giảng viên; không xóa LabRole, VPC mặc định hoặc tài nguyên có sẵn của lớp. Chỉ giữ tài nguyên qua phiên nếu được giảng viên cho phép.

## 10. Công bố sử dụng AI

ChatGPT được sử dụng để hỗ trợ nghiên cứu và soạn tài liệu, đề xuất kiến trúc, tạo sơ đồ, sinh mã Python tạo dữ liệu, hướng dẫn cấu hình AWS, kiểm tra JSON và xử lý lỗi Git. Các thành viên chịu trách nhiệm rà soát nội dung, thực hiện thao tác thực tế, lưu minh chứng và giải thích toàn bộ cấu hình/mã nguồn khi vấn đáp. Không sử dụng kết quả AI làm thay thế cho minh chứng triển khai trên AWS Learner Lab.

## 11. Tài liệu liên quan

- [Báo cáo tuần 1](./docs/bao_cao_tuan_1.md)
- [Nghiên cứu dịch vụ](./docs/nghien_cuu_dich_vu.md)
- [Thiết kế dữ liệu](./docs/thiet_ke_du_lieu.md)
- [Phân công công việc](./docs/phan_cong_cong_viec.md)
- [Worklog](./docs/worklog.md)

**Kết luận:** Nền tảng S3–Glue Data Catalog–Athena đã được thiết lập ở mức đã xác nhận ở trên. Nhóm tiếp tục rà soát minh chứng, tags, bảo mật, chi phí và hoàn thiện tài liệu trước khi kết thúc tuần 1. Chưa ghi nhận ETL Job, Parquet đầu ra hay Workflow đã chạy.
