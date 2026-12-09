# TUẦN 1 – NGHIÊN CỨU CÁC DỊCH VỤ AWS

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – HK1 2026–2027  
**Giảng viên hướng dẫn:** Huỳnh Xuân Phụng  
**Nhóm đề tài:** Data & Analytics  
**Mã học phần:** CLCO332779

### Thành viên thực hiện

| MSSV | Họ và tên | Vai trò |
| --- | --- | --- |
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm |
| 24110061 | Trần Nguyễn Tân Tiến | Thành viên |

## 1. Mục tiêu nghiên cứu

Tìm hiểu các dịch vụ và công nghệ cần thiết để xây dựng quy trình ETL trên AWS Learner Lab. Hệ thống dự kiến tiếp nhận dữ liệu đơn hàng bán linh kiện máy tính dạng CSV, làm sạch và biến đổi bằng PySpark, lưu kết quả dưới dạng Parquet có phân vùng và hỗ trợ truy vấn bằng SQL.

Phạm vi tuần 1 là nghiên cứu, lựa chọn công nghệ và xác định cấu hình nền tảng. Các nội dung về Job, Crawler, Workflow và giám sát trong tài liệu này là thiết kế dự kiến, chưa phải kết quả chạy thực tế trên AWS.

### Phân công nghiên cứu dịch vụ

| Thành viên | Nội dung nghiên cứu được phân công | Thời gian dự kiến |
| --- | --- | ---: |
| Trần Nguyễn Tân Tiến – 24110061 | Amazon S3, Glue Data Catalog, Glue Crawler, Amazon Athena, CSV và Apache Parquet; tìm hiểu schema và phân vùng dữ liệu. | 2 giờ |
| Nguyễn Hữu Vinh – 24110066 (trưởng nhóm) | Glue Job, PySpark, Trigger, Workflow, IAM LabRole, VPC, CloudWatch; tìm hiểu giới hạn tài nguyên và phương án kiến trúc. | 1,5 giờ |

Hai thành viên phối hợp rà soát tài liệu, thống nhất kiến trúc và các quy tắc ETL. Thời gian trong bảng chỉ là phần nghiên cứu dự kiến, không phải toàn bộ thời lượng tuần 1. Mỗi sinh viên cần thực hiện tối thiểu 8 giờ trong tuần và cập nhật công việc, số giờ thực tế trong [worklog.csv](./worklog.csv). Chi tiết nhiệm vụ được trình bày trong [phan_cong_cong_viec.md](./phan_cong_cong_viec.md).


## 2. Tổng quan ETL và kiến trúc serverless

ETL (Extract, Transform, Load) là quy trình trích xuất, biến đổi và nạp dữ liệu từ nguồn vào nơi lưu trữ phục vụ phân tích.

| Giai đoạn | Ý nghĩa | Áp dụng vào đề tài |
| --- | --- | --- |
| Extract | Đọc dữ liệu nguồn | Đọc file CSV từ Amazon S3. |
| Transform | Làm sạch và biến đổi dữ liệu | Loại bản ghi trùng, xử lý dữ liệu thiếu, chuẩn hóa kiểu dữ liệu, tính thành tiền và xác định năm/tháng. |
| Load | Ghi dữ liệu đã xử lý | Ghi Parquet có phân vùng vào Amazon S3. |

Kiến trúc serverless sử dụng các dịch vụ do AWS quản lý hạ tầng thực thi. Nhóm không phải tự cấp phát hay quản trị máy chủ EC2 cho chương trình ETL hoặc công cụ truy vấn. Serverless không đồng nghĩa với miễn phí: tài nguyên lưu trữ, tính toán, truy vấn và giám sát vẫn có thể phát sinh chi phí.

## 3. Amazon S3 (Simple Storage Service)

### 3.1. Khái niệm

Amazon S3 là dịch vụ lưu trữ đối tượng. Dữ liệu được lưu dưới dạng object trong bucket. Mỗi object có một key định danh trong bucket; prefix là phần đầu của key, cho phép tổ chức dữ liệu giống cấu trúc thư mục.

