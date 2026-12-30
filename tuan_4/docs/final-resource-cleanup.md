# WEEK 4 – V05: KIỂM TRA VÀ DỌN DẸP TÀI NGUYÊN AWS CUỐI KỲ

**Sinh viên:** Nguyễn Hữu Vinh  
**MSSV:** 24110066  
**Dự án:** ETL Pipeline with AWS Glue (PySpark)  
**AWS Region:** us-east-1

## 1. Mục tiêu

Thực hiện dọn dẹp các tài nguyên AWS sau khi hoàn thành kiểm thử ETL, tối ưu hiệu năng và triển khai Workflow. Mục tiêu là loại bỏ các tài nguyên không còn sử dụng, hạn chế phát sinh chi phí và bảo đảm dữ liệu dự án đã được sao lưu.

## 2. Kiểm tra trước khi dọn dẹp

Kết quả kiểm tra ban đầu:

- 2 AWS Glue Jobs.
- 2 AWS Glue Crawlers.
- 0 Glue Workflows.
- 0 Glue Triggers.
- 1 Glue Database: retail_etl_db.
- 3 Glue Catalog Tables.
- 1 Amazon S3 Bucket chứa 207 objects, tổng dung lượng 1.102.133 bytes.


## 3. Sao lưu dữ liệu

Nhóm đã đồng bộ dữ liệu từ Amazon S3 về AWS CloudShell và tải bản sao lưu `week4-v05-s3-backup.zip` về máy tính.

Đối chiếu thư mục `tuan_4/results/vinh/V05/` trên GitHub tại commit `cd9b2c5`, nhóm ghi nhận **207 tệp**, tổng dung lượng **1.118.114 byte**. Phép đếm bỏ qua hai đối tượng đánh dấu thư mục S3 có kích thước 0 byte.

Bản sao lưu và các minh chứng được lưu trong kho để phục vụ đối chiếu sau khi hoàn thành dự án.
Dữ liệu được lưu tại:

`tuan_4/results/vinh/V05/`

Bản sao lưu được giữ lại để phục vụ đối chiếu và kiểm tra sau khi hoàn thành dự án.

## 4. Dọn dẹp AWS Glue

Đã xóa các tài nguyên:

- retail-csv-to-parquet.
- retail-csv-to-parquet-optimized.
- retail-raw-crawler.
- retail-curated-crawler.
- Các bảng raw_sales, curated_sales và curated_sales_optimized.
- Database retail_etl_db.

Sau khi kiểm tra, chỉ còn database mặc định `default`.

## 5. Dọn dẹp Amazon S3

Đã xóa bucket:

`aws-glue-etl-24110066-24110061`

Bucket chứa dữ liệu CSV, Parquet, mã nguồn ETL và các thư mục phục vụ quá trình xử lý dữ liệu.

Kết quả xác minh:

- Lệnh `aws s3 ls` không còn hiển thị bucket dự án.
- Lệnh `aws s3api head-bucket` trả về lỗi 404 Not Found, xác nhận bucket không còn tồn tại.

## 6. Kiểm tra tài nguyên sau cleanup

Kết quả kiểm tra cuối:

| Tài nguyên | Kết quả |
|---|---|
| Glue Jobs | Không còn |
| Glue Crawlers | Không còn |
| Glue Workflows | Không còn |
| Glue Database dự án | Không còn |
| S3 Bucket dự án | Không còn |
| CloudFormation Stack dự án | Đã xóa trước đó |

Một CloudFormation Stack khác vẫn xuất hiện trong tài khoản nhưng chưa xác định thuộc phạm vi dự án nên không thực hiện xóa.

## 7. Minh chứng

Ảnh minh chứng được lưu tại:

`tuan_4/evidence/vinh/`

- 34-pre-cleanup-resource-inventory.png
- 35-glue-jobs-crawlers-cleanup.png
- 36-glue-catalog-cleanup.png
- 37-s3-bucket-cleanup.png
- 38-final-aws-resource-cleanup.png

## 8. Kết luận

Đã hoàn thành việc dọn dẹp các tài nguyên AWS thuộc dự án ETL Pipeline with AWS Glue.

Dữ liệu S3 đã được sao lưu trước khi xóa. Các Glue Jobs, Crawlers, Database và S3 Bucket của dự án đã được loại bỏ thành công.

Việc cleanup giúp hạn chế tài nguyên không còn sử dụng và giảm nguy cơ phát sinh chi phí AWS ngoài dự kiến.

**Kết quả: Hoàn thành V05 – AWS Resource Cleanup.**