# T03 – KIỂM TRA CHẤT LƯỢNG DỮ LIỆU TRÊN AMAZON ATHENA

## 1. Thông tin thực hiện

- Đề tài: ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- Sinh viên: Trần Nguyễn Tân Tiến.
- MSSV: 24110061.
- Tuần thực hiện: Tuần 4.
- Nhiệm vụ: T03 – Athena Data Validation.
- Trạng thái: Hoàn thành.

## 2. Mục tiêu

Thực hiện kiểm tra tổng thể chất lượng dữ liệu trực tiếp trên Amazon Athena sau quá trình xử lý ETL bằng AWS Glue.

Kiểm chứng số lượng bản ghi, tính duy nhất của mã đơn hàng, dữ liệu không hợp lệ, tổng giá trị đơn hàng, phân vùng và tỷ lệ giữ lại dữ liệu.

Đồng thời, đối chiếu kết quả giữa Baseline ETL và Optimized ETL để đánh giá tính nhất quán của dữ liệu đầu ra.

## 3. Môi trường AWS

| Thành phần | Thông tin |
|---|---|
| AWS Account ID | 895744494442 |
| Region | us-east-1 |
| Môi trường | AWS Academy Learner Lab |
| Dịch vụ kiểm thử | Amazon Athena |
| Data Catalog | AwsDataCatalog |
| Database | retail_etl_db |
| Workgroup | primary |
| S3 Bucket | aws-glue-etl-24110066-24110061 |

Kết quả kiểm tra xác nhận môi trường AWS và các bảng dữ liệu cần thiết đã sẵn sàng.

**Minh chứng:** [10-athena-environment-verification.png](../evidence/tien/10-athena-environment-verification.png)

## 4. Kiểm tra Catalog Tables

Thực hiện truy vấn SHOW TABLES để kiểm tra các bảng trong database retail_etl_db.

Các bảng được sử dụng:

| Tên bảng | Chức năng |
|---|---|
| raw_sales | Dữ liệu CSV nguồn |
| curated_sales | Dữ liệu Parquet sau Baseline ETL |
| curated_sales_optimized | Dữ liệu Parquet sau Optimized ETL |

Kết quả: **PASS.**

**Minh chứng:** [11-athena-catalog-tables.png](../evidence/tien/11-athena-catalog-tables.png)

## 5. Kiểm tra số lượng bản ghi

| Dataset | Số lượng bản ghi |
|---|---:|
| Raw | 10.100 |
| Baseline | 9.867 |
| Optimized | 9.867 |

Số lượng bản ghi bị loại bỏ sau quá trình ETL là 233.

Hai phiên bản ETL có cùng số lượng bản ghi đầu ra.

Kết quả: **PASS.**

**Minh chứng:** [12-athena-record-count-validation.png](../evidence/tien/12-athena-record-count-validation.png)

## 6. Kiểm tra dữ liệu trùng lặp

Sử dụng COUNT và COUNT DISTINCT để kiểm tra tính duy nhất của trường order_id.

| Dataset | Tổng bản ghi | Mã đơn hàng duy nhất | Trùng lặp |
|---|---:|---:|---:|
| Baseline | 9867 | 9867 | 0 |
| Optimized | 9867 | 9867 | 0 |

Kết quả xác nhận không còn bản ghi trùng lặp theo mã đơn hàng trong hai bảng đầu ra.

Kết quả: **PASS.**

**Minh chứng:** [13-athena-duplicate-validation.png](../evidence/tien/13-athena-duplicate-validation.png)

## 7. Kiểm tra dữ liệu không hợp lệ

Các điều kiện kiểm tra bao gồm:

- Mã đơn hàng bị thiếu hoặc rỗng.
- Tên sản phẩm bị thiếu hoặc rỗng.
- Số lượng bị thiếu, bằng 0 hoặc âm.
- Đơn giá bị thiếu hoặc không hợp lệ.
- Ngày đặt hàng bị thiếu.
- Tổng giá trị đơn hàng bị thiếu hoặc không bằng số lượng nhân đơn giá.

| Dataset | Số bản ghi không hợp lệ |
|---|---:|
| Baseline | 0 |
| Optimized | 0 |

Không phát hiện bản ghi vi phạm các điều kiện chất lượng đã kiểm tra.

Kết quả: **PASS.**

**Minh chứng:** [14-athena-invalid-data-validation.png](../evidence/tien/14-athena-invalid-data-validation.png)

## 8. Kiểm tra tổng doanh thu

Sử dụng SUM(total_amount) để tính tổng giá trị đơn hàng của hai phiên bản ETL.

| Dataset | Số bản ghi | Tổng doanh thu |
|---|---:|---:|
| Baseline | 9867 | 58.537.400.000 |
| Optimized | 9867 | 58.537.400.000 |
| Chênh lệch | 0 | 0 |

Kết quả xác nhận quá trình tối ưu hóa không làm thay đổi tổng giá trị đơn hàng của bộ dữ liệu được kiểm tra.

Kết quả: **PASS.**

**Minh chứng:** [15-athena-total-revenue-validation.png](../evidence/tien/15-athena-total-revenue-validation.png)

