# T02 – KIỂM THỬ TỔNG THỂ PYSPARK ETL

## 1. Thông tin thực hiện

- Đề tài: ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- Sinh viên: Trần Nguyễn Tân Tiến.
- MSSV: 24110061.
- Tuần thực hiện: Tuần 4.
- Ngày thực hiện: 27/12/2026.
- Nhiệm vụ: T02 – PySpark ETL Testing.
- Trạng thái: Hoàn thành.

## 2. Mục tiêu

Thực hiện kiểm thử tổng thể chất lượng dữ liệu nguồn, chức năng xử lý dữ liệu của Baseline ETL và Optimized ETL. Đồng thời, kiểm tra tính tương đương giữa hai phiên bản nhằm đảm bảo quá trình tối ưu hóa không làm thay đổi tính chính xác và toàn vẹn của dữ liệu đầu ra.

## 3. Môi trường kiểm thử

| Thành phần | Phiên bản / Thông tin |
|---|---|
| Hệ điều hành | Windows |
| Python | 3.11.9 |
| Java | Eclipse Temurin 17.0.21.1 |
| PySpark | 3.5.4 |
| Pytest | 9.2.0 |
| Virtual Environment | .venv-week2 |
| Dữ liệu nguồn | sales.csv |
| Dung lượng dữ liệu nguồn | 545.887 bytes |
| Thời điểm kiểm tra môi trường | 27/12/2026 23:30:07 UTC+7 |

Kết quả: Môi trường kiểm thử đã được chuẩn bị đầy đủ.

**Minh chứng:** [04-pyspark-test-environment.png](../evidence/tien/04-pyspark-test-environment.png)

## 4. Kiểm thử chất lượng dữ liệu nguồn

File kiểm thử: `tuan_2/tests/test_source_quality.py`.

Thực hiện kiểm tra chất lượng dữ liệu CSV trước khi đưa vào quy trình ETL, bao gồm các vấn đề về dữ liệu thiếu, dữ liệu trùng lặp và dữ liệu không hợp lệ.

Kết quả: **9/9 test PASS.**

Minh chứng:

- [Ảnh kiểm thử Source Quality](../evidence/tien/05-source-quality-testing.png)
- [Kết quả kiểm thử Source Quality](../results/tien/T02-source-quality.txt)

## 5. Kiểm thử Baseline ETL

File kiểm thử: `tuan_2/tests/test_glue_etl.py`.

| STT | Nội dung kiểm thử | Kết quả |
|---|---|---|
| 1 | Xử lý tên sản phẩm bị thiếu | PASS |
| 2 | Xử lý số lượng âm | PASS |
| 3 | Xử lý đơn giá bị thiếu | PASS |
| 4 | Chuẩn hóa khoảng trắng của thành phố | PASS |
| 5 | Xử lý dữ liệu trùng lặp | PASS |
| 6 | Giữ lại dữ liệu hợp lệ | PASS |
| 7 | Tính tổng giá trị đơn hàng | PASS |
| 8 | Kiểm tra cột phân vùng | PASS |
| 9 | Kiểm tra kiểu dữ liệu | PASS |
| 10 | Kiểm tra chỉ số chất lượng dữ liệu | PASS |
| 11 | Xử lý kiểu dữ liệu không hợp lệ và xung đột | PASS |

Kết quả: **11/11 test PASS.**

Thời gian kiểm thử thành công: 14,26 giây.

Minh chứng:

- [Ảnh kiểm thử Baseline ETL](../evidence/tien/06-baseline-etl-testing.png)
- [Kết quả kiểm thử Baseline ETL](../results/tien/T02-baseline-etl.txt)

## 6. Kiểm thử Optimized ETL

File kiểm thử: `tuan_3/tests/test_glue_etl_optimized.py`.

Thực hiện lại 11 trường hợp kiểm thử tương ứng với Baseline ETL trên phiên bản đã tối ưu hóa.

Các chức năng làm sạch dữ liệu, loại bỏ bản ghi trùng lặp, chuẩn hóa dữ liệu, tính toán tổng giá trị đơn hàng, phân vùng và kiểm tra chất lượng đều vượt qua bộ kiểm thử.

Kết quả: **11/11 test PASS.**

Thời gian kiểm thử: 14,44 giây.

Minh chứng:

- [Ảnh kiểm thử Optimized ETL](../evidence/tien/07-optimized-etl-testing.png)
- [Kết quả kiểm thử Optimized ETL](../results/tien/T02-optimized-etl.txt)

## 7. Kiểm thử tính tương đương giữa hai phiên bản ETL

File kiểm thử: `tuan_3/tests/test_etl_equivalence.py`.

