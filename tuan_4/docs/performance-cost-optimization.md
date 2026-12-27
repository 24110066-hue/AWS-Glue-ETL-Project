
# WEEK 4 – V04: OVERALL TESTING AND COST OPTIMIZATION

## 1. Thông tin thực hiện

- Đề tài: ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- Nhóm: Data & Analytics.
- Sinh viên: Nguyễn Hữu Vinh.
- MSSV: 24110066.
- Vai trò: Trưởng nhóm.
- Giảng viên hướng dẫn: Huỳnh Xuân Phụng.
- Ngày thực hiện: 27/12/2026.
- Môi trường: AWS Academy Learner Lab.
- AWS Account ID: 895744494442.
- Region: us-east-1.
- Nhiệm vụ: V04 – Overall Testing and Cost Optimization.

## 2. Mục tiêu

- Kiểm tra tổng thể môi trường AWS sau khi triển khai CloudFormation.
- Kiểm tra chất lượng dữ liệu nguồn và dữ liệu sau ETL.
- Thực thi Glue Job tối ưu trên môi trường AWS thực tế.
- Thu thập Runtime, DPU Seconds và dung lượng đầu ra.
- So sánh hiệu suất giữa Baseline ETL và Optimized ETL.
- Kiểm tra tính tương đương của dữ liệu sau tối ưu.
- Đánh giá chi phí xử lý và ngân sách Learner Lab.
- Lưu mã SQL, kết quả thực thi và ảnh minh chứng trên GitHub.

## 3. Kiểm tra môi trường AWS

Sau khi hoàn thành nhiệm vụ V03, tiến hành kiểm tra lại các tài nguyên phục vụ quá trình kiểm thử tổng thể.

Kết quả:

| Tài nguyên | Kết quả |
|---|---|
| CloudFormation Stack | retail-etl-week4-stack |
| Stack Status | CREATE_COMPLETE |
| Glue Jobs | 2 |
| Glue Crawlers | 2 |
| Glue Database | retail_etl_db |
| Glue Tables | 3 |
| S3 Bucket | aws-glue-etl-24110066-24110061 |

Các Glue Job:

- retail-csv-to-parquet.
- retail-csv-to-parquet-optimized.

Các Glue Crawler:

- retail-raw-crawler.
- retail-curated-crawler.

Các bảng Glue Data Catalog:

- raw_sales.
- curated_sales.
- curated_sales_optimized.

Toàn bộ tài nguyên cần thiết vẫn tồn tại và sẵn sàng phục vụ kiểm thử.

Minh chứng:

- [17 – Overall Testing Environment Check](../evidence/vinh/17-overall-testing-environment-check.png)
- [18 – S3 Data Verification](../evidence/vinh/18-s3-baseline-optimized-data-verification.png)

## 4. Kiểm thử chất lượng dữ liệu bằng Amazon Athena

Sử dụng Amazon Athena Engine v3 để truy vấn dữ liệu từ Glue Data Catalog và Amazon S3.

### 4.1. Kiểm tra số lượng bản ghi

| Dataset | Số bản ghi |
|---|---:|
| Raw CSV | 10100 |
| Baseline Parquet | 9867 |
| Optimized Parquet | 9867 |

Kết quả: PASS.

Minh chứng:

- [19 – Record Count Validation](../evidence/vinh/19-athena-record-count-validation.png)

### 4.2. Kiểm tra bản ghi trùng lặp

Sử dụng COUNT(*) và COUNT(DISTINCT order_id) để kiểm tra số bản ghi trùng lặp theo mã đơn hàng.

| Dataset | Duplicate Rows |
|---|---:|
| Baseline Parquet | 0 |
| Optimized Parquet | 0 |

Kết quả: PASS.

Minh chứng:

- [20 – Duplicate Validation](../evidence/vinh/20-athena-duplicate-validation.png)

### 4.3. Kiểm tra dữ liệu không hợp lệ

Kiểm tra các điều kiện:

- Mã đơn hàng không được NULL.
- Ngày đặt hàng không được NULL.
- Tên sản phẩm không được NULL hoặc rỗng.
- Số lượng phải lớn hơn 0.
- Đơn giá phải lớn hơn 0.
- Tổng tiền phải bằng số lượng nhân đơn giá.

