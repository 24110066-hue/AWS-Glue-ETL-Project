# TUẦN 3 – KIỂM THỬ DỮ LIỆU TRƯỚC VÀ SAU TỐI ƯU

**Người thực hiện:** Trần Nguyễn Tân Tiến – 24110061

**Mã nhiệm vụ:** T04

## 1. Mục tiêu

Đánh giá tính chính xác và tính toàn vẹn của dữ liệu sau khi áp dụng phương pháp coalesce(1) để giảm số lượng file Parquet.

## 2. Phạm vi kiểm thử

| Thành phần | Bản gốc | Bản tối ưu |
|---|---|---|
| Glue Job | retail-csv-to-parquet | retail-csv-to-parquet-optimized |
| Athena Table | curated_sales | curated_sales_optimized |
| Format | Parquet | Parquet |
| Compression | Snappy | Snappy |
| Partition | year, month | year, month |

Dữ liệu tối ưu được lưu tại:

s3://aws-glue-etl-24110066-24110061/experimental/curated/sales/

Không ghi đè dữ liệu đầu ra của Workflow chính.

## 3. Phương pháp kiểm thử

- Kiểm tra dữ liệu tối ưu trên Amazon S3.
- Tạo bảng Athena phục vụ đối chiếu.
- Đăng ký các partition bằng MSCK REPAIR TABLE.
- So sánh số bản ghi.
- So sánh số lượng đơn hàng duy nhất.
- So sánh tổng số lượng sản phẩm.
- So sánh tổng doanh thu.
- So sánh dữ liệu theo từng tháng.
- Kiểm tra toàn bộ bản ghi bằng EXCEPT ALL.
- Đối chiếu số file và dung lượng lưu trữ.

File SQL:

[T04-optimized-validation.sql](../sql/T04-optimized-validation.sql)

## 4. Kiểm tra phân vùng

Bảng curated_sales_optimized được tạo dưới dạng bảng external sử dụng dữ liệu Parquet.

Sau khi đăng ký partition, kết quả ghi nhận 12 phân vùng theo tháng.

Kết quả: PASS.

## 5. Kiểm tra số lượng bản ghi

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| Tổng số bản ghi | 9867 | 9867 |
| Order ID duy nhất | 9867 | 9867 |
| Bản ghi trùng lặp | 0 | 0 |
| Số phân vùng | 12 | 12 |

Kết quả: PASS.

## 6. Kiểm tra doanh thu

Sử dụng Athena để đối chiếu:

- SUM(quantity).
- SUM(total_amount).
- Số lượng bản ghi theo từng tháng.
- Tổng doanh thu theo từng tháng.

Kết quả hai phiên bản tương đương.

Toàn bộ 12 nhóm tháng đều đạt PASS trong kiểm tra đối chiếu.

## 7. Kiểm tra toàn bộ dữ liệu

Sử dụng EXCEPT ALL theo hai chiều:

- Bản gốc EXCEPT ALL bản tối ưu.
- Bản tối ưu EXCEPT ALL bản gốc.

| Nội dung | Số bản ghi khác biệt |
|---|---:|
| Bản gốc so với bản tối ưu | 0 |
| Bản tối ưu so với bản gốc | 0 |

Kết quả: PASS.

Việc giảm số lượng file không làm thay đổi nội dung dữ liệu trong phép kiểm thử này.

## 8. Kiểm tra dung lượng lưu trữ

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| Số file Parquet | 96 | 12 |
| Dung lượng (byte) | 383138 | 136181 |
| Số bản ghi | 9867 | 9867 |
| Số phân vùng | 12 | 12 |

Chỉ thống kê các object có phần mở rộng .parquet trong phép so sánh dung lượng.

## 9. Mức cải thiện

Số file giảm:

96 - 12 = 84 file.

Tỷ lệ giảm số file:

84 / 96 × 100 = 87,50%.

Dung lượng tiết kiệm:

383138 - 136181 = 246957 byte.

Tỷ lệ giảm dung lượng:

246957 / 383138 × 100 ≈ 64,46%.

## 10. Đánh giá hiệu suất

Theo kết quả thực thi AWS của nhóm:

| Chỉ tiêu | Bản gốc lần 3 | Bản tối ưu |
|---|---:|---:|
| Runtime (giây) | 204 | 122 |
| DPUSeconds | 409 | 244 |

Bản tối ưu có runtime thấp hơn lần chạy gốc thứ ba.

Tuy nhiên, một lần chạy gốc khác chỉ mất 120 giây. Do đó, chưa đủ dữ liệu để kết luận coalesce(1) luôn cải thiện runtime.

## 11. Minh chứng

Nhóm ảnh 013–024 trong thư mục ../evidence/tien/.

![Optimized Row Count](../evidence/tien/018-optimized-row-count.png)

![Revenue Comparison](../evidence/tien/019-revenue-comparison.png)

![Monthly Revenue](../evidence/tien/020-monthly-revenue-comparison.png)

![Full Data Equivalence](../evidence/tien/021-full-parquet-equivalence.png)

![Storage Optimization](../evidence/tien/024-storage-optimization-comparison.png)

Các file CSV:

- [Row Count](../evidence/tien/018-optimized-row-count.csv)
- [Revenue Comparison](../evidence/tien/019-revenue-comparison.csv)
- [Monthly Revenue](../evidence/tien/020-monthly-revenue-comparison.csv)
- [Full Data Equivalence](../evidence/tien/021-full-parquet-equivalence.csv)

## 12. Giới hạn

- Tập dữ liệu thử nghiệm có kích thước nhỏ.
- Chưa đánh giá khả năng mở rộng trên dữ liệu lớn.
- coalesce(1) có thể tạo nút thắt xử lý.
- Chưa thực hiện đủ số lần chạy để kết luận cải thiện runtime ổn định.

## 13. Kết luận

Bản tối ưu giảm 87,50% số file và 64,46% dung lượng lưu trữ.

Dữ liệu đầu ra giữ nguyên 9867 bản ghi và 12 phân vùng.

Các kiểm tra đối chiếu doanh thu và toàn bộ nội dung bản ghi đều PASS.

## 14. Công cụ hỗ trợ

ChatGPT hỗ trợ xây dựng SQL đối chiếu, phân tích số liệu và trình bày báo cáo.