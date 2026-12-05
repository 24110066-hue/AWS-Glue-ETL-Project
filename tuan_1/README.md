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
| IAM Role | `LabRole` có sẵn; ảnh trust xác nhận Glue và Athena; quyền thực thi Job sẽ kiểm tra tuần 2 |
| VPC | Default VPC Available, CIDR `172.31.0.0/16`; không tạo VPC mới |
| S3 Bucket | `aws-glue-etl-24110066-24110061` |
| Block Public Access | `true` (đã xác nhận qua ảnh số 9) |
| Default encryption | `SSE-S3` (dự kiến theo JSON, chưa có ảnh Properties xác nhận) |
| Bucket versioning | `false` (dự kiến theo JSON, chưa có ảnh Properties xác nhận) |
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

Vùng `curated/sales/` được dành cho dữ liệu Parquet sẽ tạo ở tuần sau. Ảnh upload xác nhận `sales.csv` 533.1 KB, thành công 100%, không có file lỗi.

### 5.3. Resource tags

Bộ tags thống nhất trong file cấu hình:

| Key | Value |
| --- | --- |
| `Project` | `aws-glue-etl` |
| `Owner` | `24110066-24110061` |

Áp dụng cho tài nguyên do nhóm tạo có hỗ trợ tagging và được Learner Lab cấp quyền. Ảnh [S3 tags](./evidence/8-s3-tags.png) xác nhận cả hai tag. Tags của Glue Database chưa xác nhận; cần kiểm tra và gắn nếu quyền Learner Lab cho phép.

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

Đây là câu lệnh kiểm tra bổ sung, chưa có minh chứng đã chạy. Ảnh [14-athena-show-databases.png](./evidence/14-athena-show-databases.png) ghi nhận `SHOW DATABASES;` và giao diện 0 bảng/0 view.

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

**Tổng kế hoạch của nhóm: 16 giờ.** Cả hai thành viên phối hợp kiểm tra kết quả, bảo mật tài nguyên và chuẩn bị nội dung vấn đáp. Số giờ thực tế được ghi riêng trong [worklog.csv](./docs/worklog.csv).

## 7. Minh chứng triển khai

| STT | Nội dung minh chứng | File |
| ---: | --- | --- |
| 1 | Learner Lab đang hoạt động; ngân sách hiển thị Used $0 of $50 | [1-lab-ready.png](./evidence/1-lab-ready.png) |
| 2 | IAM LabRole – trust relationship (phần đầu) | [2-iam-labrole.png](./evidence/2-iam-labrole.png) |
| 3 | IAM LabRole – 7 permissions policies; AccessDenied đối với ListPolicyGenerations | [3-iam-labrole.png](./evidence/3-iam-labrole.png) |
| 4 | IAM LabRole – trust có glue.amazonaws.com và athena.amazonaws.com | [4-iam-labrole.png](./evidence/4-iam-labrole.png) |
| 5 | IAM LabRole – phần cuối trust relationship, sts:AssumeRole | [5-iam-labrole.png](./evidence/5-iam-labrole.png) |
| 6 | Default VPC Available; CIDR 172.31.0.0/16 | [6-vpc.png](./evidence/6-vpc.png) |
| 7 | Tạo S3 Bucket thành công | [7-s3-bucket.png](./evidence/7-s3-bucket.png) |
| 8 | Project=aws-glue-etl; Owner=24110066-24110061 | [8-s3-tags.png](./evidence/8-s3-tags.png) |
| 9 | Block all public access On; Bucket owner enforced (ACLs disabled) | [9-s3-security.png](./evidence/9-s3-security.png) |
| 10 | 5 prefix cấp gốc: raw, curated, scripts, temp, athena-results | [10-s3-folders.png](./evidence/10-s3-folders.png) |
| 11 | Upload sales.csv thành công 100%; 533.1 KB; 0 file lỗi | [11-upload-csv.png](./evidence/11-upload-csv.png) |
| 12 | retail_etl_db tạo lúc 04:43:49 UTC (11:43:49 UTC+7) ngày 05/12/2026 | [12-glue-database.png](./evidence/12-glue-database.png) |
| 13 | Athena primary, engine v3; cập nhật query result location | [13-athena-settings.png](./evidence/13-athena-settings.png) |
| 14 | SHOW DATABASES; Completed, 438 ms, queue 74 ms, Tables/Views 0/0 | [14-athena-show-databases.png](./evidence/14-athena-show-databases.png) |