| Dataset | Invalid Rows |
|---|---:|
| Baseline Parquet | 0 |
| Optimized Parquet | 0 |

Kết quả: PASS đối với các điều kiện đã kiểm tra.

Minh chứng:

- [21 – Data Quality Validation](../evidence/vinh/21-athena-data-quality-validation.png)

### 4.4. Kiểm tra phân vùng dữ liệu

Dữ liệu Baseline Parquet được phân vùng theo year và month.

Kết quả truy vấn Athena:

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
| Tổng cộng | | 9867 |

Dữ liệu có đầy đủ 12 nhóm phân vùng theo tháng trong năm 2026.

Kết quả: PASS.

Minh chứng:

- [22 – Partition Validation](../evidence/vinh/22-athena-partition-validation.png)

### 4.5. Kiểm tra tỷ lệ giữ lại dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Raw Rows | 10100 |
| Curated Rows | 9867 |
| Removed Rows | 233 |
| Retention Rate | 97.69% |

Quá trình ETL loại bỏ các bản ghi trùng lặp và không hợp lệ, giữ lại 9867 bản ghi phục vụ phân tích.

Kết quả: PASS.

Minh chứng:

- [23 – Data Retention Validation](../evidence/vinh/23-athena-data-retention-validation.png)

Mã SQL:

- [overall-data-validation.sql](../sql/overall-data-validation.sql)

Lưu ý: Dữ liệu Optimized tại thời điểm kiểm tra ban đầu là dữ liệu đã được tạo từ trước. Tính tương đương được kiểm tra lại sau lần chạy Job tối ưu mới trong V04.

## 5. Thực thi Glue Job tối ưu

### 5.1. Cấu hình Glue Job

| Thông số | Giá trị |
|---|---|
| Job Name | retail-csv-to-parquet-optimized |
| Glue Version | 5.0 |
| Worker Type | G.1X |
| Number of Workers | 2 |
| Max Concurrent Runs | 1 |
| Max Retries | 0 |
| Timeout | 15 minutes |
| Execution Class | STANDARD |
| Script | scripts/glue_etl_optimized.py |

Minh chứng:

- [24 – Optimized Job Configuration](../evidence/vinh/24-optimized-job-configuration.png)

### 5.2. Phương pháp tối ưu

Phiên bản tối ưu sử dụng coalesce(1) trước khi ghi dữ liệu Parquet.

Mục đích:

- Giảm số lượng file Parquet nhỏ.
- Giảm chi phí quản lý nhiều object trên S3.
- Giảm dung lượng lưu trữ đầu ra.
- Hạn chế chi phí đọc nhiều file nhỏ.
- Giữ nguyên logic làm sạch và biến đổi dữ liệu.
- Duy trì phân vùng theo year và month.

Phương pháp phù hợp với bộ dữ liệu nhỏ của đề tài. Với dữ liệu lớn, coalesce(1) có thể làm giảm khả năng xử lý song song và cần được đánh giá lại.

### 5.3. Kết quả thực thi

Glue Job tối ưu được chạy thực tế trên AWS Academy Learner Lab vào ngày 27/12/2026.

| Chỉ tiêu | Kết quả |
|---|---|
| Job Status | SUCCEEDED |
| Runtime | 88 seconds |
| DPU Seconds | 177 |
| Worker Type | G.1X |
| Workers | 2 |
| Glue Version | 5.0 |

Minh chứng:

- [25 – Optimized Job Start Execution](../evidence/vinh/25-optimized-job-start-execution.png)
- [26 – Optimized Job Runtime and DPU](../evidence/vinh/26-optimized-job-runtime-dpu.png)

Kết quả AWS CLI:

- [optimized-job-config.json](../infra/v04/optimized-job-config.json)
- [optimized-job-run.json](../infra/v04/optimized-job-run.json)

## 6. So sánh hiệu suất Baseline và Optimized ETL

Sử dụng kết quả Baseline thực tế từ V03 và kết quả Optimized thực tế từ V04.