### 3.2. Áp dụng vào đề tài

Sử dụng một bucket để lưu dữ liệu đầu vào, dữ liệu đầu ra, mã nguồn và các kết quả truy vấn. Bucket đã tạo trên Learner Lab có tên `aws-glue-etl-24110066-24110061`. Cấu trúc prefix theo thiết kế và file cấu hình:

```text
s3://aws-glue-etl-24110066-24110061/
├── raw/sales/          # CSV đầu vào
├── curated/sales/      # Parquet đã xử lý
├── scripts/            # Mã nguồn PySpark
├── temp/               # Dữ liệu tạm của Glue
└── athena-results/     # Kết quả truy vấn Athena
```

Việc tách vùng raw và curated giúp bảo toàn dữ liệu gốc, hỗ trợ kiểm tra kết quả ETL và xử lý lại khi cần. Crawler đầu vào chỉ quét `raw/sales/`; Crawler đầu ra chỉ quét `curated/sales/` để tránh nhận diện nhầm dữ liệu hoặc kết quả truy vấn.

### 3.3. Bảo mật và cấu hình

- Sử dụng Region `us-east-1`.
- Bật Block Public Access và giữ ACLs disabled.
- Sử dụng mã hóa phía máy chủ bằng khóa do S3 quản lý (SSE-S3).
- Tắt versioning trong thiết kế thử nghiệm để đơn giản hóa việc dọn dữ liệu.
- Gắn tags `Project` và `Owner` theo yêu cầu giảng viên.
- Không công khai bucket hoặc thông tin xác thực AWS.

Tài liệu tham khảo: [Amazon S3 User Guide][1], [S3 Block Public Access][2].

## 4. AWS Glue

AWS Glue là dịch vụ tích hợp dữ liệu được quản lý, cung cấp các thành phần để khám phá, lập danh mục, xử lý và điều phối dữ liệu. Đây là dịch vụ trung tâm của đề tài.

### 4.1. AWS Glue Data Catalog

Data Catalog quản lý metadata, bao gồm tên bảng, kiểu dữ liệu của cột, định dạng file, đường dẫn lưu trữ và thông tin phân vùng. Database trong Data Catalog là nơi tổ chức các bảng metadata, không phải nơi lưu toàn bộ bản ghi như một hệ quản trị cơ sở dữ liệu quan hệ.

Database `retail_etl_db` đã được tạo trên AWS Glue Data Catalog và được Athena nhận diện trong truy vấn kiểm tra tuần 1.

| Bảng dự kiến | Định dạng | Nguồn dữ liệu |
| --- | --- | --- |
| `raw_sales` | CSV | `raw/sales/` |
| `curated_sales` | Parquet | `curated/sales/` |

Tên bảng thực tế phụ thuộc vào cấu hình Crawler và sẽ được xác nhận khi triển khai.

### 4.2. AWS Glue Crawler

Crawler khảo sát dữ liệu nguồn, sử dụng bộ nhận diện định dạng (classifier) để suy ra schema và cập nhật bảng trong Data Catalog. Đối với dữ liệu trên S3, Crawler cũng có thể nhận diện các phân vùng từ cấu trúc prefix.

Đề tài dự kiến sử dụng hai Crawler:

- `retail-raw-crawler`: nhận diện schema của dữ liệu CSV trước khi Job xử lý.
- `retail-curated-crawler`: nhận diện schema và partition của Parquet sau khi Job hoàn thành.

Crawler không thực hiện làm sạch bản ghi và không chuyển CSV thành Parquet; nhiệm vụ này thuộc về Glue Job. Schema do Crawler suy ra cần được kiểm tra, đặc biệt đối với cột ngày, số và giá trị thiếu.

### 4.3. AWS Glue Job và PySpark

Glue Job thực thi chương trình xử lý dữ liệu. Đề tài sử dụng Spark ETL Job với ngôn ngữ Python (PySpark).

Các bước xử lý dự kiến:

1. Đọc CSV từ S3 và xác định schema.
2. Loại bỏ dữ liệu trùng lặp, kiểm tra các trường bắt buộc.
3. Chuyển đổi kiểu dữ liệu ngày, số lượng và đơn giá; loại dữ liệu không hợp lệ.
4. Chuẩn hóa khoảng trắng trong các trường văn bản.
5. Tính `total_amount = quantity * unit_price`.
6. Tạo hai cột `year` và `month` từ `order_date`.
7. Ghi kết quả dưới định dạng Parquet, nén Snappy và phân vùng theo năm/tháng.

Cấu hình tài nguyên dự kiến:

| Thuộc tính | Giá trị |
| --- | --- |
| Job name | `retail-csv-to-parquet` |
| Job type | Spark ETL |
| IAM Role | `LabRole` |
| Worker type | `G.1X` |
| Number of workers | 2 |
| DPU được cấu hình | 2 DPU |
| Maximum concurrent runs | 1 |
| Auto Scaling | Tắt |
| Timeout | 15 phút |
| Retries | 0 |

Một worker G.1X tương ứng với 1 DPU, 4 vCPU và 16 GB bộ nhớ. Việc chọn 2 worker đáp ứng giới hạn tối đa 10 worker và phù hợp với bộ dữ liệu thử nghiệm nhỏ. Concurrency bằng 1 nhằm tránh nhiều lần chạy của cùng Job ghi vào một vùng đầu ra đồng thời. Cấu hình sẽ được kiểm chứng trên Learner Lab khi triển khai.

### 4.4. AWS Glue Trigger

Trigger là thành phần kích hoạt Job hoặc Crawler. Một số hình thức kích hoạt gồm chạy theo yêu cầu, theo lịch hoặc theo điều kiện trạng thái của tác vụ trước đó.

Đề tài dự kiến sử dụng một Trigger theo lịch để bắt đầu quy trình và các Trigger theo điều kiện thành công để chuyển sang bước tiếp theo. Nếu bước trước thất bại, bước phụ thuộc không được tiếp tục theo nhánh thành công.

### 4.5. AWS Glue Workflow

Workflow điều phối các Crawler, Job và Trigger thành một quy trình có quan hệ phụ thuộc. Chuỗi thực thi dự kiến:

```mermaid
flowchart LR
    A[Scheduled Trigger] --> B[Raw Crawler]
    B -->|Succeeded| C[PySpark ETL Job]
    C -->|Succeeded| D[Curated Crawler]
```

Cấu hình số lần chạy đồng thời của Workflow dự kiến là 1. Athena được sử dụng để truy vấn dữ liệu đầu ra sau khi quy trình hoàn thành, không phải một tác vụ Crawler/Job trong Workflow trên.

Tài liệu tham khảo: [AWS Glue][3], [Glue Crawler][4], [Glue Worker Types][5], [Glue Trigger][6], [Glue Workflow][7].

## 5. Amazon Athena

Amazon Athena là dịch vụ truy vấn dữ liệu theo mô hình serverless. Athena cho phép sử dụng SQL để phân tích dữ liệu lưu trên S3 mà không cần nhập toàn bộ dữ liệu vào một máy chủ cơ sở dữ liệu riêng.

Trong đề tài, Athena sử dụng metadata trong Glue Data Catalog để xác định schema, vị trí và phân vùng dữ liệu. Vị trí lưu kết quả đã được cấu hình thành công: `s3://aws-glue-etl-24110066-24110061/athena-results/`, Workgroup `primary`, Athena engine version 3.

Ví dụ câu truy vấn doanh thu theo nhóm sản phẩm trong tháng 11/2026 (chạy sau khi bảng Parquet được tạo):

```sql
SELECT category, SUM(total_amount) AS revenue
FROM retail_etl_db.curated_sales
WHERE year = '2026' AND month = '11'
GROUP BY category
ORDER BY revenue DESC;
```

