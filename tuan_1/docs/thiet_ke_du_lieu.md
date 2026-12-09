# TUẦN 1 – THIẾT KẾ DỮ LIỆU

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – HK1 2026–2027  
**Mã học phần:** CLCO332779  
**GVHD:** Huỳnh Xuân Phụng  
**Thành viên:** 24110061 – Trần Nguyễn Tân Tiến; 24110066 – Nguyễn Hữu Vinh (trưởng nhóm).

## 1. Mục tiêu và phạm vi

Nhóm lựa chọn dữ liệu đơn hàng bán linh kiện máy tính để mô phỏng nguồn dữ liệu bán lẻ. Dữ liệu đầu vào là CSV; đầu ra dự kiến là Parquet có phân vùng theo năm và tháng, phục vụ truy vấn bằng Athena. Một bản ghi tương ứng với một đơn hàng gồm một loại sản phẩm và số lượng mua. `order_id` là khóa nghiệp vụ duy nhất của đơn hàng hợp lệ.

Tuần 1 đã chuẩn bị dữ liệu CSV và quy tắc xử lý. Chương trình sinh dữ liệu đã chạy thành công trên máy tính; chưa chạy ETL trên AWS Glue.

## 2. Nguồn dữ liệu

| Thuộc tính | Thiết kế |
| --- | --- |
| Nguồn | Dữ liệu giả lập bằng Python, không thu thập thông tin khách hàng thật |
| Script | `../scripts/generate_data.py` |
| File | `../data/sales.csv` |
| Encoding | UTF-8 |
| Dấu phân cách | Dấu phẩy (`,`) |
| Header | Có, gồm 7 cột |
| Số dòng dữ liệu | 10.000 dòng gốc + 100 dòng trùng = 10.100 (không tính header) |
| Thời gian | 01/01/2026 đến 01/12/2026, theo khoảng ngẫu nhiên 0–334 ngày kể từ 01/01/2026 |
| Seed | 42, giúp tái tạo cùng dữ liệu khi dùng cùng script và môi trường tương thích |
| Đơn vị tiền | VND |

Danh mục sản phẩm mô phỏng (đơn giá giả định, không phải giá thị trường):

| product | category | unit_price (VND) |
| --- | --- | ---: |
| Mouse | Accessories | 150000 |
| Keyboard | Accessories | 350000 |
| Monitor | Monitor | 2500000 |
| RAM 16GB | RAM | 1200000 |
| SSD 1TB | Storage | 1800000 |
| RTX 3050 | GPU | 5000000 |
| Ryzen 5 7500F | CPU | 2800000 |

Các thành phố: `HCM`, `Ha Noi`, `Da Nang`, `Dong Nai` (tên địa điểm dùng để mô phỏng, giữ nguyên quy ước chuỗi của bộ sinh dữ liệu).

### 2.1. Kết quả tạo dữ liệu thực tế

Chạy từ thư mục gốc repository trên Windows bằng Python Launcher (Python 3.14.10):

```powershell
py tuan_1/scripts/generate_data.py
```

Kết quả Terminal:

```text
Created: D:\AWS-Glue-ETL-Project\tuan_1\data\sales.csv
Total rows: 10100
```

Số lượng bản ghi do generator thông báo là 10.100, không tính header. Mã nguồn và CSV đã được commit lên GitHub. Các thống kê lỗi chi tiết ở mục 7 là kỳ vọng theo quy tắc sinh dữ liệu, chưa phải thống kê đọc trực tiếp toàn bộ CSV.

- [Script sinh dữ liệu](../scripts/generate_data.py)
- [File CSV](../data/sales.csv)
- [Minh chứng upload CSV](../evidence/11-upload-csv.png)

## 3. Schema đầu vào

CSV lưu dữ liệu dưới dạng văn bản. Các kiểu dưới đây là kiểu logic mong muốn sau khi kiểm tra và chuyển đổi trong ETL; không mặc định Crawler sẽ suy luận chính xác mọi trường.

| Cột | Kiểu logic | Bắt buộc | Ràng buộc và ý nghĩa |
| --- | --- | --- | --- |
| order_id | String | Có | Mã đơn hàng, không rỗng, duy nhất sau làm sạch. |
| order_date | Date | Có | Ngày hợp lệ theo `yyyy-MM-dd`. |
| product | String | Có | Tên sản phẩm không rỗng sau khi trim. |
| category | String | Có | Nhóm sản phẩm không rỗng. |
| quantity | Integer | Có | Số nguyên lớn hơn 0. |
| unit_price | Decimal(18,0) | Có | Đơn giá nguyên theo VND, lớn hơn 0. |
| city | String | Có | Tên địa điểm không rỗng sau khi trim. |

Ví dụ CSV minh họa (không phải trích xuất thực tế từ file đã chạy):