| STT | Nội dung kiểm thử | Kết quả |
|---|---|---|
| 1 | Số lượng bản ghi đầu vào | PASS |
| 2 | Số lượng bản ghi đầu ra | PASS |
| 3 | Chỉ số chất lượng dữ liệu | PASS |
| 4 | Số lượng bản ghi trùng lặp bị loại bỏ | PASS |
| 5 | Số lượng bản ghi không hợp lệ bị loại bỏ | PASS |
| 6 | Chuẩn hóa các trường dữ liệu | PASS |
| 7 | Tính duy nhất của mã đơn hàng | PASS |
| 8 | Tổng giá trị đơn hàng | PASS |
| 9 | Phân vùng dữ liệu | PASS |
| 10 | Tính tương đương của schema | PASS |
| 11 | Tính tương đương toàn bộ dữ liệu kiểm thử | PASS |
| 12 | Tỷ lệ giữ lại dữ liệu | PASS |

Kết quả: **12/12 test PASS.**

Thời gian kiểm thử: 11,49 giây.

Kết quả cho thấy hai phiên bản ETL đảm bảo tính tương đương trong phạm vi dữ liệu và các trường hợp đã kiểm thử.

Minh chứng:

- [Ảnh kiểm thử ETL Equivalence](../evidence/tien/08-etl-equivalence-testing.png)
- [Kết quả kiểm thử ETL Equivalence](../results/tien/T02-etl-equivalence.txt)

## 8. Sự cố phát sinh và phương án khắc phục

Trong lần chạy Baseline ETL đầu tiên, hệ thống gặp lỗi:

- Python worker failed to connect back.
- java.net.SocketTimeoutException: Accept timed out.

Kết quả lần chạy đầu tiên ghi nhận 11 lỗi tại giai đoạn thiết lập kiểm thử.

Tiến hành cấu hình lại các biến môi trường trong PowerShell:

```powershell
$env:PYSPARK_PYTHON = (Get-Command python).Source
$env:PYSPARK_DRIVER_PYTHON = $env:PYSPARK_PYTHON
$env:SPARK_LOCAL_IP = "127.0.0.1"
$env:SPARK_LOCAL_HOSTNAME = "localhost"
```

Sau khi cấu hình, thực hiện kiểm tra kết nối giữa Spark và Python Worker. Kết quả nhận được:

```text
Worker test: [2, 4, 6]
```

Tiếp tục chạy lại Baseline ETL và các bộ kiểm thử còn lại. Tất cả đều thành công mà không cần thay đổi mã nguồn ETL.

Các cảnh báo liên quan đến winutils.exe và thư viện native Hadoop không ngăn cản quá trình kiểm thử trong lần chạy này.

## 9. Tổng hợp kết quả kiểm thử

| Bộ kiểm thử | Tổng số test | PASS | FAIL/ERROR |
|---|---:|---:|---:|
| Source Quality | 9 | 9 | 0 |
| Baseline ETL | 11 | 11 | 0 |
| Optimized ETL | 11 | 11 | 0 |
| ETL Equivalence | 12 | 12 | 0 |
| **Tổng cộng** | **43** | **43** | **0** |

Tỷ lệ thành công sau khi khắc phục sự cố: **100%.**

**Minh chứng:** [09-pyspark-testing-summary.png](../evidence/tien/09-pyspark-testing-summary.png)

Lưu ý: Thời gian thực thi pytest trên máy cá nhân không được sử dụng để kết luận hiệu năng thực tế của AWS Glue Job. Hiệu năng trên AWS được đánh giá riêng thông qua Execution Time, DPU Seconds và kết quả đầu ra trên Amazon S3.

## 10. Chi phí thực hiện

Các bộ kiểm thử T02 được thực hiện trên máy tính cá nhân bằng Python, Java và PySpark.

Không khởi chạy thêm AWS Glue Job hoặc Crawler để thực hiện các bộ kiểm thử T02. Do đó, bản thân quá trình kiểm thử cục bộ không phát sinh chi phí sử dụng AWS Glue.

## 11. Quản lý mã nguồn và minh chứng

Repository: https://github.com/24110066-hue/AWS-Glue-ETL-Project

Branch: main.

Các tài liệu và minh chứng được lưu trong:

- `tuan_4/docs/`
- `tuan_4/evidence/tien/`
- `tuan_4/results/tien/`

Commit SHA của nhiệm vụ T02 sẽ được ghi nhận trong báo cáo tổng hợp và worklog tuần 4 sau khi hoàn tất commit.

## 12. Sử dụng công cụ AI

ChatGPT được sử dụng để hỗ trợ xây dựng quy trình kiểm thử, phân tích thông báo lỗi, hướng dẫn cấu hình môi trường PySpark và trình bày báo cáo.

Sinh viên trực tiếp thực hiện các lệnh kiểm thử, kiểm tra kết quả, lưu minh chứng và cập nhật repository GitHub.

## 13. Kết luận

Nhiệm vụ T02 đã hoàn thành với 43/43 trường hợp kiểm thử thành công sau khi khắc phục lỗi môi trường.

Kết quả kiểm thử xác nhận các chức năng xử lý dữ liệu của Baseline ETL và Optimized ETL hoạt động đúng trong phạm vi bộ kiểm thử. Hai phiên bản đảm bảo tính tương đương về dữ liệu đầu ra và các chỉ số chất lượng được kiểm tra.

Đây là cơ sở để tiếp tục nhiệm vụ T03 – kiểm tra chất lượng dữ liệu thực tế trên Amazon Athena.