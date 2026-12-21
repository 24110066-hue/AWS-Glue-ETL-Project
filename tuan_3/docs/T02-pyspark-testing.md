# TUẦN 3 – KIỂM THỬ PYSPARK VÀ CHẤT LƯỢNG DỮ LIỆU

**Người thực hiện:** Trần Nguyễn Tân Tiến – 24110061

**Mã nhiệm vụ:** T02

## 1. Mục tiêu

Kiểm thử dữ liệu đầu vào, logic xử lý ETL của phiên bản gốc và phiên bản tối ưu.

Đảm bảo việc tối ưu số lượng file Parquet không làm thay đổi kết quả xử lý dữ liệu.

## 2. Dữ liệu kiểm thử

Nguồn dữ liệu: tuan_1/data/sales.csv.

Dữ liệu gồm 10100 bản ghi bán hàng, bao gồm các trường hợp dữ liệu lỗi được tạo có chủ đích.

Các trường dữ liệu:

- order_id.
- order_date.
- product.
- category.
- quantity.
- unit_price.
- city.

## 3. Phương pháp kiểm thử

Sử dụng Python và PySpark trên môi trường local.

Các nhóm kiểm thử:

1. Kiểm tra chất lượng dữ liệu nguồn.
2. Kiểm thử ETL phiên bản gốc.
3. Kiểm thử ETL phiên bản tối ưu.
4. Kiểm thử tính tương đương giữa hai phiên bản.

## 4. Kết quả kiểm thử tự động

| Nhóm kiểm thử | Số test | Thời gian (giây) | Kết quả |
|---|---:|---:|---|
| Source Quality | 9 | 0,040 | PASS |
| Baseline PySpark | 11 | 26,964 | PASS |
| Optimized PySpark | 11 | 14,417 | PASS |
| Data Equivalence | 12 | 11,094 | PASS |
| Tổng cộng | 43 | 52,515 | PASS |

Toàn bộ 43 test đã thực thi thành công.

Thời gian trên là tổng thời gian được ghi nhận từ các nhóm kiểm thử local, không phải runtime của AWS Glue Job.

## 5. Các trường hợp dữ liệu được kiểm tra

- Dữ liệu trùng lặp.
- Trường dữ liệu bắt buộc bị thiếu.
- Tên sản phẩm không hợp lệ.
- Số lượng âm hoặc không hợp lệ.
- Đơn giá bị thiếu hoặc không hợp lệ.
- Khoảng trắng thừa.
- Tính toán total_amount.
- Phân vùng theo năm và tháng.
- Tính duy nhất của order_id.
- Tính tương đương của dữ liệu đầu ra.

## 6. Kết quả chất lượng dữ liệu

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| Input rows | 10100 | 10100 |
| Duplicates removed | 100 | 100 |
| After deduplication | 10000 | 10000 |
| Conflict rows removed | 0 | 0 |
| Invalid rows removed | 133 | 133 |
| Trimmed fields | 40 | 40 |
| Output rows | 9867 | 9867 |
| Removed rows | 233 | 233 |
| Retention rate | 97,69% | 97,69% |

## 7. Kiểm thử tính tương đương

Các nội dung đối chiếu:

- Schema dữ liệu.
- Tổng số bản ghi.
- Số lượng order_id duy nhất.
- Tổng số lượng sản phẩm.
- Tổng doanh thu.
- Phân vùng dữ liệu.
- So sánh bản ghi theo cả hai chiều.

Kết quả: PASS.

Logic Transform của hai phiên bản tạo ra dữ liệu tương đương.

## 8. Giới hạn kiểm thử

Kiểm thử PySpark local tập trung vào logic xử lý dữ liệu.

Việc xác nhận số lượng file Parquet, dung lượng lưu trữ và dữ liệu thực tế trên Amazon S3 được thực hiện riêng trong nhiệm vụ T04.

Không sử dụng runtime của unit test để kết luận hiệu suất AWS Glue.

## 9. Minh chứng

- 01-local-environment-a.png.
- 01-local-environment-b.png.
- 02-source-quality-tests.png.
- 03-baseline-pyspark-tests.png.
- 04-optimized-pyspark-tests.png.
- 05-full-data-equivalence-a.png.
- 05-full-data-equivalence-b.png.

![Baseline PySpark](../evidence/tien/03-baseline-pyspark-tests.png)

![Optimized PySpark](../evidence/tien/04-optimized-pyspark-tests.png)

Các file kết quả:

- [Source Quality](../evidence/tien/T02-source-quality-results.txt)
- [Baseline PySpark](../evidence/tien/T02-baseline-pyspark-results.txt)
- [Optimized PySpark](../evidence/tien/T02-optimized-pyspark-results.txt)
- [Data Equivalence](../evidence/tien/T02-equivalence-results.txt)

## 10. Kết luận

Toàn bộ 43 test đều PASS.

Phiên bản ETL tối ưu giữ nguyên logic xử lý và chất lượng dữ liệu so với phiên bản gốc.

## 11. Công cụ hỗ trợ

ChatGPT hỗ trợ xây dựng mã kiểm thử, phân tích kết quả và trình bày báo cáo.