Cả hai Job đều sử dụng Glue 5.0, G.1X và 2 Workers.

| Chỉ tiêu | Baseline | Optimized | Mức giảm |
|---|---:|---:|---:|
| Runtime (seconds) | 99 | 88 | 11.11% |
| DPU Seconds | 199 | 177 | 11.06% |
| DPU Hours | 0.055278 | 0.049167 | 11.06% |
| S3 Objects | 96 | 12 | 87.50% |
| Storage (bytes) | 383138 | 136181 | 64.46% |
| Estimated ETL Cost (USD) | 0.024322 | 0.021633 | 11.06% |

Công thức tính tỷ lệ giảm:

Reduction (%) = (Baseline - Optimized) / Baseline * 100

Kết quả:

- Giảm 11 giây thời gian thực thi.
- Giảm 22 DPU Seconds.
- Giảm 84 object đầu ra trên S3.
- Giảm 246957 bytes dung lượng lưu trữ.
- Giảm khoảng 0.002689 USD chi phí ETL ước tính.

Nhận xét:

Phiên bản Optimized đạt kết quả tốt hơn trong lần chạy được kiểm tra. Đặc biệt, số lượng object giảm đáng kể từ 96 xuống 12, góp phần hạn chế vấn đề small files trong Data Lake.

Runtime và DPU cũng giảm. Tuy nhiên, đây là kết quả so sánh hai lần chạy thực tế, chưa đủ để khẳng định mức cải thiện thời gian xử lý luôn ổn định trong mọi lần thực thi.

Minh chứng:

- [Baseline Job Runtime and DPU](../evidence/vinh/14-cloudformation-job-runtime-dpu.png)
- [Optimized Job Runtime and DPU](../evidence/vinh/26-optimized-job-runtime-dpu.png)
- [27 – Parquet Output Comparison](../evidence/vinh/27-parquet-output-performance-comparison.png)

Kết quả export:

- [baseline-parquet-output.txt](../infra/v04/baseline-parquet-output.txt)
- [optimized-parquet-output.txt](../infra/v04/optimized-parquet-output.txt)

## 7. Kiểm tra tính tương đương dữ liệu sau tối ưu

### 7.1. Kiểm tra số bản ghi và tổng doanh thu

| Chỉ tiêu | Baseline | Optimized |
|---|---:|---:|
| Total Rows | 9867 | 9867 |
| Unique Orders | 9867 | 9867 |
| Total Revenue | 58537400000 | 58537400000 |

Kết quả: PASS.

Minh chứng:

- [28 – Post Optimization Validation](../evidence/vinh/28-athena-post-optimization-validation.png)

### 7.2. So sánh toàn bộ dữ liệu

Sử dụng EXCEPT ALL theo hai chiều để kiểm tra sự khác biệt trên 10 cột:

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

| Phép so sánh | Different Rows |
|---|---:|
| Baseline minus Optimized | 0 |
| Optimized minus Baseline | 0 |

Kết quả chứng minh hai tập dữ liệu tương đương trên toàn bộ các cột được kiểm tra, bao gồm số lần xuất hiện của mỗi bản ghi.

Kết quả: PASS.

Minh chứng:

- [29 – Full Data Equivalence](../evidence/vinh/29-athena-full-data-equivalence.png)

### 7.3. Kiểm tra tính tương đương theo phân vùng

Sử dụng FULL OUTER JOIN để so sánh số lượng bản ghi và tổng doanh thu giữa hai bảng theo từng năm và tháng.

| Chỉ tiêu | Kết quả |
|---|---:|
| Total Monthly Partitions | 12 |
| Passed Partitions | 12 |
| Failed Partitions | 0 |

Kết quả: PASS.

Minh chứng:

- [30 – Monthly Data Equivalence](../evidence/vinh/30-athena-monthly-data-equivalence.png)

Mã SQL:

- [optimized-data-equivalence.sql](../sql/optimized-data-equivalence.sql)

## 8. Tổng hợp kết quả kiểm thử

