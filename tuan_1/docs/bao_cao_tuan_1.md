# BÁO CÁO TIẾN ĐỘ TUẦN 1

## ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet

| Thông tin | Nội dung |
| --- | --- |
| Môn học | Cloud Computing đợt 2 – HK1 2026–2027 |
| Nhóm đề tài | Data & Analytics |
| Giảng viên hướng dẫn | Huỳnh Xuân Phụng |
| Sinh viên | 24110061 – Trần Nguyễn Tân Tiến |
| Trưởng nhóm | 24110066 – Nguyễn Hữu Vinh |
| Giai đoạn | Tuần 1 – Khảo sát, thiết kế và triển khai nền tảng |
| Thời gian thực hiện | [Điền ngày bắt đầu và ngày kết thúc thực tế] |
| Repository | [Điền đường dẫn GitHub] |

> **Trạng thái:** Bản báo cáo tuần 1 đã soạn phần nghiên cứu và thiết kế. Các mục xác nhận triển khai, ảnh chụp, chi phí, giờ làm và kết quả kiểm thử AWS cần được nhóm cập nhật sau khi thực hiện trên AWS Learner Lab. Không sử dụng nội dung dự kiến như bằng chứng đã triển khai.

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

Sơ đồ dưới đây mô tả thiết kế toàn bộ hệ thống, không khẳng định tài nguyên đã triển khai. Mũi tên liền thể hiện luồng dữ liệu hoặc thao tác với metadata; mũi tên nét đứt thể hiện điều phối, quyền hoặc giám sát.

```mermaid
flowchart TD
    Source[CSV giả lập] --> Raw[S3 raw/sales/]
    subgraph AWS["AWS Cloud - us-east-1"]
        Raw --> CR[Raw Crawler]
        Raw --> Job[Glue Job - PySpark]
        subgraph WF[Glue Workflow]
            Start[Scheduled Trigger] -.-> CR
            CR -.->|Succeeded| Job
            Job -.->|Succeeded| CC[Curated Crawler]
        end
        Job --> Curated[S3 curated/sales/ - Partitioned Parquet]
        Curated --> CC
        CR --> Catalog[Glue Data Catalog]
        CC --> Catalog
        Catalog --> Athena[Amazon Athena]
        Curated --> Athena
        Athena --> Results[S3 athena-results/]
        Role[IAM LabRole] -.-> CR
        Role -.-> Job
        Role -.-> CC
        Job -.-> Logs[Amazon CloudWatch]
    end
```

Sơ đồ Draw.io và ảnh xuất PNG sẽ được lưu tại `../diagrams/architecture.drawio` và `../diagrams/architecture.png` sau khi nhóm hoàn thành. Sơ đồ cần tách luồng dữ liệu khỏi luồng kích hoạt để làm rõ Crawler chỉ tạo metadata, không trực tiếp truyền hoặc chuyển đổi dữ liệu.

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
| S3 Bucket | `aws-glue-etl-24110066` | Tạo, cấu hình và upload CSV |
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
| Tags | `Project=aws-glue-etl`, `Owner=24110066` | Gắn trên tài nguyên hỗ trợ tags |

Tên bucket thông thường cần khả dụng; nếu phải thêm hậu tố, cập nhật tất cả các đường dẫn và tài liệu cấu hình. Giá trị Owner sử dụng MSSV trưởng nhóm đại diện nhóm, có thể thay đổi theo quy định cụ thể của giảng viên.

## 5. Thiết kế và chuẩn bị dữ liệu

Dữ liệu giả lập được sinh bằng Python, không sử dụng thông tin khách hàng thực. File `sales.csv` dự kiến có 10.100 dòng dữ liệu: 10.000 dòng gốc và 100 dòng trùng bổ sung, không tính header. Script sử dụng seed 42, dữ liệu ngày trong khoảng từ 01/01/2026 đến 01/12/2026.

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
| Bucket name | `aws-glue-etl-24110066` hoặc tên thực tế khả dụng |
| Object Ownership | ACLs disabled (Bucket owner enforced) |
| Block Public Access | Bật tất cả |
| Default encryption | SSE-S3 |
| Versioning | Disable |
| Object Lock | Disable |
| Project tag | `aws-glue-etl` |
| Owner tag | `24110066` |

