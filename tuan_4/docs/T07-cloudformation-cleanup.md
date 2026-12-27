# TUẦN 4 – T07: DỌN DẸP CLOUDFORMATION VÀ BẢO TOÀN TÀI NGUYÊN

**Sinh viên:** Trần Nguyễn Tân Tiến  
**MSSV:** 24110061  
**Đề tài:** ETL Pipeline with AWS Glue (PySpark)  
**AWS Region:** us-east-1

---

## 1. Mục tiêu

Thực hiện dọn dẹp tài nguyên CloudFormation sau khi hoàn thành các bước kiểm thử ETL trong Tuần 4.

Mục tiêu chính:

- Xóa các tài nguyên tự động hóa Workflow không còn cần thiết.
- Dọn dẹp CloudFormation Stack đã triển khai.
- Kiểm tra trạng thái các Glue Jobs và Crawlers sau khi cleanup.
- Bảo toàn AWS Glue Data Catalog và dữ liệu trên Amazon S3.
- Đảm bảo các kết quả ETL vẫn được giữ lại phục vụ báo cáo và trình diễn dự án.

## 2. Xóa CloudFormation Stack

Tiến hành xóa CloudFormation Stack có tên:

`retail-etl-week4-stack`

Lệnh thực hiện:

```bash
aws cloudformation delete-stack \
    --stack-name retail-etl-week4-stack
```

Sau khi thực hiện lệnh, sử dụng `aws cloudformation wait stack-delete-complete` để chờ quá trình xóa hoàn tất.

Tiếp tục kiểm tra bằng lệnh `describe-stacks`.

Kết quả trả về:

`ValidationError: Stack with id retail-etl-week4-stack does not exist`

Điều này xác nhận CloudFormation Stack đã được xóa thành công và không còn tồn tại trong tài khoản AWS.

**Minh chứng:** `39-cloudformation-stack-cleanup.png`

## 3. Kiểm tra và bảo toàn AWS Glue Resources

Sau khi xóa CloudFormation Stack, tiến hành kiểm tra lại các tài nguyên AWS Glue.

Kết quả xác minh:

**Glue Jobs:**
- Baseline Job: `retail-csv-to-parquet`
- Optimized Job: `retail-csv-to-parquet-optimized`

**Glue Crawlers:**
- Raw Crawler: `retail-raw-crawler`
- Curated Crawler: `retail-curated-crawler`

Cả hai Glue Jobs và hai Glue Crawlers vẫn tồn tại sau khi cleanup.

Trong khi đó, Glue Workflow `retail-etl-workflow` và ba Trigger liên quan đã được xóa cùng với CloudFormation Stack.

Điều này phù hợp với mục tiêu dọn dẹp tài nguyên tự động hóa nhưng vẫn giữ lại các thành phần xử lý dữ liệu của dự án.

**Minh chứng:** `40-glue-resources-preservation.png`

## 4. Kiểm tra và bảo toàn Glue Data Catalog

Tiến hành kiểm tra Database:

`retail_etl_db`

Kết quả trả về xác nhận Database vẫn tồn tại sau khi xóa CloudFormation Stack.

Các thông tin trong Glue Data Catalog được bảo toàn, phục vụ việc truy cập và đối chiếu dữ liệu đã xử lý.

## 5. Kiểm tra và bảo toàn Amazon S3

Bucket S3 của dự án:

`aws-glue-etl-24110066-24110061`

Sau quá trình cleanup, Bucket vẫn có thể truy cập bình thường.

Các thư mục dữ liệu được bảo toàn:

- `raw/`: Chứa dữ liệu CSV nguồn ban đầu.
- `curated/`: Chứa dữ liệu Parquet đã xử lý theo phương pháp Baseline.
- `experimental/`: Chứa dữ liệu thử nghiệm và kết quả tối ưu.
- `scripts/`: Chứa các script phục vụ xử lý ETL.
- `athena-results/`: Chứa kết quả truy vấn Athena.
- `temp/`: Thư mục lưu trữ dữ liệu tạm thời.

Dữ liệu nguồn và các kết quả Parquet hiện có không bị xóa trong quá trình cleanup.

**Minh chứng:** `41-s3-data-preservation.png`

## 6. Kết luận

Nhiệm vụ T07 đã hoàn thành quá trình dọn dẹp CloudFormation Stack.

Các tài nguyên tự động hóa Workflow và ba Trigger liên quan đã được xóa thành công.

Đồng thời, các tài nguyên quan trọng phục vụ xử lý và lưu trữ dữ liệu vẫn được bảo toàn, bao gồm:

- Hai AWS Glue Jobs.
- Hai AWS Glue Crawlers.
- Glue Database `retail_etl_db`.
- Amazon S3 Bucket và dữ liệu ETL.
- Các kết quả CSV và Parquet phục vụ đối chiếu.

Quá trình cleanup giúp hạn chế các tài nguyên tự động hóa không còn cần thiết nhưng vẫn giữ lại dữ liệu và kết quả thực nghiệm của dự án.

**Kết quả: Hoàn thành CloudFormation Cleanup và xác minh bảo toàn tài nguyên.**