| Test ID | Nội dung | Kết quả |
|---|---|---|
| TEST 01 | Record Count Validation | PASS |
| TEST 02 | Duplicate Validation | PASS |
| TEST 03 | Data Quality Validation | PASS |
| TEST 04 | Monthly Partition Validation | PASS |
| TEST 05 | Data Retention Validation | PASS |
| TEST 06 | Post Optimization Validation | PASS |
| TEST 07 | Full Data Equivalence | PASS |
| TEST 08 | Monthly Data Equivalence | PASS |

Tổng số bài kiểm thử: 8.

- Passed: 8.
- Failed: 0.
- Pass Rate: 100%.

Toàn bộ 8 câu truy vấn SQL đã được thực thi thành công trên Amazon Athena trong AWS Academy Learner Lab.

## 9. Đánh giá chi phí AWS

### 9.1. Ngân sách Learner Lab

Tại thời điểm kiểm tra ngày 27/12/2026:

| Chỉ tiêu | Giá trị |
|---|---:|
| Total Budget | 50 USD |
| Used Budget | 0.60 USD |
| Remaining Budget | 49.40 USD |
| Budget Utilization | 1.20% |

Ngân sách sử dụng vẫn nằm trong giới hạn của AWS Academy Learner Lab.

Số tiền 0.60 USD là ngân sách đã sử dụng của môi trường Learner Lab tại thời điểm kiểm tra, không phải chi phí riêng của V04.

Minh chứng:

- [31 – Learner Lab Budget Verification](../evidence/vinh/31-learner-lab-budget-verification.png)

### 9.2. Kiểm tra AWS Cost Explorer

Tiến hành truy cập AWS Cost Explorer với cấu hình:

- Date Range: 04/12/2026 – 27/12/2026.
- Granularity: Daily.
- Group By: Service.

Kết quả: Access denied.

Tài khoản Learner Lab hiện tại không có quyền truy cập dữ liệu chi phí chi tiết trên Cost Explorer.

Do giới hạn quyền truy cập, không thể xác minh tổng chi phí dự án hoặc phân tích chi phí thực tế theo từng dịch vụ trong lần kiểm tra này.

Không thay đổi IAM hoặc tạo thêm IAM Role để vượt qua giới hạn của môi trường học tập.

Minh chứng:

- [32 – Cost Explorer Access Denied](../evidence/vinh/32-cost-explorer-access-denied.png)

### 9.3. Ước tính chi phí Glue ETL

Sử dụng mức đơn giá tham chiếu 0.44 USD/DPU-hour để ước tính chi phí xử lý.

Công thức:

DPU Hours = DPU Seconds / 3600

Estimated Cost = DPU Hours * 0.44

Baseline ETL:

- DPU Seconds: 199.
- DPU Hours: 199 / 3600 = 0.055278.
- Estimated Cost: 0.024322 USD.

Optimized ETL:

- DPU Seconds: 177.
- DPU Hours: 177 / 3600 = 0.049167.
- Estimated Cost: 0.021633 USD.

Chi phí ETL ước tính giảm khoảng 11.06%.

Các giá trị trên được tính từ DPU Seconds của lần chạy thực tế và đơn giá tham chiếu. Đây không phải số tiền hóa đơn AWS đã được xác nhận.

Chi phí Crawler, S3, Athena và CloudWatch chưa được tổng hợp vào phép tính này.

Tham khảo đơn giá:

- https://aws.amazon.com/glue/pricing/

## 10. Các biện pháp tối ưu chi phí

Các biện pháp được áp dụng và đánh giá trong đề tài:

1. Sử dụng định dạng Parquet thay cho CSV đối với dữ liệu phân tích.
2. Sử dụng Snappy Compression.
3. Phân vùng dữ liệu theo year và month.
4. Giảm số lượng file nhỏ bằng coalesce(1).
5. Sử dụng 2 Workers G.1X phù hợp với quy mô dữ liệu.
6. Giới hạn Max Concurrent Runs bằng 1.
7. Thiết lập Timeout 15 phút.
8. Thiết lập Max Retries bằng 0.
9. Tái sử dụng kết quả Baseline V03 để tránh chạy lại không cần thiết.
10. Theo dõi Runtime và DPU Seconds sau khi thực thi.
11. Kiểm tra ngân sách Learner Lab.
12. Thực hiện cleanup sau khi hoàn thành kiểm thử và thu thập minh chứng.