Tạo các prefix và upload CSV vào đúng vị trí. S3 sử dụng object key/prefix, các thư mục hiển thị trong Console là cách biểu diễn logic.

```text
s3://aws-glue-etl-24110066/
├── raw/sales/sales.csv
├── curated/sales/
├── scripts/
├── temp/
└── athena-results/
```

Không tạo thủ công các partition năm/tháng và không đưa file Parquet giả lên S3. Kiểm tra file CSV bằng tên object, kích thước, đường dẫn và đối chiếu số bản ghi với file cục bộ.

### 6.3. Tạo Glue Database

Mở AWS Glue → Data Catalog → Databases → Add database. Tạo `retail_etl_db` với mô tả `Retail Sales ETL Pipeline`; vị trí có thể để trống do các bảng sẽ có vị trí dữ liệu riêng. Gắn tags Project/Owner nếu được hỗ trợ và quyền Lab cho phép; ghi nhận lỗi nếu thao tác bị hạn chế. Chưa cần tạo Crawler hoặc Job trong tuần 1.

### 6.4. Chuẩn bị Athena

Mở Athena → Query editor → Settings. Nếu Workgroup cho phép kết quả do người dùng cấu hình, đặt vị trí `s3://aws-glue-etl-24110066/athena-results/`. Nếu Workgroup ghi đè hoặc dùng managed query results, tuân theo cấu hình được phép, ghi nhận khác biệt; không sửa Workgroup dùng chung khi chưa được phép.

Chạy kiểm tra metadata:

```sql
SHOW DATABASES;
```

Kỳ vọng nhìn thấy `retail_etl_db` khi quyền truy cập và catalog phù hợp. Không tuyên bố truy vấn dữ liệu bán hàng thành công vì bảng CSV và Parquet chưa được tạo trong tuần này.

### 6.5. Ghi nhận cấu hình và quản lý phiên

Lưu các tên tài nguyên thực tế và thông số vào `../infra/foundation-config.json`. Đây là file ghi nhận cấu hình, không phải CloudFormation template có thể tự triển khai. Tuần 1 ưu tiên thao tác Console để hiểu cấu hình; không bắt buộc tạo stack IaC nếu chưa cần hoặc chưa được cấp quyền.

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

Bảng này cần điền sau khi thao tác trên AWS; các tên ảnh là quy ước lưu file, chưa khẳng định ảnh đã tồn tại. Mỗi minh chứng phải thể hiện Account ID, Region và thời gian theo yêu cầu giảng viên (có thể chụp kèm thông tin phiên đối với dịch vụ toàn cục). Không chụp hoặc công khai credentials. Nếu repository công khai, trao đổi với giảng viên về cách nộp minh chứng có Account ID qua kênh phù hợp.

| STT | Hạng mục | File trong `../evidence/` | Trạng thái / kết quả thực tế |
| ---: | --- | --- | --- |
| 1 | Learner Lab và ngân sách ban đầu | `01-learner-lab.png` | Chưa cập nhật |
| 2 | Region us-east-1 | `02-region.png` | Chưa cập nhật |
| 3 | IAM LabRole | `03-iam-labrole.png` | Chưa cập nhật |
| 4 | VPC hiện có | `04-vpc.png` | Chưa cập nhật |
| 5 | S3 Bucket | `05-s3-bucket.png` | Chưa cập nhật |
| 6 | Tags Project/Owner | `06-s3-tags.png` | Chưa cập nhật |
| 7 | Cấu hình bảo mật S3 | `07-s3-security.png` | Chưa cập nhật |
| 8 | Cấu trúc prefix | `08-s3-folders.png` | Chưa cập nhật |
| 9 | Upload CSV | `09-upload-csv.png` | Chưa cập nhật |
| 10 | Glue Database và tags (nếu được phép) | `10-glue-database.png` | Chưa cập nhật |
| 11 | Athena – kiểm tra catalog | `11-athena.png` | Chưa cập nhật |
| 12 | Kiểm tra chi phí cuối phiên | `12-budget.png` | Chưa cập nhật |
| 13 | Dọn tài nguyên dự án | `13-cleanup.png` | Chưa cập nhật |

