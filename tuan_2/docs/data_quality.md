# BÁO CÁO DATA QUALITY – TUẦN 2

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – CLCO332779 – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng | **Nhóm:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab, `us-east-1`

## 1. Thông tin sinh viên

- Sinh viên: Trần Nguyễn Tân Tiến – 24110061.
- Vai trò: Data Quality & Testing.

## 2. Mục tiêu

Kiểm chứng thiết kế dữ liệu và generator tuần 1 bằng bộ kiểm thử CSV độc lập; đánh giá năm nhóm lỗi, PySpark, Parquet và Athena. Không thay đổi dữ liệu nguồn đã dùng trong lần chạy AWS.

## 3. Môi trường

Python 3.11.9, Java JDK 17, PySpark 3.5.4 trên Windows. Kiểm thử Athena thực hiện chung trên Lab của trưởng nhóm Vinh (`us-east-1`), vì tài khoản Learner Lab của hai thành viên khác nhau. Database `retail_etl_db`, bảng `raw_sales` và `curated_sales`.

## 4. Kết quả đối chiếu

| Chỉ số | CloudWatch | Test nguồn | Athena |
|---|---:|---:|---:|
| Input rows | 10100 | 10100 | 10100 |
| Duplicates removed | 100 | 100 | N/A |
| Invalid rows removed | 133 | 133 | N/A |
| Trimmed fields | 40 | 40 | N/A |
| Output rows | 9867 | 9867 | 9867 |
| Removed rows | 233 | 233 | 233 |
| Retention rate | 97.69% | 97.69% | 97.69% |

N/A: không đo trực tiếp bằng các truy vấn Athena đã lưu; không có nghĩa là bằng 0. Bảy chỉ số test nguồn khớp CloudWatch. Athena xác nhận số dòng đầu vào/đầu ra, tổng số dòng bị loại và tỷ lệ giữ lại.

Dữ liệu nguồn sau loại trùng có 100 dòng thiếu product, 66 dòng quantity âm, 50 dòng thiếu unit_price. Các lỗi có thể chồng lấp: 133 là số dòng không hợp lệ duy nhất bị loại, không phải tổng 216 lượt lỗi. Số ID xung đột bị loại bằng 0.

## 5. Ba chỉ số Quality

1. **Số bản ghi bị loại:** 233 = 100 bản sao + 133 bản ghi không hợp lệ sau loại trùng. Không có dòng xung đột ID trong bộ dữ liệu này.
2. **Số trường được chuẩn hóa khoảng trắng:** 40 trường, đếm trước khi loại trùng và lọc lỗi; không đồng nghĩa tất cả 40 dòng được giữ lại.
3. **Tỷ lệ giữ lại:** 9867 / 10100 × 100 = 97.69% (làm tròn hai chữ số).

Kiểm thử Athena xác nhận 9867 ID duy nhất; 0 bản ghi trùng còn lại; sáu chỉ số trường lỗi đều bằng 0; 0 dòng sai partition. Tổng 12 nhóm tháng bằng 9867.

## 6. Minh chứng và mã nguồn

- [Thiết kế dữ liệu tuần 1](../../tuan_1/docs/thiet_ke_du_lieu.md) · [Generator](../../tuan_1/scripts/generate_data.py)
- [CSV nguồn](../../tuan_1/data/sales.csv) · [Test nguồn](../tests/test_source_quality.py) · [SQL](../sql/quality_checks.sql)
- [CloudWatch JSON](../evidence/cloudwatch-output.json)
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

## 7. Khai báo AI

ChatGPT hỗ trợ đề xuất mã nguồn, test, SQL, lệnh CLI, xử lý lỗi và biên tập tài liệu. Thành viên trực tiếp thực thi, đối chiếu kết quả, lưu minh chứng, rà soát nội dung và chịu trách nhiệm giải thích. Giờ thực tế do từng thành viên xác nhận.

## 8. Kết luận

Cả 7 chỉ số so sánh trực tiếp giữa test nguồn và CloudWatch đều PASS. Athena xác nhận 4 chỉ số chung khớp; dữ liệu đầu ra không còn lỗi trong phạm vi các phép kiểm tra đã thực hiện. Bộ test nguồn đạt 9/9, PySpark đạt 11/11. Kết quả chứng minh ETL xử lý đúng bộ dữ liệu giả lập tuần 1; không suy rộng thành bảo đảm cho mọi dữ liệu thực tế.

Một số ảnh Athena không thể hiện đủ Account ID, Region hoặc thời gian. Bối cảnh kiểm thử được ghi trong báo cáo và đối chiếu với minh chứng AWS/CSV đã lưu; không khẳng định ảnh có metadata không hiển thị. Không cần chạy lại pipeline chỉ để bổ sung hình thức, trừ khi giảng viên yêu cầu.