Ví dụ giả định các partition key được Crawler khai báo dạng chuỗi. Khi triển khai phải kiểm tra schema thực tế và điều chỉnh câu SQL nếu kiểu dữ liệu khác.

Athena giúp kiểm tra dữ liệu đầu ra và đánh giá lượng dữ liệu quét. Điều kiện lọc theo partition có thể giảm lượng dữ liệu cần đọc và chi phí truy vấn trong mô hình tính phí theo dữ liệu quét.

Tài liệu tham khảo: [Amazon Athena][8], [Partition your data][9].

## 6. PySpark, CSV và Apache Parquet

### 6.1. PySpark

PySpark là giao diện Python của Apache Spark, hỗ trợ xử lý dữ liệu theo mô hình phân tán. DataFrame biểu diễn dữ liệu theo các cột có schema, cho phép lọc, biến đổi, tổng hợp và đọc/ghi nhiều định dạng file.

| Thao tác dự kiến | Mục đích |
| --- | --- |
| `read.csv()` | Đọc dữ liệu CSV. |
| `dropDuplicates()` | Loại bản ghi trùng. |
| `filter()` | Lọc dữ liệu không hợp lệ. |
| `trim()` | Loại khoảng trắng ở đầu và cuối chuỗi. |
| `cast()` / `to_date()` | Chuyển đổi kiểu dữ liệu. |
| `withColumn()` | Tạo hoặc cập nhật cột. |
| `partitionBy()` | Tổ chức dữ liệu đầu ra theo các cột phân vùng. |
| `write.parquet()` | Ghi kết quả dưới dạng Parquet. |

Các thao tác này là cơ sở để xây dựng script ETL trong tuần 2. Phiên bản PySpark sử dụng thực tế phụ thuộc vào phiên bản AWS Glue được lựa chọn.

### 6.2. So sánh CSV và Parquet

| Tiêu chí | CSV | Parquet |
| --- | --- | --- |
| Cách lưu trữ | Văn bản phân tách theo dòng và dấu phân cách | Định dạng nhị phân theo cột |
| Kiểu dữ liệu | Không lưu schema kiểu dữ liệu đầy đủ bên trong file | Lưu schema và kiểu dữ liệu |
| Khả năng đọc thủ công | Dễ đọc bằng trình soạn thảo văn bản | Cần công cụ hỗ trợ |
| Nén | Có thể nén toàn bộ file bằng công cụ ngoài | Hỗ trợ nén dữ liệu theo cấu trúc cột |
| Truy vấn phân tích | Thường cần đọc nhiều dữ liệu hơn | Có thể chỉ đọc các cột cần thiết |
| Vai trò trong đề tài | Dữ liệu thô | Dữ liệu đã xử lý |

Parquet phù hợp với truy vấn phân tích do lưu dữ liệu theo cột, có thể giảm lượng dữ liệu đọc khi chỉ truy vấn một số cột. Hiệu quả thực tế phụ thuộc vào dữ liệu, cách nén, số lượng file và truy vấn; không mặc định Parquet luôn nhanh hơn CSV trong mọi trường hợp.

### 6.3. Partitioning

Partitioning là cách tổ chức dữ liệu trên S3 dựa theo giá trị của một hoặc nhiều cột. Đề tài sử dụng hai cột `year` và `month` để nhóm các đơn hàng theo thời gian.

```text
curated/sales/
└── year=2026/
    ├── month=1/
    │   └── part-....snappy.parquet
    ├── month=2/
    │   └── part-....snappy.parquet
    └── month=11/
        └── part-....snappy.parquet
```

Đây là cấu trúc minh họa, không phải kết quả thực thi. Không cần tạo thủ công các prefix phân vùng; Job sẽ ghi chúng khi chạy. Cần tránh tạo quá nhiều file nhỏ do làm tăng chi phí quản lý và xử lý dữ liệu.

Tài liệu tham khảo: [PySpark DataFrame][10], [PySpark partitionBy][11], [Apache Parquet][12].

## 7. IAM LabRole và VPC

### 7.1. IAM LabRole

