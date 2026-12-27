# T04 – KIỂM CHỨNG TÍNH TƯƠNG ĐƯƠNG VÀ HIỆU QUẢ TỐI ƯU HÓA ETL

## 1. Thông tin thực hiện

- Đề tài: ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- Nhóm: Data & Analytics.
- Sinh viên: Trần Nguyễn Tân Tiến.
- MSSV: 24110061.
- Giảng viên hướng dẫn: Huỳnh Xuân Phụng.
- Tuần thực hiện: Tuần 4.
- Ngày thực hiện: 28/12/2026.
- Nhiệm vụ: T04 – Optimization Validation.
- Trạng thái: Hoàn thành.

## 2. Mục tiêu

Kiểm chứng kết quả tối ưu hóa ETL do thành viên Nguyễn Hữu Vinh triển khai trong nhiệm vụ V04.

Đánh giá hiệu quả tối ưu hóa dựa trên các chỉ số Execution Time, DPU Seconds, số lượng file Parquet, dung lượng lưu trữ và chi phí Glue ETL ước tính.

Đồng thời, thực hiện kiểm tra tính tương đương toàn bộ dữ liệu và dữ liệu theo từng tháng nhằm đảm bảo quá trình tối ưu hóa không làm thay đổi kết quả xử lý nghiệp vụ.

## 3. Môi trường thực hiện

| Thành phần | Thông tin |
|---|---|
| AWS Account ID | 895744494442 |
| Region | us-east-1 |
| Môi trường | AWS Academy Learner Lab |
| Database | retail_etl_db |
| S3 Bucket | aws-glue-etl-24110066-24110061 |
| Baseline Job | retail-csv-to-parquet |
| Optimized Job | retail-csv-to-parquet-optimized |
| Baseline Table | curated_sales |
| Optimized Table | curated_sales_optimized |

Các dịch vụ được sử dụng để kiểm chứng bao gồm AWS Glue, Amazon S3, Amazon Athena và AWS CloudShell.

## 4. Kiểm tra cấu hình Glue Job

Thực hiện kiểm tra cấu hình của hai Glue Job thông qua AWS CLI.

| Cấu hình | Baseline | Optimized |
|---|---|---|
| Glue Version | 5.0 | 5.0 |
| Worker Type | G.1X | G.1X |
| Number of Workers | 2 | 2 |
| Max Concurrent Runs | 1 | 1 |
| Timeout | 15 phút | 15 phút |

Hai phiên bản sử dụng cùng cấu hình tài nguyên xử lý, tạo cơ sở để đối chiếu kết quả thực thi.

Kết quả: **PASS.**

**Minh chứng:** [18-optimization-job-configuration.png](../evidence/tien/18-optimization-job-configuration.png)

## 5. Kiểm chứng Runtime và DPU Seconds

Kiểm tra lịch sử thực thi của hai Glue Job và đối chiếu với kết quả triển khai ngày 27/12/2026 trong nhiệm vụ V04.

| Chỉ số | Baseline | Optimized | Mức giảm |
|---|---:|---:|---:|
| Job Run State | SUCCEEDED | SUCCEEDED | — |
| Execution Time | 99 giây | 88 giây | 11,11% |
| DPU Seconds | 199 | 177 | 11,06% |
| Number of Workers | 2 | 2 | 0% |

Thời gian thực thi giảm 11 giây và lượng tài nguyên sử dụng giảm 22 DPU Seconds.

Kết quả cho thấy phiên bản Optimized có hiệu quả tốt hơn trong hai lần thực thi được lựa chọn để so sánh.

Không kết luận rằng Optimized luôn nhanh hơn trong mọi lần chạy hoặc trên mọi kích thước dữ liệu.

Kết quả: **PASS.**

**Minh chứng:** [19-optimization-runtime-dpu-validation.png](../evidence/tien/19-optimization-runtime-dpu-validation.png)

## 6. Kiểm chứng số lượng file Parquet và dung lượng lưu trữ