Việc giảm số lượng object và dung lượng lưu trữ có thể giúp giảm chi phí lưu trữ và truy cập S3. Mức tiết kiệm thực tế phụ thuộc vào khối lượng dữ liệu, số lần truy cập và cấu hình dịch vụ.

Cleanup sẽ được thực hiện trong nhiệm vụ riêng sau khi các thành viên hoàn thành kiểm thử và thu thập minh chứng cần thiết.

## 11. Export kết quả thực tế

Sử dụng AWS CLI để export cấu hình Glue Job, kết quả thực thi, danh sách object S3 và thông tin Glue Data Catalog.

Các file kết quả:

| File | Nội dung |
|---|---|
| optimized-job-config.json | Cấu hình Glue Job tối ưu |
| optimized-job-run.json | Kết quả thực thi Glue Job |
| baseline-parquet-output.txt | Danh sách object Baseline |
| optimized-parquet-output.txt | Danh sách object Optimized |
| glue-catalog-tables.json | Thông tin Glue Data Catalog |

Thư mục lưu trữ:

- [infra/v04](../infra/v04/)
- [SQL Scripts](../sql/)

Minh chứng:

- [33 – Exported Testing Results](../evidence/vinh/33-exported-testing-results.png)

## 12. GitHub và quản lý phiên bản

Repository:

https://github.com/24110066-hue/AWS-Glue-ETL-Project

Branch: main.

Commit Baseline V03:

a1fff502d8132073b6f16548cb5dc68c8b4758fc

Commit V04 sẽ được xác nhận sau khi hoàn thành commit và push, sau đó ghi vào báo cáo tổng hợp tuần 4 và worklog.

Thời gian thực hiện thực tế sẽ được tổng hợp từ nhật ký START, PAUSE, RESUME và END của nhiệm vụ V04.

## 13. Công khai sử dụng AI

ChatGPT được sử dụng để hỗ trợ:

- Xây dựng kế hoạch kiểm thử.
- Soạn lệnh AWS CLI.
- Soạn câu truy vấn SQL Athena.
- Phân tích Runtime và DPU Seconds.
- Tính toán tỷ lệ tối ưu và chi phí ước tính.
- Hỗ trợ trình bày báo cáo.

Sinh viên trực tiếp thực hiện các thao tác trên AWS Academy Learner Lab, chạy Glue Job, truy vấn Athena, thu thập kết quả thực tế, chụp ảnh minh chứng và quản lý mã nguồn bằng GitHub.

Các số liệu thực nghiệm được lấy từ kết quả AWS thực tế. Chi phí ước tính được phân biệt rõ với chi phí hóa đơn.

## 14. Kết luận

Nhiệm vụ V04 đã hoàn thành các nội dung kiểm thử tổng thể, thực thi Glue Job tối ưu, đánh giá hiệu suất và xác minh tính tương đương dữ liệu.

Kết quả đạt được:

- 8/8 bài kiểm thử Athena thành công.
- Glue Job tối ưu thực thi thành công.
- Runtime giảm 11.11% trong lần chạy so sánh.
- DPU Seconds giảm 11.06%.
- Số lượng object giảm 87.50%.
- Dung lượng lưu trữ giảm 64.46%.
- Chi phí ETL ước tính giảm 11.06%.
- Dữ liệu đầu ra giữ nguyên 9867 bản ghi.
- Không có bản ghi khác biệt giữa Baseline và Optimized.
- 12/12 phân vùng theo tháng có kết quả tương đương.
- Ngân sách Learner Lab đã sử dụng 1.20%.

Hạn chế: Cost Explorer bị giới hạn quyền truy cập nên chưa xác minh được chi phí thực tế chi tiết theo từng dịch vụ.

Kết quả cho thấy phương án tối ưu phù hợp với quy mô dữ liệu hiện tại và bảo toàn tính toàn vẹn dữ liệu.

Trạng thái kỹ thuật V04: COMPLETED WITH BILLING ACCESS LIMITATION.