AWS IAM quản lý danh tính và quyền truy cập tài nguyên. IAM Role cung cấp quyền cho dịch vụ hoặc thực thể được phép đảm nhận role mà không cần lưu thông tin xác thực dài hạn trong mã nguồn.

Theo quy định của học phần, nhóm chỉ sử dụng `LabRole` có sẵn, không tạo IAM User hoặc Role mới. Trước khi triển khai cần kiểm tra LabRole có thể được AWS Glue đảm nhận và có quyền truy cập S3, Data Catalog, CloudWatch phù hợp. Quyền truyền role cho Glue (`iam:PassRole`) cũng cần được môi trường Lab cho phép. Không tự chỉnh sửa quyền nếu bị giới hạn; ghi nhận lỗi và báo giảng viên.

`LabInstanceProfile` liên quan đến việc cung cấp IAM Role cho EC2. Kiến trúc này không sử dụng EC2 nên không cần gắn instance profile.

### 7.2. Amazon VPC

Amazon VPC cung cấp môi trường mạng riêng logic cho tài nguyên AWS. VPC có thể chứa subnet, route table và các thành phần kết nối mạng.

Do nguồn và đích ETL đều nằm trên S3, không cần tạo VPC hoặc cấu hình kết nối mạng riêng cho Glue Job theo thiết kế này. AWS xác nhận Job chuyển đổi dữ liệu từ S3 sang S3 không yêu cầu cấu hình VPC bổ sung nếu Job không cần chạy trong subnet VPC của người dùng.

Trong tuần 1, kiểm tra VPC có sẵn nếu quyền Learner Lab cho phép, ghi nhận cấu hình và không xóa hay thay đổi tài nguyên nền tảng của lớp. Việc không tạo VPC mới, EC2 hoặc NAT Gateway giúp giảm độ phức tạp và tránh chi phí không cần thiết.

Tài liệu tham khảo: [IAM permissions for AWS Glue][13], [Network access for AWS Glue][14].

## 8. Amazon CloudWatch và quản lý chi phí

CloudWatch hỗ trợ thu thập log và chỉ số vận hành. Đối với đề tài, CloudWatch phục vụ theo dõi lỗi của Glue Job, kiểm tra thông báo từ chương trình và hỗ trợ phân tích nguyên nhân khi xử lý thất bại.

Các thông tin cần thu thập ở giai đoạn kiểm thử sau này:

- Job run ID, trạng thái chạy và thời gian thực thi.
- Worker type, số worker và DPU được cấu hình.
- Số bản ghi đầu vào, đầu ra và số bản ghi lỗi do script ghi log.
- Lượng dữ liệu Athena quét, dung lượng đầu vào/đầu ra và chi phí thực tế trên Learner Lab.

Với cấu hình worker cố định, có thể ước tính DPU-giờ của Job bằng công thức:

```text
DPU-giờ ước tính = Số worker × DPU/worker × thời gian chạy tính theo giây / 3600
```

Ví dụ giả định 2 worker G.1X chạy trong 300 giây: `2 × 1 × 300 / 3600 ≈ 0,167 DPU-giờ`. Đây chỉ là ví dụ tính toán, không phải số liệu đo của đồ án. Chi phí thực tế còn phụ thuộc vào cách tính thời gian thanh toán và các dịch vụ khác. Trường `DPUSeconds` trong API Glue có thể không được cung cấp với Job cấu hình cố định, vì vậy cần phân biệt số liệu AWS ghi nhận với giá trị tự ước tính.

Tài liệu tham khảo: [Glue monitoring][15], [Job run information][16], [Glue pricing][17], [JobRun API][18].

## 9. Áp dụng yêu cầu AWS Learner Lab