Sử dụng AWS CLI để liệt kê các đối tượng có phần mở rộng .parquet trong hai vùng dữ liệu trên Amazon S3.

Đường dẫn Baseline:

`s3://aws-glue-etl-24110066-24110061/curated/sales/`

Đường dẫn Optimized:

`s3://aws-glue-etl-24110066-24110061/experimental/curated/sales/`

| Chỉ số | Baseline | Optimized | Mức giảm |
|---|---:|---:|---:|
| Số file Parquet | 96 | 12 | 87,50% |
| Dung lượng | 383.138 bytes | 136.181 bytes | 64,46% |
| Số file giảm | — | 84 | — |
| Dung lượng giảm | — | 246.957 bytes | — |

Phiên bản Optimized giảm đáng kể số lượng file nhỏ trên Amazon S3.

Việc giảm số lượng file giúp hạn chế chi phí quản lý và đọc nhiều file nhỏ. Mức cải thiện truy vấn Athena thực tế còn phụ thuộc vào điều kiện truy vấn, cấu trúc dữ liệu và lượng dữ liệu được quét.

Kết quả: **PASS.**

**Minh chứng:** [20-optimization-parquet-output-validation.png](../evidence/tien/20-optimization-parquet-output-validation.png)

## 7. Kiểm tra tính tương đương toàn bộ dữ liệu

Sử dụng toán tử EXCEPT ALL trong Amazon Athena để so sánh dữ liệu theo hai chiều giữa bảng Baseline và Optimized.

Các cột được kiểm tra:

- order_id
- order_date
- product
- category
- quantity
- unit_price
- city
- total_amount
- year
- month

| Phép so sánh | Số bản ghi khác biệt |
|---|---:|
| Baseline EXCEPT ALL Optimized | 0 |
| Optimized EXCEPT ALL Baseline | 0 |

Kết quả xác nhận hai bảng có cùng dữ liệu trên toàn bộ 10 cột được kiểm tra, bao gồm số lần xuất hiện của từng bản ghi.

Quá trình tối ưu hóa không làm mất hoặc thay đổi dữ liệu trong bộ dữ liệu được kiểm chứng.

Kết quả: **PASS.**

**Minh chứng:** [21-optimization-full-data-equivalence.png](../evidence/tien/21-optimization-full-data-equivalence.png)

## 8. Kiểm tra tính tương đương theo từng tháng

Sử dụng GROUP BY và FULL OUTER JOIN để đối chiếu số lượng bản ghi và tổng doanh thu của từng nhóm phân vùng theo năm và tháng.

| Tháng | Baseline | Optimized | Tổng doanh thu mỗi phiên bản | Kết quả |
|---|---:|---:|---:|---|
| 01 | 885 | 885 | 5.004.550.000 | PASS |
| 02 | 824 | 824 | 5.074.600.000 | PASS |
| 03 | 895 | 895 | 5.099.950.000 | PASS |
| 04 | 868 | 868 | 4.889.450.000 | PASS |
| 05 | 895 | 895 | 5.330.950.000 | PASS |
| 06 | 853 | 853 | 5.073.150.000 | PASS |
| 07 | 942 | 942 | 5.716.450.000 | PASS |
| 08 | 907 | 907 | 5.258.550.000 | PASS |
| 09 | 909 | 909 | 5.396.150.000 | PASS |
| 10 | 965 | 965 | 5.927.700.000 | PASS |
| 11 | 893 | 893 | 5.598.850.000 | PASS |
| 12 | 31 | 31 | 167.050.000 | PASS |
| **Tổng** | **9867** | **9867** | **58.537.400.000** | **12/12 PASS** |

Cả 12 nhóm phân vùng đều có số lượng bản ghi và tổng doanh thu tương đương.

Kết quả: **PASS.**

**Minh chứng:** [22-optimization-monthly-data-equivalence.png](../evidence/tien/22-optimization-monthly-data-equivalence.png)

## 9. Kiểm chứng mã nguồn tối ưu hóa

