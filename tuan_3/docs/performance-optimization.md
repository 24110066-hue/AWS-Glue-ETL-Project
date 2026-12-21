# TUẦN 3 – GIÁM SÁT VÀ TỐI ƯU HIỆU SUẤT AWS GLUE

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

**Mã nhiệm vụ:** V05

## 1. Mục tiêu

- Theo dõi Runtime và DPU Consumption.
- Phân tích chi phí thực thi.
- Đánh giá số lượng file Parquet.
- Thử nghiệm giảm số lượng file nhỏ.
- Kiểm tra chất lượng dữ liệu sau tối ưu.
- So sánh hiệu suất trước và sau tối ưu.

## 2. Môi trường thử nghiệm

| Thông số | Giá trị |
|---|---|
| Region | us-east-1 |
| Glue Version | 5.0 |
| Worker Type | G.1X |
| Number of Workers | 2 |
| Execution Class | STANDARD |
| IAM Role | LabRole |
| Input records | 10100 |
| Compression | Snappy |
| Partition columns | year, month |

## 3. Kết quả bản gốc

Job: retail-csv-to-parquet.

| Lần chạy | Runtime (giây) | DPUSeconds |
|---|---:|---:|
| 1 | 120 | 240 |
| 2 | 123 | 246 |
| 3 | 204 | 409 |
| Trung bình | 149 | 298,33 |

Kết quả lưu trữ:

| Chỉ tiêu | Kết quả |
|---|---:|
| Output records | 9867 |
| Parquet files | 96 |
| Storage size (byte) | 383138 |
| Partitions | 12 |

## 4. Vấn đề Small Files

Dữ liệu đầu ra được chia thành nhiều file Parquet nhỏ.

Số lượng file lớn có thể làm tăng chi phí quản lý metadata và thời gian mở file khi truy vấn.

Do tập dữ liệu thử nghiệm có kích thước nhỏ, nhóm thử nghiệm giảm số lượng partition xử lý trước bước ghi dữ liệu.

## 5. Phương pháp tối ưu

Mã nguồn: [glue_etl_optimized.py](../scripts/glue_etl_optimized.py).

Trước tối ưu:

    result.write

Sau tối ưu:

    result.coalesce(1).write

Giữ nguyên:

- Logic làm sạch dữ liệu.
- Logic loại bỏ bản ghi trùng lặp.
- Logic kiểm tra chất lượng.
- Compression: Snappy.
- Partition columns: year, month.
- Write mode: overwrite.

Job thử nghiệm:

retail-csv-to-parquet-optimized

Đường dẫn đầu ra:

s3://aws-glue-etl-24110066-24110061/experimental/curated/sales/

Nhánh thử nghiệm không ghi đè dữ liệu chính.

## 6. Kết quả sau tối ưu

| Chỉ tiêu | Kết quả |
|---|---:|
| Runtime (giây) | 122 |
| DPUSeconds | 244 |
| Workers | 2 |
| Parquet files | 12 |
| Storage size (byte) | 136181 |
| Partitions | 12 |
| Output records | 9867 |

Job Run ID:

jr_4d0db59d9c545de2eb3c3ba9d4667841b19084d02597b8bbb61600fbaf92bafa

## 7. So sánh kết quả

So sánh với lần chạy gốc thứ ba:

| Chỉ tiêu | Bản gốc | Bản tối ưu | Mức giảm |
|---|---:|---:|---:|
| Runtime | 204 giây | 122 giây | 40,20% |
| DPUSeconds | 409 | 244 | 40,34% |
| Parquet files | 96 | 12 | 87,50% |
| Storage (byte) | 383138 | 136181 | 64,46% |

So sánh với trung bình ba lần chạy gốc:

| Chỉ tiêu | Trung bình bản gốc | Bản tối ưu | Mức giảm |
|---|---:|---:|---:|
| Runtime | 149 giây | 122 giây | 18,12% |
| DPUSeconds | 298,33 | 244 | 18,21% |

## 8. Phân tích dung lượng

Dung lượng tiết kiệm:

383138 - 136181 = 246957 byte.

Tỷ lệ giảm:

246957 / 383138 × 100 ≈ 64,46%.

Số lượng file giảm từ 96 xuống 12, tương ứng giảm 87,50%.

## 9. Kiểm tra chất lượng dữ liệu

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| Input rows | 10100 | 10100 |
| Duplicates removed | 100 | 100 |
| Invalid rows removed | 133 | 133 |
| Output rows | 9867 | 9867 |
| Unique orders | 9867 | 9867 |
| Invalid amounts | 0 | 0 |
| Invalid partitions | 0 | 0 |
| Partitions | 12 | 12 |
| Retention rate | 97,69% | 97,69% |

Kết quả log:

- FIXTURE_TEST: PASS.
- PARQUET_VALIDATION: PASS.
- ETL_COMPLETE.

Kết quả kiểm thử đối chiếu dữ liệu của thành viên Tiến xác nhận hai phiên bản có dữ liệu tương đương.

## 10. Ước tính chi phí

Giả định đơn giá 0,44 USD/DPU-hour.

| Chỉ tiêu | Bản gốc lần 3 | Bản tối ưu |
|---|---:|---:|
| DPUSeconds | 409 | 244 |
| DPU-hours | 0,113611 | 0,067778 |
| Chi phí ước tính (USD) | 0,049989 | 0,029822 |

Mức giảm chi phí Glue Job ước tính so với lần chạy gốc thứ ba là khoảng 40,34%.

Đây không phải hóa đơn thực tế và không bao gồm chi phí của các dịch vụ khác.

## 11. Giới hạn thử nghiệm

- Bản tối ưu chỉ được chạy một lần trong phép so sánh này.
- Runtime 122 giây vẫn cao hơn lần chạy gốc 120 giây.
- Chưa đủ dữ liệu để kết luận runtime luôn được cải thiện.
- coalesce(1) có thể tạo nút thắt xử lý trên tập dữ liệu lớn.
- Kết quả giảm số file và dung lượng chỉ được xác nhận trên tập dữ liệu thử nghiệm.
- Cần đánh giá thêm các phương pháp repartition và điều chỉnh kích thước file khi mở rộng hệ thống.

## 12. Minh chứng

Thư mục: ../evidence/vinh/.

- Ảnh 61–64: CloudWatch, Runtime và DPU.
- Ảnh 65–66: Phân tích dung lượng.
- Ảnh 67–69: Cấu hình, hiệu suất và chi phí.
- Ảnh 70: Kết quả tối ưu Parquet.
- Ảnh 71: Kiểm tra chất lượng dữ liệu sau tối ưu.

![Optimized Parquet](../evidence/vinh/70-optimized-parquet-verification.png)

![Optimized Data Quality](../evidence/vinh/71-optimized-data-quality.png)

## 13. Kết luận

Phương pháp coalesce(1) giúp giảm 87,50% số lượng file Parquet và 64,46% dung lượng lưu trữ trên tập dữ liệu thử nghiệm.

Dữ liệu đầu ra vẫn đảm bảo 9867 bản ghi hợp lệ và 12 phân vùng.

Runtime và DPU giảm khi so với lần chạy gốc thứ ba, nhưng cần thêm thử nghiệm để đánh giá mức cải thiện ổn định.

## 14. Công cụ hỗ trợ

ChatGPT hỗ trợ phân tích Small Files Problem, xây dựng phương án tối ưu PySpark, tính toán và trình bày kết quả.