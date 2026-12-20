# TUẦN 3 – V05: GIÁM SÁT VÀ TỐI ƯU HÓA HIỆU SUẤT AWS GLUE

## 1. Mục tiêu

- Theo dõi quá trình thực thi AWS Glue Job.
- Phân tích Runtime và DPU Consumption.
- Ước tính chi phí thực thi.
- Tối ưu số lượng file Parquet.
- So sánh hiệu suất trước và sau tối ưu.

## 2. Kết quả trước tối ưu

| Chỉ tiêu | Kết quả |
|---|---:|
| Input records | 10.100 |
| Output records | 9.867 |
| Runtime | 204 giây |
| DPUSeconds | 409 |
| Worker type | G.1X |
| Workers | 2 |
| Parquet files | 96 |
| Storage size | 383.138 bytes |
| Partitions | 12 |

## 3. Phương pháp tối ưu

Nguyên nhân: quá nhiều file Parquet nhỏ (Small Files Problem).

Giải pháp: sử dụng phương thức coalesce(1) trước khi ghi dữ liệu.

Code thay đổi:

- Trước: result.write
- Sau: result.coalesce(1).write

Giữ nguyên:
- Compression: Snappy.
- Partition columns: year, month.
- Write mode: overwrite.
- Logic làm sạch và kiểm tra dữ liệu.

## 4. Kết quả sau tối ưu

| Chỉ tiêu | Kết quả |
|---|---:|
| Runtime | 122 giây |
| DPUSeconds | 244 |
| Worker type | G.1X |
| Workers | 2 |
| Parquet files | 12 |
| Storage size | 136.181 bytes |
| Partitions | 12 |
| Output records | 9.867 |

## 5. So sánh hiệu suất

| Chỉ tiêu | Trước | Sau | Cải thiện |
|---|---:|---:|---:|
| Runtime | 204s | 122s | 40,2% |
| DPUSeconds | 409 | 244 | 40,3% |
| Parquet files | 96 | 12 | 87,5% |
| Storage | 383.138 B | 136.181 B | 64,5% |

## 6. Kiểm tra chất lượng dữ liệu

Kết quả CloudWatch Logs:

- FIXTURE_TEST PASS: all five defect groups.
- Input rows: 10.100.
- Duplicates removed: 100.
- Invalid rows removed: 133.
- Output rows: 9.867.
- Retention rate: 97,69%.
- Unique orders: 9.867.
- Invalid amounts: 0.
- Invalid partitions: 0.
- PARQUET_VALIDATION PASS.
- ETL_COMPLETE.

## 7. Kết luận

Việc sử dụng coalesce(1) giúp giảm đáng kể số lượng file Parquet nhỏ, dung lượng lưu trữ và thời gian thực thi trong thử nghiệm.

Quy trình tối ưu vẫn đảm bảo 9.867 bản ghi hợp lệ, giữ nguyên 12 partitions và vượt qua toàn bộ kiểm tra Data Quality.

Bản tối ưu được triển khai trong môi trường thử nghiệm riêng tại experimental/curated/sales/, không ghi đè dữ liệu chính của dự án.