Thực hiện so sánh trực tiếp hai file mã nguồn:

- `tuan_2/scripts/glue_etl.py`
- `tuan_3/scripts/glue_etl_optimized.py`

Lệnh kiểm tra:

```powershell
git diff --no-index -- tuan_2/scripts/glue_etl.py tuan_3/scripts/glue_etl_optimized.py
```

Thời điểm thực hiện: 28/12/2026 00:17:29 UTC+7.

Kết quả so sánh xác nhận chỉ có một dòng mã nguồn thay đổi trong giai đoạn Load.

Baseline:

```python
(
    result.write
    .mode("overwrite")
    .option("compression", "snappy")
    .partitionBy("year", "month")
)
```

Optimized:

```python
(
    result.coalesce(1).write
    .mode("overwrite")
    .option("compression", "snappy")
    .partitionBy("year", "month")
)
```

Các đoạn mã trên minh họa phần khác biệt trong chuỗi thao tác ghi dữ liệu.

Hàm coalesce(1) giảm số partition của Spark DataFrame xuống một partition trước khi ghi dữ liệu.

Khi kết hợp với partitionBy("year", "month"), dữ liệu vẫn được tổ chức theo các thư mục phân vùng năm và tháng.

Phương pháp tối ưu hóa không thay đổi:

- Logic đọc dữ liệu nguồn.
- Logic làm sạch dữ liệu.
- Logic loại bỏ bản ghi trùng lặp.
- Logic tính tổng giá trị đơn hàng.
- Phương thức ghi overwrite.
- Thuật toán nén Snappy.
- Cấu trúc phân vùng year và month.

Kết quả: **PASS.**

**Minh chứng:** [23-optimization-source-code-comparison.png](../evidence/tien/23-optimization-source-code-comparison.png)

## 10. Đánh giá hiệu quả tối ưu hóa

Công thức tính tỷ lệ cải thiện:

Reduction (%) = (Baseline - Optimized) / Baseline × 100%.

| Chỉ số | Baseline | Optimized | Tỷ lệ giảm |
|---|---:|---:|---:|
| Execution Time | 99 | 88 | 11,11% |
| DPU Seconds | 199 | 177 | 11,06% |
| Parquet Files | 96 | 12 | 87,50% |
| Storage Bytes | 383138 | 136181 | 64,46% |

Kết quả nổi bật nhất là giảm 87,50% số lượng file Parquet và giảm 64,46% dung lượng lưu trữ.

Đây là kết quả phù hợp với mục tiêu hạn chế vấn đề Small Files trong quá trình lưu trữ dữ liệu phục vụ phân tích.

## 11. Ước tính chi phí Glue ETL

Sử dụng đơn giá giả định 0,44 USD/DPU-hour để tính toán chi phí của hai lần thực thi được kiểm chứng.

Công thức:

DPU-hours = DPU Seconds / 3600.

Estimated Cost = DPU-hours × 0,44 USD.

| Chỉ số | Baseline | Optimized |
|---|---:|---:|
| DPU Seconds | 199 | 177 |
| DPU-hours | 0,05527778 | 0,04916667 |
| Chi phí ước tính | 0,02432222 USD | 0,02163333 USD |

- Chi phí tiết kiệm ước tính: 0,00268889 USD.
- Tỷ lệ giảm chi phí Glue ETL ước tính: 11,06%.

Các giá trị trên là chi phí ước tính của hai lần thực thi Glue Job, không phải hóa đơn AWS thực tế.

Chi phí Crawler, Amazon S3, Amazon Athena, CloudWatch và các dịch vụ liên quan chưa được tính trong phép so sánh này.

**Minh chứng:** [24-optimization-performance-cost-summary.png](../evidence/tien/24-optimization-performance-cost-summary.png)

## 12. Hạn chế và hướng cải tiến

Phương pháp coalesce(1) phù hợp với bộ dữ liệu nhỏ của đề tài và giúp giảm số lượng file đầu ra.

