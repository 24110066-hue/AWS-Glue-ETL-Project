# BÁO CÁO KIỂM THỬ TUẦN 2

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – CLCO332779 – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng | **Nhóm:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab, `us-east-1`

## 1. Sinh viên và môi trường

- Trần Nguyễn Tân Tiến – 24110061, Data Quality & Testing.
- Python 3.11.9, Java JDK 17, PySpark 3.5.4, Windows.
- Athena trên môi trường AWS của trưởng nhóm Vinh, `us-east-1`.

## 2. Kiểm thử CSV nguồn

Chạy `py -3.11 tuan_2/tests/test_source_quality.py`. Bộ kiểm thử độc lập dùng thư viện Python tiêu chuẩn. Kết quả ảnh terminal: **9/9 test ok, 0.051 giây**.

| Nội dung | Kỳ vọng | Thực tế | Trạng thái |
|---|---:|---:|---|
| Tổng bản ghi | 10100 | 10100 | PASS |
| Bản sao bị loại | 100 | 100 | PASS |
| Sau loại trùng | 10000 | 10000 | PASS |
| Thiếu product | 100 | 100 | PASS |
| Quantity âm | 66 | 66 | PASS |
| Thiếu unit_price | 50 | 50 | PASS |
| Trimmed fields | 40 | 40 | PASS |
| ID xung đột bị loại | 0 | 0 | PASS |
| Invalid rows | 133 | 133 | PASS |
| Valid rows | 9867 | 9867 | PASS |
| ID hợp lệ duy nhất | 9867 | 9867 | PASS |
| Tổng dòng bị loại | 233 | 233 | PASS |
| Retention rate | 97.69% | 97.69% | PASS |

Bảng trên là các giá trị được kiểm tra, không phải 13 test case riêng.

- [Mã test](../tests/test_source_quality.py) · [Minh chứng](../evidence/10-source-tests.png)

## 3. Kiểm thử PySpark

| Test case | Nội dung | Kết quả |
|---|---|---|
| TC01 | Thiếu product | PASS |
| TC02 | Quantity âm | PASS |
| TC03 | Thiếu unit_price | PASS |
| TC04 | Trim city | PASS |
| TC05 | Loại trùng | PASS |
| TC06 | Giữ dòng hợp lệ | PASS |
| TC07 | Tính total_amount | PASS |
| TC08 | Tạo year/month | PASS |
| TC09 | Kiểu dữ liệu | PASS |
| TC10 | Quality metrics | PASS |
| TC11 | Ngày sai, kiểu sai và ID xung đột | PASS |

Lần chạy đã cung cấp: 11/11 PASS, 0 thất bại, 14.028 giây. Hàm `clean_sales()` được kiểm tra bằng dữ liệu nhỏ có cả lỗi và dòng hợp lệ. Các cảnh báo winutils/native Hadoop và ResourceWarning socket trên Windows không làm test thất bại; không khẳng định môi trường hoàn toàn không có cảnh báo.

- [Mã test](../tests/test_glue_etl.py) · [Minh chứng](../evidence/15-pyspark-tests.png)

## 4. Kiểm thử Athena

| Nội dung | Kỳ vọng | Thực tế | Trạng thái |
|---|---:|---:|---|
| Raw rows | 10100 | 10100 | PASS |
| Curated rows | 9867 | 9867 | PASS |
| Removed rows | 233 | 233 | PASS |
| Retention rate | 97.69% | 97.69% | PASS |
| Unique orders | 9867 | 9867 | PASS |
| Duplicates còn lại | 0 | 0 | PASS |
| Missing product | 0 | 0 | PASS |
| Invalid quantity | 0 | 0 | PASS |
| Invalid price | 0 | 0 | PASS |
| Invalid city | 0 | 0 | PASS |
| Invalid total amount | 0 | 0 | PASS |
| Other invalid fields | 0 | 0 | PASS |
| Number of partitions | 12 | 12 | PASS |
| Invalid partitions | 0 | 0 | PASS |

Chi tiết số bản ghi theo partition (từ CSV Athena):

| Năm | Tháng | Số bản ghi |
|---:|---:|---:|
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
| | **Tổng** | **9867** |

Đã lưu truy vấn nghiệp vụ theo nhóm sản phẩm và theo tháng. Dữ liệu tháng 12 ít do phạm vi ngày của generator; không phải lỗi partition.

## 5. Minh chứng

- [SQL kiểm thử](../sql/quality_checks.sql)
- [Test CSV](../evidence/10-source-tests.png)
- [Test PySpark](../evidence/15-pyspark-tests.png)
- [Đếm và so sánh dữ liệu](../evidence/08-athena-quality.png)
- [12 partition](../evidence/09-athena-partitions.png)
- [Partition validation](../evidence/09-athena-partitions-02.png)
- [Kiểm tra ID trùng](../evidence/17-athena-duplicates.png)
- [Kiểm tra trường lỗi](../evidence/18-athena-invalid-records.png)
- [Đối chiếu 7 metrics](../evidence/16-data-quality-metrics.png)
- [Doanh thu theo category](../evidence/08b-athena-business-query.png)
- [Doanh thu theo tháng](../evidence/08b-athena-business-query-02.png)
- [08-athena-quality.csv](../evidence/08-athena-quality.csv)
- [09-athena-partitions.csv](../evidence/09-athena-partitions.csv)
- [09-athena-partitions-02.csv](../evidence/09-athena-partitions-02.csv)
- [17-athena-duplicates.csv](../evidence/17-athena-duplicates.csv)
- [18-athena-invalid-records.csv](../evidence/18-athena-invalid-records.csv)
- [08b-athena-business-query.csv](../evidence/08b-athena-business-query.csv)
- [08b-athena-business-query-02.csv](../evidence/08b-athena-business-query-02.csv)

## 6. Tổng hợp

| Bộ kiểm thử / đối chiếu | Kết quả |
|---|---|
| CSV nguồn | 9/9 PASS |
| PySpark | 11/11 PASS |
| Đối chiếu nguồn – CloudWatch | 7/7 PASS |
| Athena | Các chỉ số ở mục 4 đều PASS |
| Partition | 12/12, tổng 9867 dòng |
| Lỗi tồn tại | Không có test thất bại đã ghi nhận; còn cảnh báo môi trường và hạn chế metadata ảnh |

Một số ảnh Athena không thể hiện đủ Account ID, Region hoặc thời gian. Bối cảnh kiểm thử được ghi trong báo cáo và đối chiếu với minh chứng AWS/CSV đã lưu; không khẳng định ảnh có metadata không hiển thị. Không cần chạy lại pipeline chỉ để bổ sung hình thức, trừ khi giảng viên yêu cầu.

## 7. Khai báo AI

ChatGPT hỗ trợ đề xuất mã nguồn, test, SQL, lệnh CLI, xử lý lỗi và biên tập tài liệu. Thành viên trực tiếp thực thi, đối chiếu kết quả, lưu minh chứng, rà soát nội dung và chịu trách nhiệm giải thích. Giờ thực tế do từng thành viên xác nhận.

## 8. Kết luận

Bộ kiểm thử độc lập và SQL Athena xác nhận kết quả xử lý CSV → Parquet trên bộ dữ liệu đã thiết kế. Hai commit của Tiến: [1ff1241](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/1ff1241) và [cfe4f05](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/cfe4f05). Các kết quả đã được sao lưu trước cleanup; không cần giữ tài nguyên AWS đang chạy để đọc báo cáo.