### 8.1. Thông tin tài nguyên thực tế

| Thông tin | Giá trị thực tế cần điền |
| --- | --- |
| Thời gian triển khai (kèm múi giờ) | — |
| AWS Account ID (nộp theo yêu cầu GVHD) | — |
| Region | — |
| IAM LabRole / kết quả kiểm tra quyền | — |
| VPC ID, CIDR, trạng thái (nếu có và xem được) | — |
| S3 Bucket name | — |
| S3 tags, mã hóa, Block Public Access | — |
| CSV object key, kích thước và số dòng đã đối chiếu | — |
| Glue Database, tags | — |
| Athena Workgroup, vị trí kết quả | — |
| Kết quả SHOW DATABASES | — |
| Trạng thái dọn tài nguyên | — |

### 8.2. Tiêu chí nghiệm thu tuần 1

- [ ] Đã rà soát nghiên cứu dịch vụ và tài liệu tham khảo.
- [ ] Đã hoàn thiện sơ đồ Draw.io và PNG.
- [ ] Đã chạy generator, kiểm tra CSV thực tế.
- [ ] Đã kiểm tra Region, LabRole và VPC; ghi nhận hạn chế quyền nếu có.
- [ ] Đã tạo S3 đúng cấu hình bảo mật, tags và upload CSV.
- [ ] Đã tạo Glue Database, kiểm tra Athena và ghi nhận tags.
- [ ] Đã chụp minh chứng AWS và cập nhật kết quả thực tế.
- [ ] Đã sao lưu, dọn tài nguyên theo quy định và ghi nhận chi phí.
- [ ] Hai sinh viên đã ghi nhận tối thiểu 8 giờ thực tế/người.
- [ ] Đã cập nhật README, báo cáo, source và cấu hình trên GitHub.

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
| Chưa cập nhật | — | — |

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

Cấu trúc trên là danh mục sản phẩm cần hoàn thiện, không phải danh sách xác nhận toàn bộ file đã tồn tại. Repository GitHub của nhóm sẽ tổ chức theo từng tuần; hiện chỉ tập trung vào `tuan_1`.

## 13. Công bố nội dung được AI hỗ trợ

Nhóm sử dụng ChatGPT để tham khảo kiến trúc và dịch vụ AWS, gợi ý cấu hình, hỗ trợ thiết kế schema và quy tắc tạo dữ liệu giả lập, xây dựng bản nháp phân công, worklog và báo cáo. AI không trực tiếp xác nhận việc triển khai trên tài khoản Learner Lab của nhóm. Hai sinh viên có trách nhiệm đọc tài liệu chính thức, kiểm tra và chỉnh sửa mã nguồn, tự thực hiện các thao tác AWS, thu thập minh chứng thật và giải thích được các quyết định thiết kế khi vấn đáp.

## 14. Kết luận tuần 1

Phương án thiết kế sử dụng kiến trúc serverless với S3, AWS Glue và Athena, tách dữ liệu nguồn và dữ liệu đầu ra, bổ sung metadata trong Data Catalog và dự kiến điều phối Crawler → Job → Crawler. Thiết kế hướng đến tuân thủ giới hạn Learner Lab và tránh tạo tài nguyên không cần thiết. Nhóm cần hoàn tất triển khai nền tảng, kiểm tra thực tế, bổ sung sơ đồ và minh chứng, xác nhận số giờ làm và cleanup để nghiệm thu tuần 1. Chỉ sau khi có các kết quả thực tế mới cập nhật trạng thái hoàn thành trong báo cáo và README.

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