| Yêu cầu của giảng viên | Phương án thiết kế |
| --- | --- |
| Sử dụng Glue, S3, Athena | Ba dịch vụ chính của pipeline. |
| Chỉ sử dụng us-east-1 hoặc us-west-2 | Thống nhất sử dụng `us-east-1`. |
| Worker G.1X/Standard, tối đa 10 | Chọn G.1X, 2 worker. |
| Concurrency 1 | Giới hạn Job và Workflow ở 1 lần chạy đồng thời. |
| Không tạo IAM User/Role | Sử dụng LabRole có sẵn. |
| Giới hạn EC2 và EBS | Không sử dụng EC2 hoặc EBS trong thiết kế. |
| Tags Project/Owner | Gắn cho tài nguyên do nhóm tạo có hỗ trợ tags. |
| Dừng/xóa tài nguyên sau buổi thực hành | Sao lưu dữ liệu, minh chứng, dừng tác vụ và dọn tài nguyên của nhóm theo quy định. |
| Báo cáo chi phí | Ghi nhận ngân sách đầu kỳ, các lần chạy và chi phí cuối đợt. |
| Minh chứng và Git | Lưu tài liệu, mã nguồn và ảnh triển khai thật trong thư mục từng tuần. |

## 10. Đối chiếu nghiên cứu với triển khai tuần 1

Ngày 05/12/2026, nhóm triển khai nền tảng trên AWS Learner Lab. Kết quả xác nhận từ màn hình Console và Terminal:

| Thành phần | Kết quả / áp dụng |
| --- | --- |
| Region | `us-east-1` (N. Virginia) |
| S3 | Bucket `aws-glue-etl-24110066-24110061` đã được tạo |
| CSV | Generator chạy thành công, 10.100 bản ghi |
| Glue Data Catalog | Database `retail_etl_db` đã tạo |
| Athena | `SHOW DATABASES;` trả về `default` và `retail_etl_db`; Completed |
| Thời gian Athena | Queue 74 ms, runtime 438 ms; không phải runtime Glue Job |
| IAM/VPC/S3 security/tags/upload | Đã có minh chứng IAM, VPC, S3 tags, upload; CLI xác nhận Glue tags, SSE-S3, Versioning và cleanup |
| Glue Crawler, Glue Job, Workflow, CloudWatch | Thiết kế và nghiên cứu; chưa có kết quả chạy tuần 1 |

File cấu hình thống nhất: [foundation-config.json](../infra/foundation-config.json). Tags theo file cấu hình: `Project=aws-glue-etl`, `Owner=24110066-24110061`. Hai tag đã được xác nhận trên S3 qua [ảnh minh chứng](../evidence/8-s3-tags.png); tags Glue Database đã được gắn và xác nhận qua [AWS CLI](../evidence/15-glue-tags.png).

Kiểm tra Athena đã thực hiện:

```sql
SHOW DATABASES;
```

Thao tác này xác nhận truy cập metadata, chưa phải truy vấn dữ liệu bán hàng. Xem [báo cáo tuần 1](bao_cao_tuan_1.md), [thiết kế dữ liệu](thiet_ke_du_lieu.md) và [minh chứng](../evidence/).

Trước cleanup, [CLI kiểm kê](../evidence/16-resource-check.png) xác nhận tài nguyên nền tảng tồn tại, chưa có Glue Job, Crawler và Workflow. [SSE-S3](../evidence/17-s3-encryption.png) được xác nhận qua `AES256`; [Versioning](../evidence/18-s3-versioning.png) trả `None`.

Nhóm đã xóa `retail_etl_db` và làm trống, xóa bucket `aws-glue-etl-24110066-24110061` bằng AWS CLI. Tại 14:20:51 ngày 05/12/2026 (UTC+7), [ảnh kiểm tra cleanup](../evidence/19-cleanup-check.png) xác nhận danh sách S3 bucket rỗng, Glue Database chỉ còn `default`, danh sách Glue Job/Crawler/Workflow đều rỗng trong `us-east-1`. Không xóa LabRole, LabInstanceProfile, Default VPC hay Athena Workgroup `primary`. Cấu hình và CSV cục bộ được giữ để tái triển khai tuần 2.

## 11. Kết luận nghiên cứu