Ảnh số 14 đã được đổi tên để phản ánh đúng câu lệnh `SHOW DATABASES;`. Chưa có minh chứng chạy riêng `SHOW TABLES;`. Các ảnh bị cắt cần bổ sung minh chứng Console/CLI có Account ID, Region và thời gian theo yêu cầu GVHD. Không đưa Access Key, Secret Key, Session Token hoặc mật khẩu lên GitHub. Ảnh số 1 ghi ngân sách trước khi kết thúc phiên; ảnh riêng sau End Lab và minh chứng xóa tài nguyên vẫn cần bổ sung.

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

`infra/foundation.yaml`, `infra/parameters.json`, `scripts/deploy.ps1`, `scripts/verify.ps1`, `scripts/cleanup.ps1` hiện là 5 file placeholder trống cho phần automation/IaC dự kiến tuần 3. Chưa có mã triển khai hoặc kết quả chạy các file này. Tuần 1 đã triển khai bằng AWS Console; không chạy placeholder và không khai báo CloudFormation đã triển khai.

Ngày 05/12/2026, ảnh Learner Lab khi đang hoạt động hiển thị `Used $0 of $50`. Sau khi bấm End Lab, thành viên xác nhận màn hình vẫn hiển thị `Used $0 of $50` (chưa có ảnh riêng sau End Lab). Chênh lệch hiển thị là $0, không phải chi phí cuối cùng vì số liệu có thể cập nhật trễ. Chưa xác nhận S3 Bucket và Glue Database đã được xóa hoặc được GVHD cho phép giữ lại. End Lab không thay thế cleanup. Không xóa LabRole, LabInstanceProfile, Default VPC hay Athena Workgroup dùng chung.

Giờ thực tế của cả hai thành viên vẫn để trống theo yêu cầu nhóm; từng thành viên cần điền ngày, giờ thực tế tối thiểu 8 giờ/người trước khi nộp.

## 9. Công bố sử dụng AI

ChatGPT được sử dụng để hỗ trợ nghiên cứu và soạn tài liệu, đề xuất kiến trúc, tạo sơ đồ, sinh mã Python tạo dữ liệu, hướng dẫn cấu hình AWS, kiểm tra JSON và xử lý lỗi Git. Các thành viên chịu trách nhiệm rà soát nội dung, thực hiện thao tác thực tế, lưu minh chứng và giải thích toàn bộ cấu hình/mã nguồn khi vấn đáp. Không sử dụng kết quả AI làm thay thế cho minh chứng triển khai trên AWS Learner Lab.

## 10. Tài liệu liên quan

- [Báo cáo tuần 1](./docs/bao_cao_tuan_1.md)
- [Nghiên cứu dịch vụ](./docs/nghien_cuu_dich_vu.md)
- [Thiết kế dữ liệu](./docs/thiet_ke_du_lieu.md)
- [Phân công công việc](./docs/phan_cong_cong_viec.md)
- [Worklog](./docs/worklog.csv)

**Kết luận:** Nền tảng S3–Glue Data Catalog–Athena đã được thiết lập ở mức đã xác nhận ở trên. Nhóm tiếp tục rà soát minh chứng, tags, bảo mật, chi phí và hoàn thiện tài liệu trước khi kết thúc tuần 1. Chưa ghi nhận ETL Job, Parquet đầu ra hay Workflow đã chạy.