```csv
order_id,order_date,product,category,quantity,unit_price,city
ORD00001,2026-01-15,Mouse,Accessories,2,150000,HCM
ORD00002,2026-02-10,SSD 1TB,Storage,1,1800000,Da Nang
ORD00100,2026-03-20,,GPU,1,5000000,Ha Noi
ORD00150,2026-04-01,Keyboard,Accessories,-1,350000,HCM
ORD00200,2026-05-10,,RAM,2,,Dong Nai
ORD00250,2026-06-07,Monitor,Monitor,1,2500000,  HCM  
ORD00001,2026-01-15,Mouse,Accessories,2,150000,HCM
```

## 4. Thiết kế dữ liệu lỗi và quy tắc ETL

| Lỗi được tạo có chủ đích | Quy tắc trong generator dự kiến | Phương án xử lý |
| --- | --- | --- |
| Thiếu tên sản phẩm | Chỉ số dòng gốc chia hết cho 100 | Loại bỏ bản ghi không hợp lệ. |
| Số lượng âm | Chỉ số chia hết cho 150, gán -1 | Loại bỏ bản ghi có quantity <= 0. |
| Thiếu đơn giá | Chỉ số chia hết cho 200 | Loại bỏ bản ghi thiếu giá. |
| Khoảng trắng thừa | Chỉ số chia hết cho 250 | Trim các cột văn bản; giữ dòng nếu các trường khác hợp lệ. |
| Bản ghi trùng | Sao chép 100 dòng đầu tiên | Loại bản ghi trùng hoàn toàn. |

Thứ tự xử lý đề xuất cho tuần 2:

1. Đọc CSV có header; đọc trường nguồn dạng chuỗi để kiểm tra và chuyển kiểu có kiểm soát.
2. Trim các trường văn bản; quy đổi chuỗi rỗng thành null khi phù hợp.
3. Loại các bản ghi trùng hoàn toàn, sau đó kiểm tra mã đơn hàng duy nhất. Nếu phát hiện cùng mã nhưng nội dung khác nhau, ghi log và loại nhóm mã xung đột thay vì chọn tùy ý một dòng.
4. Chuyển ngày, số lượng, đơn giá; giá trị không chuyển được hoặc ngày không hợp lệ phải được ghi nhận và loại bỏ. Xử lý an toàn theo phiên bản Spark thực tế, tránh lỗi cast làm dừng toàn bộ Job.
5. Kiểm tra tất cả trường bắt buộc, quantity > 0 và unit_price > 0.
6. Tính `total_amount`, `year`, `month`.
7. Ghi Parquet nén Snappy, partition theo `year`, `month`; không ghi đè dữ liệu nguồn raw.

Đối với bộ sinh dữ liệu đã thiết kế, không có mã đơn hàng xung đột; các bản ghi bổ sung là bản sao hoàn toàn. Dự kiến chạy ETL theo chế độ ghi đè có kiểm soát vào đúng prefix curated của nhóm để chạy lại không nhân đôi dữ liệu. Không sử dụng chế độ ghi đè trên bucket hoặc prefix raw.

## 5. Schema đầu ra dự kiến

| Cột | Kiểu dữ liệu Spark | Ý nghĩa |
| --- | --- | --- |
| order_id | StringType | Mã đơn hàng hợp lệ |
| order_date | DateType | Ngày đặt hàng |
| product | StringType | Tên sản phẩm đã chuẩn hóa |
| category | StringType | Nhóm sản phẩm |
| quantity | IntegerType | Số lượng dương |
| unit_price | DecimalType(18,0) | Đơn giá VND |
| city | StringType | Địa điểm đã trim |
| total_amount | DecimalType(28,0) | Thành tiền = quantity × unit_price (cast có kiểm soát) |
| year | IntegerType | Năm của ngày đặt hàng; partition key |
| month | IntegerType | Tháng của ngày đặt hàng (1–12); partition key |

Khi ghi phân vùng, Spark thường biểu diễn các khóa partition qua đường dẫn thư mục thay vì lưu lặp trong từng file Parquet. Kiểu partition do Glue Crawler đưa vào Data Catalog có thể khác kiểu Spark (ví dụ string), cần xác nhận trước khi viết điều kiện SQL.

## 6. Tổ chức dữ liệu trên Amazon S3

Bucket đã tạo trên AWS Learner Lab: `aws-glue-etl-24110066-24110061`, Region `us-east-1`. Cấu trúc bên dưới kết hợp đường dẫn đầu vào theo thiết kế và đường dẫn đầu ra dự kiến; các file Parquet chưa được tạo.

```text
s3://aws-glue-etl-24110066-24110061/
├── raw/sales/sales.csv
├── curated/sales/
│   └── year=2026/
│       ├── month=1/part-....snappy.parquet
│       ├── month=2/part-....snappy.parquet
│       └── ...
├── scripts/
├── temp/
└── athena-results/
```