Phương án S3 – Glue – Athena phù hợp với mục tiêu xây dựng ETL Pipeline trên AWS Learner Lab. S3 đảm nhiệm lưu trữ, Glue thực hiện lập danh mục và xử lý dữ liệu, Athena cung cấp khả năng truy vấn SQL. PySpark và Parquet giúp triển khai quy trình làm sạch, biến đổi và tổ chức dữ liệu phục vụ phân tích.

Kết quả nghiên cứu đã được áp dụng vào thiết kế kiến trúc và triển khai nền tảng S3, Glue Data Catalog và Athena trong tuần 1. Chưa có kết quả thực thi Job, Workflow hay runtime/DPU Glue. Ngân sách hiển thị đã ghi nhận $0/$50 trước cleanup cuối, không phải số liệu thanh toán cuối kỳ. Các kết quả thực tế và minh chứng được trình bày trong báo cáo tuần 1.

## 12. Công bố sử dụng AI

Nhóm sử dụng ChatGPT để hỗ trợ tổng hợp tài liệu kỹ thuật, diễn giải các khái niệm, đề xuất cấu hình và soạn bản nghiên cứu ban đầu. Nguyễn Hữu Vinh (trưởng nhóm) và Trần Nguyễn Tân Tiến có trách nhiệm đọc lại các tài liệu tham khảo, kiểm chứng cấu hình trên AWS Learner Lab và tự giải thích được vai trò của từng dịch vụ khi vấn đáp. Hai thành viên ghi nhận nội dung AI hỗ trợ và công việc thực tế trong worklog. Không sử dụng nội dung do AI tạo thay cho minh chứng triển khai thực tế.

## 13. Tài liệu tham khảo

1. AWS – [Amazon S3 User Guide][1].
2. AWS – [Blocking public access to your Amazon S3 storage][2].
3. AWS – [What is AWS Glue?][3].
4. AWS – [Using crawlers to populate the Data Catalog][4].
5. AWS – [AWS Glue worker types][5].
6. AWS – [AWS Glue triggers][6].
7. AWS – [Overview of workflows in AWS Glue][7].
8. AWS – [What is Amazon Athena?][8].
9. AWS – [Partition your data][9].
10. Apache Spark – [Quickstart: DataFrame][10].
11. Apache Spark – [DataFrameWriter.partitionBy][11].
12. Apache – [Apache Parquet Documentation][12].
13. AWS – [Setting up IAM permissions for AWS Glue][13].
14. AWS – [Setting up network access to data stores][14].
15. AWS – [Logging and monitoring in AWS Glue][15].
16. AWS – [AWS Glue job run statuses on the console][16].
17. AWS – [AWS Glue Pricing][17].
18. AWS – [JobRun API][18].

[1]: https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html
[2]: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html
[3]: https://docs.aws.amazon.com/glue/latest/dg/what-is-glue.html
[4]: https://docs.aws.amazon.com/glue/latest/dg/add-crawler.html
[5]: https://docs.aws.amazon.com/glue/latest/dg/worker-types.html
[6]: https://docs.aws.amazon.com/glue/latest/dg/about-triggers.html
[7]: https://docs.aws.amazon.com/glue/latest/dg/workflows_overview.html
[8]: https://docs.aws.amazon.com/athena/latest/ug/what-is.html
[9]: https://docs.aws.amazon.com/athena/latest/ug/partitions.html
[10]: https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html
[11]: https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/api/pyspark.sql.DataFrameWriter.partitionBy.html
[12]: https://parquet.apache.org/docs/
[13]: https://docs.aws.amazon.com/glue/latest/dg/set-up-iam.html
[14]: https://docs.aws.amazon.com/glue/latest/dg/start-connecting.html
[15]: https://docs.aws.amazon.com/glue/latest/dg/logging-and-monitoring.html
[16]: https://docs.aws.amazon.com/glue/latest/dg/view-job-runs.html
[17]: https://aws.amazon.com/glue/pricing/
[18]: https://docs.aws.amazon.com/glue/latest/webapi/API_JobRun.html