Tuy nhiên, khi xử lý dữ liệu lớn, việc giảm xuống một partition có thể gây mất khả năng xử lý song song và tạo điểm nghẽn tại giai đoạn ghi dữ liệu.

Các hướng cải tiến trong tương lai:

- Điều chỉnh số partition theo kích thước dữ liệu.
- Sử dụng repartition khi cần phân phối lại dữ liệu.
- Xây dựng quy trình compaction cho các file Parquet nhỏ.
- Đánh giá hiệu năng qua nhiều lần chạy.
- Kiểm tra lượng dữ liệu Athena quét khi sử dụng điều kiện lọc phân vùng.
- Lựa chọn kích thước file phù hợp với khối lượng dữ liệu thực tế.

## 13. Tổng hợp kết quả kiểm chứng

| STT | Nội dung kiểm chứng | Kết quả |
|---|---|---|
| 1 | Cấu hình Glue Job | PASS |
| 2 | Runtime và DPU Seconds | PASS |
| 3 | Số lượng file và dung lượng Parquet | PASS |
| 4 | Tính tương đương toàn bộ dữ liệu | PASS |
| 5 | Tính tương đương theo từng tháng | PASS |
| 6 | So sánh mã nguồn ETL | PASS |
| 7 | Tính toán hiệu quả và chi phí ước tính | PASS |

Tổng cộng: 7/7 hạng mục kiểm chứng thành công.

Trong quá trình thực hiện T04, sinh viên sử dụng lịch sử Glue Job và dữ liệu đầu ra đã có từ nhiệm vụ V04, không khởi chạy thêm Glue Job nhằm hạn chế chi phí phát sinh không cần thiết.

## 14. Quản lý mã nguồn và minh chứng

Repository: https://github.com/24110066-hue/AWS-Glue-ETL-Project

Branch: main.

File SQL kiểm chứng:

[T04-optimized-validation.sql](../sql/T04-optimized-validation.sql)

Báo cáo triển khai tối ưu hóa của thành viên Nguyễn Hữu Vinh:

[performance-cost-optimization.md](performance-cost-optimization.md)

Commit SHA triển khai V04:

`efdbb09ac170997302d015cec2b789db9c4f8aac`

Commit SHA nhiệm vụ T04 sẽ được ghi nhận trong báo cáo tổng hợp và worklog tuần 4 sau khi hoàn tất commit.

## 15. Sử dụng công cụ AI

ChatGPT được sử dụng để hỗ trợ xây dựng câu truy vấn Athena, hướng dẫn kiểm chứng tài nguyên AWS, giải thích phương pháp coalesce(1), tính toán tỷ lệ cải thiện và trình bày báo cáo.

Sinh viên trực tiếp thực hiện các lệnh AWS CLI, truy vấn Athena, so sánh mã nguồn, kiểm tra kết quả, lưu minh chứng và cập nhật repository GitHub.

## 16. Kết luận

Nhiệm vụ T04 đã hoàn thành với 7/7 hạng mục kiểm chứng thành công.

Phiên bản Optimized ETL đạt được các kết quả:

- Giảm 11,11% thời gian thực thi trong hai lần chạy được so sánh.
- Giảm 11,06% DPU Seconds.
- Giảm 87,50% số lượng file Parquet.
- Giảm 64,46% dung lượng lưu trữ.
- Giảm 11,06% chi phí Glue ETL ước tính.
- Giữ nguyên 9.867 bản ghi đầu ra.
- Không phát hiện khác biệt dữ liệu khi so sánh hai chiều.
- Đảm bảo tính tương đương của 12 nhóm phân vùng theo tháng.

Kết quả xác nhận phương pháp tối ưu hóa đáp ứng mục tiêu của đề tài đối với bộ dữ liệu thực nghiệm, đồng thời duy trì tính chính xác và toàn vẹn của dữ liệu.

Tiếp tục nhiệm vụ T05 – kiểm chứng Workflow, Trigger và CloudFormation.