## 9. Kiểm tra phân vùng dữ liệu

Thực hiện GROUP BY theo hai cột year và month trên bảng curated_sales.

| Năm | Tháng | Số bản ghi |
|---|---:|---:|
| 2026 | 1 | 885 |
| 2026 | 2 | 824 |
| 2026 | 3 | 895 |
| 2026 | 4 | 868 |
| 2026 | 5 | 895 |
| 2026 | 6 | 853 |
| 2026 | 7 | 942 |
| 2026 | 8 | 907 |
| 2026 | 9 | 909 |
| 2026 | 10 | 965 |
| 2026 | 11 | 893 |
| 2026 | 12 | 31 |
| **Tổng cộng** | **12 tháng** | **9867** |

Kết quả xác nhận dữ liệu Baseline được truy vấn đầy đủ theo 12 nhóm phân vùng tháng của năm 2026.

Việc phân vùng theo năm và tháng hỗ trợ các truy vấn có điều kiện lọc phân vùng, giúp hạn chế lượng dữ liệu cần quét khi sử dụng phù hợp.

Kết quả: **PASS.**

**Minh chứng:** [16-athena-partition-validation.png](../evidence/tien/16-athena-partition-validation.png)

## 10. Kiểm tra tỷ lệ giữ lại dữ liệu

| Chỉ số | Kết quả |
|---|---:|
| Tổng bản ghi đầu vào | 10.100 |
| Tổng bản ghi đầu ra | 9.867 |
| Bản ghi bị loại bỏ | 233 |
| Tỷ lệ giữ lại | 97,69% |
| Tỷ lệ loại bỏ | 2,31% |

Công thức tính:

Retention Rate = (Output Records / Input Records) × 100%.

Removal Rate = (Removed Records / Input Records) × 100%.

Kết quả phù hợp với số liệu kiểm thử chất lượng dữ liệu của các tuần trước.

Kết quả: **PASS.**

**Minh chứng:** [17-athena-retention-validation.png](../evidence/tien/17-athena-retention-validation.png)

## 11. Tổng hợp kết quả kiểm thử

| STT | Nội dung kiểm thử | Kết quả |
|---|---|---|
| 1 | Catalog Tables | PASS |
| 2 | Record Count Validation | PASS |
| 3 | Duplicate Validation | PASS |
| 4 | Invalid Data Validation | PASS |
| 5 | Total Revenue Validation | PASS |
| 6 | Partition Validation | PASS |
| 7 | Retention Rate Validation | PASS |

- Tổng số truy vấn kiểm thử: 7.
- Thành công: 7.
- Thất bại: 0.
- Tỷ lệ thành công: 100%.

Kết quả T03 kết hợp với 43 trường hợp kiểm thử PySpark đã hoàn thành trong T02 cung cấp minh chứng về chất lượng dữ liệu và chức năng ETL ở cả môi trường cục bộ và môi trường AWS.

Kiểm tra tính tương đương chi tiết từng bản ghi và đánh giá hiệu năng được tiếp tục thực hiện trong T04.

## 12. Quản lý chi phí

T03 sử dụng Amazon Athena để truy vấn dữ liệu hiện có trên Amazon S3.

Không khởi chạy thêm AWS Glue Job, Crawler hoặc Workflow trong quá trình thực hiện T03.

Các truy vấn Athena có thể phát sinh chi phí dựa trên lượng dữ liệu được quét. Chi phí thực tế sẽ được tổng hợp trong nhiệm vụ đánh giá chi phí của tuần 4.

## 13. Mã nguồn và quản lý phiên bản

File SQL kiểm thử:

[T03-athena-validation.sql](../sql/T03-athena-validation.sql)

Repository: https://github.com/24110066-hue/AWS-Glue-ETL-Project

Branch: main.

Commit SHA của nhiệm vụ T03 sẽ được bổ sung vào báo cáo tổng hợp và worklog tuần 4 sau khi hoàn tất commit.

## 14. Sử dụng công cụ AI

ChatGPT được sử dụng để hỗ trợ xây dựng các câu truy vấn SQL, hướng dẫn quy trình kiểm thử, đối chiếu kết quả và trình bày báo cáo.

Sinh viên trực tiếp thực hiện các truy vấn trên Amazon Athena trong AWS Academy Learner Lab, kiểm tra kết quả, lưu ảnh minh chứng và cập nhật repository GitHub.

## 15. Kết luận

Nhiệm vụ T03 hoàn thành với 7/7 truy vấn kiểm thử thành công.

Kết quả xác nhận hai phiên bản ETL có cùng 9.867 bản ghi đầu ra, không có bản ghi trùng lặp theo mã đơn hàng, không phát hiện dữ liệu không hợp lệ theo các điều kiện kiểm tra và có cùng tổng doanh thu.

Dữ liệu Baseline có đầy đủ 12 nhóm phân vùng theo tháng và tỷ lệ giữ lại dữ liệu đạt 97,69%.

Kết quả là cơ sở để tiếp tục nhiệm vụ T04 – kiểm chứng tính tương đương dữ liệu và đánh giá hiệu quả tối ưu hóa ETL.