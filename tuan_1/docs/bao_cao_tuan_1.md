# BÁO CÁO TIẾN ĐỘ TUẦN 1

## ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet

| Thông tin | Nội dung |
| --- | --- |
| Môn học | Cloud Computing đợt 2 – HK1 2026–2027 |
| Mã học phần | CLCO332779 |
| Nhóm đề tài | Data & Analytics |
| Giảng viên hướng dẫn | Huỳnh Xuân Phụng |
| Sinh viên | 24110061 – Trần Nguyễn Tân Tiến |
| Trưởng nhóm | 24110066 – Nguyễn Hữu Vinh |
| Giai đoạn | Tuần 1 – Khảo sát, thiết kế và triển khai nền tảng |
| Thời gian thực hiện | Chuẩn bị tài liệu và dữ liệu trước phiên Lab; triển khai AWS ngày 05/12/2026 (ngày kết thúc tuần và giờ cá nhân theo worklog) |
| Repository | [AWS-Glue-ETL-Project](https://github.com/24110066-hue/AWS-Glue-ETL-Project) |

> **Trạng thái:** Bản cập nhật theo kết quả triển khai nền tảng ngày 05/12/2026. S3, Glue Database và kiểm tra Athena đã được xác nhận; chi tiết một số ảnh, chi phí, cleanup và giờ làm cá nhân cần đối chiếu. Chưa chạy ETL Job hoặc Workflow.

## 1. Giới thiệu đề tài

Trong các hệ thống phân tích dữ liệu, dữ liệu nguồn thường được thu thập dưới dạng CSV do định dạng này dễ tạo và trao đổi. Tuy nhiên, CSV không lưu schema kiểu dữ liệu đầy đủ trong file, có thể chứa giá trị thiếu, dữ liệu trùng lặp và không phù hợp với mọi truy vấn phân tích quy mô lớn. Parquet lưu trữ dữ liệu theo cột, hỗ trợ schema và nén dữ liệu, giúp giảm lượng dữ liệu phải đọc trong các truy vấn phù hợp.

Đề tài hướng đến xây dựng một ETL Pipeline trên AWS Learner Lab, sử dụng AWS Glue Job với PySpark để đọc CSV từ Amazon S3, làm sạch, biến đổi và ghi kết quả Parquet phân vùng. AWS Glue Crawler cập nhật metadata vào Data Catalog; Amazon Athena sử dụng metadata này để truy vấn dữ liệu. Hệ thống dự kiến được điều phối bằng Glue Trigger và Workflow, đồng thời theo dõi hoạt động bằng CloudWatch.

Nhóm chọn dữ liệu giả lập đơn hàng bán linh kiện máy tính. Đây là bộ dữ liệu phù hợp để minh họa các lỗi phổ biến, kiểm tra quy tắc nghiệp vụ và thực hiện truy vấn tổng hợp doanh thu theo sản phẩm, thời gian và địa điểm.

## 2. Mục tiêu và phạm vi tuần 1

### 2.1. Mục tiêu

- Nghiên cứu các dịch vụ Glue, S3, Athena và các công nghệ ETL, PySpark, CSV, Parquet.
- Thiết kế kiến trúc hệ thống, luồng dữ liệu, luồng điều phối và cấu hình tài nguyên dự kiến.
- Thiết kế schema, dữ liệu giả lập và tiêu chí kiểm tra chất lượng dữ liệu.
- Thiết lập nền tảng trên AWS Learner Lab: Region, LabRole, kiểm tra VPC, S3 Bucket, Glue Database, Athena và tags.
- Thu thập minh chứng, quản lý tài nguyên, chi phí và ghi nhật ký giờ làm của từng sinh viên.

### 2.2. Phạm vi

Tuần 1 tập trung vào khảo sát, thiết kế và nền tảng. Việc viết và chạy ETL Job, tạo Crawler, điều phối Workflow và thu thập số liệu runtime/DPU thực tế không nằm trong phạm vi triển khai tuần 1. Các thành phần này được đưa vào sơ đồ kiến trúc để xác định phương án triển khai về sau.

## 3. Cơ sở lý thuyết và nghiên cứu dịch vụ

### 3.1. ETL và định dạng dữ liệu

ETL bao gồm ba giai đoạn:

| Giai đoạn | Áp dụng vào đề tài |
| --- | --- |
| Extract | Đọc CSV từ prefix `raw/sales/` trên S3. |
| Transform | Loại trùng, kiểm tra trường bắt buộc, chuẩn hóa chuỗi, chuyển kiểu ngày/số, loại bản ghi lỗi, tính thành tiền và cột phân vùng. |
| Load | Ghi dữ liệu hợp lệ dưới dạng Parquet nén Snappy vào `curated/sales/`. |

CSV phù hợp với dữ liệu thô và kiểm tra thủ công. Parquet phù hợp với xử lý phân tích nhờ lưu theo cột, hỗ trợ nén và khả năng chỉ đọc các cột cần thiết. Mức cải thiện hiệu năng, dung lượng và chi phí phải được đo thực tế, không giả định trước một tỷ lệ cố định.

### 3.2. Vai trò các dịch vụ

| Dịch vụ / công nghệ | Vai trò |
| --- | --- |
| Amazon S3 | Lưu dữ liệu nguồn, dữ liệu đã xử lý, script, dữ liệu tạm và kết quả truy vấn. |
| Glue Crawler | Nhận diện schema và partition, cập nhật bảng metadata. |
| Glue Data Catalog | Quản lý database, bảng, đường dẫn và schema dữ liệu. |
| AWS Glue Job | Thực thi chương trình Spark ETL. |
| PySpark | Đọc, kiểm tra, chuyển đổi và ghi dữ liệu. |
| Glue Trigger / Workflow | Kích hoạt và điều phối Crawler → Job → Crawler theo quan hệ phụ thuộc. |
| Amazon Athena | Truy vấn SQL dữ liệu trên S3 thông qua Data Catalog. |
| IAM LabRole | Role có sẵn được sử dụng theo quyền của Learner Lab. |
| Amazon VPC | Kiểm tra nền tảng mạng hiện có; không tạo VPC riêng trong thiết kế S3 → S3. |
| CloudWatch | Ghi log và giám sát Glue trong các giai đoạn triển khai sau. |

Xem nội dung nghiên cứu và các tài liệu tham khảo chi tiết tại [nghien_cuu_dich_vu.md](nghien_cuu_dich_vu.md).

## 4. Phân tích và thiết kế kiến trúc

### 4.1. Sơ đồ kiến trúc logic

![Sơ đồ kiến trúc AWS Glue ETL Pipeline](../diagrams/architecture.png)

[Sơ đồ Draw.io chỉnh sửa được](../diagrams/architecture.drawio).

Sơ đồ đen trắng mô tả kiến trúc tổng thể. Các kiểu nét và chú giải phân biệt luồng dữ liệu, luồng điều phối, metadata và giám sát. Crawler chỉ khám phá schema, không chuyển CSV thành Parquet. Workflow dự kiến bắt đầu bằng Scheduled Trigger, sau đó Conditional Trigger kích hoạt Job và Crawler đầu ra khi tác vụ trước thành công. Athena truy vấn dữ liệu qua Data Catalog; không phải một Glue Job trong Workflow.

Tuần 1 mới triển khai nền tảng S3–Glue Data Catalog–Athena; các khối Job, Crawler, Trigger, Workflow và giám sát Glue là thiết kế cho giai đoạn sau.

### 4.2. Luồng xử lý dự kiến

1. Sinh CSV và tải dữ liệu nguồn lên S3.
2. Trigger khởi động Workflow; Raw Crawler quét prefix CSV và cập nhật Data Catalog.
3. Khi Raw Crawler thành công, Glue Job được kích hoạt. Job đọc dữ liệu trên S3 và thực hiện ETL bằng PySpark.
4. Job ghi dữ liệu Parquet phân vùng theo `year` và `month` vào S3.
5. Khi Job thành công, Curated Crawler quét dữ liệu đầu ra và cập nhật metadata.
6. Athena truy vấn bảng Parquet sau khi pipeline hoàn thành; kết quả truy vấn lưu theo cấu hình Workgroup.
7. CloudWatch cung cấp log hỗ trợ kiểm tra lỗi và hoạt động. LabRole cấp quyền cho các tác vụ Glue nếu quyền môi trường cho phép.

### 4.3. Cấu hình tài nguyên dự kiến

| Thành phần | Cấu hình đề xuất | Phạm vi tuần 1 |
| --- | --- | --- |
| Region | `us-east-1` | Chọn và xác nhận |
| IAM Role | `LabRole` | Kiểm tra role có sẵn |
| VPC | VPC hiện có (nếu có), không tạo VPC mới | Kiểm tra và ghi nhận |
| S3 Bucket | `aws-glue-etl-24110066-24110061` | Tạo, cấu hình và upload CSV |
| Glue Database | `retail_etl_db` | Tạo database |
| Athena | Kết quả tại `athena-results/` nếu Workgroup cho phép | Cấu hình, kiểm tra catalog |
| Glue Raw Crawler | `retail-raw-crawler` | Thiết kế |
| Glue Curated Crawler | `retail-curated-crawler` | Thiết kế |
| Glue Job | `retail-csv-to-parquet`, Spark ETL, Python | Thiết kế |
| Worker | G.1X, 2 worker, 2 DPU cấu hình | Thiết kế |
| Job concurrency | 1; Auto Scaling tắt; timeout 15 phút; retries 0 | Thiết kế |
| Workflow | `retail-etl-workflow`, concurrency 1 | Thiết kế |
| Output | Parquet (Snappy), partition year/month | Thiết kế |
| Monitoring | CloudWatch | Thiết kế |
| Tags | `Project=aws-glue-etl`, `Owner=24110061-24110066` | Gắn trên tài nguyên hỗ trợ tags |

Tên bucket thực tế đã được cập nhật thành `aws-glue-etl-24110066-24110061`. Owner trong file cấu hình gồm MSSV cả hai thành viên; đối chiếu giá trị tags trên AWS. Các cấu hình Glue Job và Workflow vẫn là dự kiến.

## 5. Thiết kế và chuẩn bị dữ liệu

Dữ liệu giả lập được sinh bằng Python, không sử dụng thông tin khách hàng thực. File `sales.csv` đã được sinh thành công, Terminal báo 10.100 dòng dữ liệu: 10.000 dòng gốc và 100 dòng trùng bổ sung, không tính header. Script sử dụng seed 42, dữ liệu ngày trong khoảng từ 01/01/2026 đến 01/12/2026.

| Trường đầu vào | Kiểu logic | Ý nghĩa |
| --- | --- | --- |
| order_id | String | Mã đơn hàng |
| order_date | Date | Ngày đặt hàng |
| product | String | Tên sản phẩm |
| category | String | Nhóm sản phẩm |
| quantity | Integer | Số lượng |
| unit_price | Decimal(18,0) | Đơn giá VND |
| city | String | Địa điểm |

Dữ liệu cố tình chứa trường thiếu, số lượng âm, khoảng trắng thừa và bản ghi trùng. Sau khi loại trùng và loại các bản ghi không hợp lệ theo quy tắc generator, số dòng hợp lệ dự kiến là 9.867. Đây là kỳ vọng lý thuyết để kiểm thử, không phải kết quả Glue Job thực tế. Đầu ra bổ sung `total_amount = quantity × unit_price`, `year` và `month`.

Xem schema chi tiết, dữ liệu mẫu, quy tắc kiểm tra và cách tính số dòng dự kiến tại [thiet_ke_du_lieu.md](thiet_ke_du_lieu.md).

Kết quả chạy tại máy tính:

```powershell
py tuan_1/scripts/generate_data.py
```

```text
Created: D:\AWS-Glue-ETL-Project\tuan_1\data\sales.csv
Total rows: 10100
```

Python Launcher báo phiên bản 3.14.10. Đây là Python trên máy tính dùng để sinh CSV, không phải phiên bản Spark/Python của Glue Job.

## 6. Quy trình triển khai nền tảng trên AWS Learner Lab

### 6.1. Chuẩn bị môi trường

- Mở AWS Academy Learner Lab, chọn Start Lab và vào AWS Console khi Lab sẵn sàng.
- Chọn Region `us-east-1`, ghi nhận thời gian, Account ID và ngân sách trước phiên.
- Mở IAM → Roles và kiểm tra `LabRole` nếu được phép. Kiểm tra khả năng Glue đảm nhận role và quyền cần thiết; không tạo role/user mới, không tự sửa LabRole.
- Mở VPC → Your VPCs để ghi nhận VPC hiện có nếu được phép. Không tạo EC2, NAT Gateway, subnet hay VPC mới vì luồng xử lý S3 → S3 không cần kết nối vào mạng riêng của người dùng trong thiết kế này.

### 6.2. Tạo S3 Bucket

Tạo General purpose bucket tại `us-east-1` với các thiết lập sau:

| Thuộc tính | Giá trị yêu cầu / đề xuất |
| --- | --- |
| Bucket name | `aws-glue-etl-24110066-24110061` (đã tạo) |
| Object Ownership | ACLs disabled (Bucket owner enforced) |
| Block Public Access | Bật tất cả |
| Default encryption | SSE-S3 |
| Versioning | Disable |
| Object Lock | Disable |
| Project tag | `aws-glue-etl` |
| Owner tag | `24110061-24110066` (theo file cấu hình) |

Tạo các prefix và upload CSV vào đúng vị trí. S3 sử dụng object key/prefix, các thư mục hiển thị trong Console là cách biểu diễn logic.

```text
s3://aws-glue-etl-24110066-24110061/
├── raw/sales/sales.csv
├── curated/sales/
├── scripts/
├── temp/
└── athena-results/
```

Không tạo thủ công các partition năm/tháng và không đưa file Parquet giả lên S3. Kiểm tra file CSV bằng tên object, kích thước, đường dẫn và đối chiếu số bản ghi với file cục bộ.

### 6.3. Tạo Glue Database

Trong giao diện Glue đã sử dụng: Data Catalog → Catalog explorer → AWSDataCatalog → Databases → Create database. Tạo `retail_etl_db` với mô tả `Retail Sales ETL Pipeline`; vị trí có thể để trống do các bảng sẽ có vị trí dữ liệu riêng. Gắn tags Project/Owner nếu được hỗ trợ và quyền Lab cho phép; ghi nhận lỗi nếu thao tác bị hạn chế. Chưa cần tạo Crawler hoặc Job trong tuần 1.

### 6.4. Chuẩn bị Athena

Mở Athena → Query editor → Settings. Nếu Workgroup cho phép kết quả do người dùng cấu hình, đặt vị trí `s3://aws-glue-etl-24110066-24110061/athena-results/`. Nếu Workgroup ghi đè hoặc dùng managed query results, tuân theo cấu hình được phép, ghi nhận khác biệt; không sửa Workgroup dùng chung khi chưa được phép.

Chạy kiểm tra metadata:

```sql
SHOW DATABASES;
```

Kết quả thực tế trả về `default` và `retail_etl_db`, trạng thái Completed. Workgroup `primary`, Athena v3, time in queue 74 ms, runtime 438 ms. Tại thời điểm ảnh kiểm tra, giao diện hiển thị Tables (0) và Views (0). Không tuyên bố truy vấn dữ liệu bán hàng thành công vì bảng CSV và Parquet chưa được tạo trong tuần này.

### 6.5. Ghi nhận cấu hình và quản lý phiên

Tên tài nguyên và thông số đã được lưu trong [foundation-config.json](../infra/foundation-config.json), kiểm tra cú pháp thành công bằng `py -m json.tool tuan_1/infra/foundation-config.json` và push ở commit `d6a8378`. Đây là file ghi nhận cấu hình, không phải CloudFormation template có thể tự triển khai. Tuần 1 ưu tiên thao tác Console để hiểu cấu hình; không bắt buộc tạo stack IaC nếu chưa cần hoặc chưa được cấp quyền.

## 7. Bảo mật và tuân thủ quy định Learner Lab

| Yêu cầu | Phương án đáp ứng |
| --- | --- |
| Chỉ dùng us-east-1 / us-west-2 | Chọn us-east-1 cho toàn bộ tài nguyên theo Region. |
| LabRole / LabInstanceProfile | Chỉ dùng LabRole có sẵn; không dùng EC2 nên không cần InstanceProfile. |
| Không tạo IAM users/roles | Không tạo mới, không tự chỉnh role có sẵn. |
| G.1X/Standard, tối đa 10 worker, concurrency 1 | Thiết kế G.1X, 2 worker, Job và Workflow concurrency 1; chưa chạy tuần 1. |
| Giới hạn EC2/EBS | Không sử dụng EC2/EBS trong kiến trúc này. |
| Tags Project/Owner | Gắn trên tài nguyên của nhóm hỗ trợ tagging; ghi nhận hạn chế nếu có. |
| An toàn dữ liệu | S3 Block Public Access, ACLs disabled, SSE-S3; không đưa credentials lên GitHub. |
| Dọn tài nguyên | Dừng/xóa tài nguyên nhóm sau mỗi phiên theo yêu cầu, sao lưu dữ liệu và minh chứng trước khi xóa. |
| Triển khai thật trên Learner Lab | Nhóm tự triển khai, chụp ảnh, ghi kết quả; không thay thế bằng kết quả mô phỏng. |

## 8. Kết quả và minh chứng thực tế

### 8.1. Kết quả đã xác nhận

| Hạng mục | Kết quả |
| --- | --- |
| Môi trường | AWS Learner Lab, Region `us-east-1`, ngày 05/12/2026 |
| Dữ liệu nguồn | Generator báo 10.100 bản ghi CSV; file và script đã commit |
| S3 Bucket | `aws-glue-etl-24110066-24110061` đã tạo |
| Glue Database | `retail_etl_db` đã tạo, mô tả Retail Sales ETL Pipeline |
| Athena | Workgroup `primary`, Athena engine v3 |
| Query result location | `s3://aws-glue-etl-24110066-24110061/athena-results/` |
| Kiểm tra catalog | `SHOW DATABASES;` — Completed; trả về `default`, `retail_etl_db` |
| Time in queue / runtime Athena | 74 ms / 438 ms |
| Tables / Views | 0 / 0 trên màn hình Editor lúc kiểm tra |
| GitHub | Cấu hình đã push (commit `d6a8378`); ảnh minh chứng đã push (commit `08bf448`) |

Runtime Athena không phải runtime hoặc DPU usage của Glue Job. Không có số liệu ETL đầu ra trong tuần 1.

### 8.2. Danh mục ảnh minh chứng

Tên file dưới đây khớp danh sách ảnh trong VS Code. Git log xác nhận đợt push ảnh đã thành công. Nội dung chi tiết các ảnh IAM, VPC, tags, bảo mật và upload cần được nhóm đối chiếu trực tiếp, không suy ra trạng thái AWS chỉ từ tên file.

| STT | Hạng mục | Minh chứng |
| --- | --- | --- |
| 01–04 | IAM LabRole | [01](../evidence/01-iam-labrole.png), [02](../evidence/02-iam-labrole.png), [03](../evidence/03-iam-labrole.png), [04](../evidence/04-iam-labrole.png) |
| 05 | VPC | [05-vpc.png](../evidence/05-vpc.png) |
| 06 | S3 Bucket | [06-s3-bucket.png](../evidence/06-s3-bucket.png) |
| 07 | Tags | [07-s3-tags.png](../evidence/07-s3-tags.png) |
| 08 | Bảo mật S3 | [08-s3-security.png](../evidence/08-s3-security.png) |
| 09 | Cấu trúc prefix | [09-s3-folders.png](../evidence/09-s3-folders.png) |
| 10 | Upload CSV | [010-upload-csv.png](../evidence/010-upload-csv.png) |
| 11 | Glue Database | [011-glue-database.png](../evidence/011-glue-database.png) |
| 12 | Athena settings | [012-athena-settings.png](../evidence/012-athena-settings.png) |
| 13 | Athena SHOW TABLES | [013-athena-show-tables.png](../evidence/013-athena-show-tables.png) |

Ảnh `SHOW DATABASES;` đã được quan sát trong quá trình kiểm thử; bổ sung bản lưu riêng vào repository nếu chưa có. Cần kiểm tra kết quả thực tế trong ảnh SHOW TABLES trước khi ghi nhận câu lệnh đó đã chạy thành công. Bổ sung minh chứng ngân sách và cleanup. Ảnh nộp cần có Account ID, Region và thời gian theo yêu cầu GVHD, không để lộ thông tin xác thực.

### 8.3. Cấu hình cần đối chiếu minh chứng

| Hạng mục | Giá trị thiết kế / ghi nhận trong cấu hình |
| --- | --- |
| IAM | LabRole; kiểm tra trust relationship và quyền Glue trước tuần 2 |
| VPC | Không tạo VPC mới; đối chiếu VPC hiện có với ảnh 05 |
| Tags | `Project=aws-glue-etl`, `Owner=24110061-24110066`; chưa xác nhận tag Glue Database |
| S3 security | Block Public Access bật, SSE-S3, versioning tắt theo JSON |
| CSV trên S3 | `raw/sales/sales.csv`; đối chiếu object key và dung lượng với ảnh upload |
| Worklog, chi phí, cleanup | Chưa có số liệu xác nhận cá nhân hoặc ngân sách/cleanup |

## 9. Quản lý chi phí và dọn tài nguyên

Trong tuần 1 không chạy Glue Job hoặc Crawler nên không có số liệu runtime hay DPU của Job để báo cáo. Các thao tác lưu trữ S3, Data Catalog và Athena vẫn có thể phát sinh phí tùy điều kiện sử dụng. Chi phí thực tế cần đối chiếu ngân sách Learner Lab; số liệu ngân sách có thể cập nhật chậm.

| Chỉ tiêu | Giá trị thực tế |
| --- | --- |
| Ngân sách / chi phí trước phiên | — |
| Ngân sách / chi phí sau phiên | — |
| Chênh lệch quan sát được | — |
| Thời điểm đọc số liệu | — |
| Ghi chú về độ trễ cập nhật hoặc tài nguyên dùng chung | — |

Khi kết thúc phiên thực hành:

1. Sao lưu code, CSV, thông số cấu hình, ảnh minh chứng và kết quả cần thiết.
2. Dừng các tác vụ của nhóm nếu còn chạy; tuần 1 không thiết kế tác vụ ETL đang chạy.
3. Xóa Glue Database do nhóm tạo, sau khi kiểm tra không chứa bảng/tài nguyên dùng chung. Làm trống và xóa đúng S3 Bucket của nhóm theo quy định. Chỉ giữ tài nguyên qua phiên nếu được giảng viên cho phép, ghi rõ trong worklog.
4. Không xóa hoặc thay đổi LabRole, Default VPC, Workgroup dùng chung hay tài nguyên của lớp.
5. Kiểm tra lại, lưu minh chứng cleanup và chọn End Lab.

Thiết kế 2 worker G.1X là cấu hình dự kiến để giảm chi phí khi chạy thử. Runtime và DPU usage sẽ được đo/ước tính có căn cứ trong giai đoạn kiểm thử Job; không ghi số liệu giả vào báo cáo tuần 1.

## 10. Phân công và worklog

| MSSV | Thành viên | Vai trò chính | Giờ kế hoạch | Giờ thực tế |
| --- | --- | --- | ---: | ---: |
| 24110061 | Trần Nguyễn Tân Tiến | Nghiên cứu, thiết kế dữ liệu, kiểm thử và minh chứng | 8.0 | — |
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm, kiến trúc, nền tảng AWS, tổng hợp | 8.0 | — |
| | **Tổng** | | **16.0** | **—** |

Xem [phan_cong_cong_viec.md](phan_cong_cong_viec.md) và [worklog.md](worklog.md). Số giờ kế hoạch không thay thế số giờ thực tế. Mỗi thành viên cần cập nhật vai trò, thời gian và kết quả từng buổi.

## 11. Khó khăn và vấn đề cần xác nhận

Các rủi ro dự kiến gồm: LabRole không có đủ quyền cho Glue, bucket name không khả dụng, hạn chế tagging, Athena Workgroup ghi đè vị trí kết quả và quyền xem VPC/IAM bị giới hạn. Khi gặp lỗi, ghi lại thông báo thực tế và thao tác đã thực hiện, không tự tạo quyền mới để vượt giới hạn của Lab.

| Vấn đề thực tế | Cách xử lý | Kết quả |
| --- | --- | --- |
| Chưa có Learner Lab lúc chuẩn bị | Nghiên cứu, thiết kế và tạo CSV trước; triển khai khi truy cập được Lab | Đã truy cập Lab ngày 05/12/2026 |
| Lệnh `python` không được nhận diện | Dùng `py` (Python Launcher) | Generator chạy thành công, 10.100 bản ghi |
| Tên bucket khác thiết kế ban đầu | Cập nhật tên bucket và đường dẫn Athena trong JSON | JSON hợp lệ, đã push commit `d6a8378` |
| Giao diện Glue mới không có Databases ở menu chính | Mở Catalog explorer, AWSDataCatalog rồi Databases | Đã tạo `retail_etl_db` |
| Git push bị từ chối và xung đột modify/delete | Pull rebase, giữ phiên bản nghiên cứu của nhóm và hoàn tất rebase | Push thành công; trạng thái sạch ở lần kiểm tra sau khi push cấu hình |

## 12. Cấu trúc sản phẩm nộp tuần 1

```text
tuan_1/
├── diagrams/
│   ├── architecture.drawio
│   └── architecture.png
├── docs/
│   ├── nghien_cuu_dich_vu.md
│   ├── thiet_ke_du_lieu.md
│   ├── phan_cong_cong_viec.md
│   ├── worklog.md
│   └── bao_cao_tuan_1.md
├── evidence/
├── infra/
│   └── foundation-config.json
├── scripts/
│   └── generate_data.py
├── data/
│   └── sales.csv
└── README.md
```

Repository được tổ chức theo từng tuần. Các file YAML, parameters và PowerShell hỗ trợ đã được chuẩn bị trong repository; chưa có minh chứng triển khai CloudFormation hay chạy các script đó. Cần đối chiếu tên bucket và tags trước khi sử dụng. Worklog được hoàn thiện theo giờ thực tế của hai thành viên.

## 13. Công bố nội dung được AI hỗ trợ

Nhóm sử dụng ChatGPT để tham khảo kiến trúc và dịch vụ AWS, gợi ý cấu hình, hỗ trợ thiết kế schema và quy tắc tạo dữ liệu giả lập, xây dựng bản nháp phân công, worklog và báo cáo. AI không trực tiếp xác nhận việc triển khai trên tài khoản Learner Lab của nhóm. Hai sinh viên có trách nhiệm đọc tài liệu chính thức, kiểm tra và chỉnh sửa mã nguồn, tự thực hiện các thao tác AWS, thu thập minh chứng thật và giải thích được các quyết định thiết kế khi vấn đáp.

## 14. Kết luận tuần 1

Phương án thiết kế sử dụng kiến trúc serverless với S3, AWS Glue và Athena, tách dữ liệu nguồn và dữ liệu đầu ra, bổ sung metadata trong Data Catalog và dự kiến điều phối Crawler → Job → Crawler. Thiết kế hướng đến tuân thủ giới hạn Learner Lab và tránh tạo tài nguyên không cần thiết. Nhóm đã chuẩn bị sơ đồ, dữ liệu nguồn và triển khai các thành phần nền tảng S3, Glue Database, Athena; truy vấn metadata thành công và mã nguồn, cấu hình, ảnh minh chứng đã được cập nhật lên GitHub. Trước khi nghiệm thu tuần 1, nhóm cần rà soát chi tiết minh chứng, xác nhận giờ thực tế của từng thành viên, ghi nhận chi phí và cleanup. Chưa ghi nhận Crawler, Glue Job, Workflow hoặc Parquet đầu ra đã chạy.

## 15. Tài liệu tham khảo

1. [Amazon S3 User Guide](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html)
2. [Amazon S3 – Block Public Access](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html)
3. [AWS Glue Developer Guide](https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html)
4. [AWS Glue – Workflows](https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html)
5. [AWS Glue – Worker types](https://docs.aws.amazon.com/glue/latest/dg/worker-types.html)
6. [Amazon Athena User Guide](https://docs.aws.amazon.com/athena/latest/ug/what-is.html)
7. [Amazon Athena – Partition your data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html)
8. [PySpark API Reference](https://spark.apache.org/docs/latest/api/python/)
9. [Apache Parquet Documentation](https://parquet.apache.org/docs/)
10. [AWS Glue Pricing](https://aws.amazon.com/glue/pricing/)
11. [Tài liệu nghiên cứu dịch vụ của nhóm](nghien_cuu_dich_vu.md)