Đường dẫn Parquet chỉ là minh họa. Job sẽ tạo các partition và file khi thực thi ở giai đoạn sau. Crawler đầu vào và đầu ra chỉ quét các prefix tương ứng, không quét toàn bộ bucket.

Glue Database `retail_etl_db` đã được tạo và Athena đã nhận diện qua `SHOW DATABASES;`. Hai bảng dự kiến: `raw_sales` (CSV) và `curated_sales` (Parquet). Tên bảng phải được đối chiếu sau khi Crawler chạy.

## 7. Tiêu chí kiểm thử dữ liệu dự kiến

| Kiểm tra | Kỳ vọng theo thiết kế generator |
| --- | --- |
| Số dòng CSV (không tính header) | 10.100 |
| Bản ghi trùng hoàn toàn bổ sung | 100 |
| Số dòng sau loại trùng | 10.000 |
| Số dòng gốc thiếu product | 100 |
| Số dòng gốc có quantity âm | 66 |
| Số dòng gốc thiếu unit_price | 50 |
| Số dòng gốc có city cần trim | 40 |
| Số dòng gốc không hợp lệ theo hợp các quy tắc | 133 |
| Số đơn hàng hợp lệ dự kiến | 9.867 |

Các nhóm lỗi có thể chồng lấp. Ví dụ, mọi dòng chia hết cho 200 cũng chia hết cho 100; không cộng trực tiếp 100 + 66 + 50 để suy ra số dòng bị loại. Hợp các lỗi loại bỏ tương ứng với các chỉ số chia hết cho 100 hoặc 150: 100 + 66 - 33 = 133. Lỗi khoảng trắng được sửa, không tự động làm mất bản ghi. Các số liệu này là kỳ vọng tính toán từ quy tắc sinh dữ liệu, chưa phải kết quả đo trên AWS. Nếu script thay đổi, phải tính và kiểm tra lại.

Sau ETL, kỳ vọng không còn mã trùng, trường bắt buộc rỗng, giá/số lượng không hợp lệ; thành tiền chính xác, partition phù hợp ngày và có thể truy vấn bằng Athena.

## 8. Bảo mật, quản lý và AI hỗ trợ

Dữ liệu giả lập không chứa thông tin cá nhân khách hàng. [Ảnh bảo mật S3](../evidence/9-s3-security.png) xác nhận Block Public Access bật và ACLs disabled. [CLI mã hóa](../evidence/17-s3-encryption.png) xác nhận SSE-S3 (AES256); [CLI Versioning](../evidence/18-s3-versioning.png) trả None, nghĩa là chưa bật Versioning. Cả S3 và Glue Database đã có Project/Owner tags trước cleanup ([S3](../evidence/8-s3-tags.png), [Glue](../evidence/15-glue-tags.png)). Không ghi thông tin xác thực vào CSV, code hoặc Git. Nhóm đã chạy generator; minh chứng upload lên Learner Lab được lưu theo tên file ở mục 2.1. Ảnh upload xác nhận `sales.csv` 533.1 KB, thành công 100%, không có file lỗi.

ChatGPT hỗ trợ thiết kế schema, dữ liệu lỗi, logic xử lý và tiêu chí kiểm thử. Nhóm cần đối chiếu với script thực tế và giải thích được từng quy tắc.

## 9. Liên kết với nền tảng đã triển khai

| Thành phần | Giá trị |
| --- | --- |
| S3 input | `s3://aws-glue-etl-24110066-24110061/raw/sales/sales.csv` |
| S3 output dự kiến | `s3://aws-glue-etl-24110066-24110061/curated/sales/` |
| Glue Database | `retail_etl_db` |
| Athena query results | `s3://aws-glue-etl-24110066-24110061/athena-results/` |
| Kiểm thử metadata | `SHOW DATABASES;` — Completed, runtime 438 ms |

Kết quả Athena chỉ xác nhận khả năng truy cập catalog, chưa xác nhận nội dung CSV hay Parquet. Xem [cấu hình nền tảng](../infra/foundation-config.json) và [báo cáo tuần 1](bao_cao_tuan_1.md).

Sau cleanup ngày 05/12/2026, bucket và database nhóm đã được xóa ([minh chứng](../evidence/19-cleanup-check.png)). Các URI ở trên là cấu hình đã sử dụng, không phải tài nguyên còn tồn tại. Giữ file CSV và generator trên Git; khi sang tuần 2, tái tạo nền tảng, upload lại CSV và kiểm tra Athena. Chưa có dữ liệu Parquet thực tế.

## 10. Tài liệu tham khảo

- [PySpark DataFrame API](https://spark.apache.org/docs/latest/api/python/reference/pyspark.sql/dataframe.html)
- [Apache Parquet](https://parquet.apache.org/docs/)
- [Athena – Partition your data](https://docs.aws.amazon.com/athena/latest/ug/partitions.html)
- [Nghiên cứu dịch vụ của nhóm](nghien_cuu_dich_vu.md)
