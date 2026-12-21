# T04 - Kiểm thử dữ liệu Parquet trước và sau tối ưu

## 1. Thông tin thực hiện

- Sinh viên: Trần Nguyễn Tân Tiến
- MSSV: 24110061
- Region: us-east-1
- Database: retail_etl_db
- Công cụ: AWS Athena, Amazon S3, AWS CloudShell, Boto3

## 2. Mục tiêu

Kiểm thử độc lập hiệu quả tối ưu dữ liệu Parquet,
đồng thời xác minh tính toàn vẹn và tương đương
của dữ liệu trước và sau tối ưu.

## 3. Phương pháp thực hiện

- Kiểm tra dữ liệu Parquet thực tế trên Amazon S3.
- Kiểm tra cấu trúc bảng Parquet gốc.
- Tạo bảng curated_sales_optimized trong Athena.
- Đăng ký và kiểm tra các partition.
- So sánh số lượng bản ghi và mã đơn hàng duy nhất.
- So sánh tổng số lượng sản phẩm và doanh thu.
- So sánh số đơn hàng và doanh thu từng tháng.
- Đối chiếu toàn bộ dữ liệu bằng EXCEPT ALL hai chiều.
- Sử dụng Boto3 để thống kê số file và dung lượng.

Mã nguồn SQL: ../sql/T04-optimized-validation.sql

## 4. Kết quả kiểm thử

| Tiêu chí | Trước tối ưu | Sau tối ưu | Trạng thái |
|---|---:|---:|---|
| Số bản ghi | 9867 | 9867 | PASS |
| Mã đơn hàng duy nhất | 9867 | 9867 | PASS |
| Số partition | 12 | 12 | PASS |
| Tổng số lượng sản phẩm | Bằng nhau | Bằng nhau | PASS |
| Tổng doanh thu | Bằng nhau | Bằng nhau | PASS |
| Doanh thu từng tháng | 12 tháng | 12 tháng | PASS |
| Số bản ghi khác biệt | 0 | 0 | PASS |
| Số file Parquet | 96 | 12 | PASS |
| Dung lượng (bytes) | 383138 | 136181 | PASS |

## 5. Hiệu quả tối ưu

- Số file giảm: 84 file.
- Tỷ lệ giảm số file: 87.50%.
- Dung lượng tiết kiệm: 246957 bytes.
- Tỷ lệ giảm dung lượng: 64.46%.
- Tỷ lệ giữ nguyên nội dung dữ liệu: 100%.

Phương pháp coalesce(1) giúp giảm số lượng file nhỏ
trong bộ dữ liệu thử nghiệm.

Kết quả cho thấy phương pháp phù hợp với quy mô
dữ liệu hiện tại. Tuy nhiên, coalesce(1) có thể
trở thành điểm nghẽn khi xử lý dữ liệu lớn.

## 6. Minh chứng

### Kiểm tra dữ liệu và cấu trúc bảng

- 013-optimized-s3-verification.png
- 014-original-table-definition.png
- 015-optimized-table-created.png
- 016-optimized-partition-repair.png
- 017-optimized-partition-verification.png

### Kiểm thử số lượng và nội dung dữ liệu

- 018-optimized-row-count.png
- 018-optimized-row-count.csv
- 019-revenue-comparison.png
- 019-revenue-comparison.csv
- 020-monthly-revenue-comparison.png
- 020-monthly-revenue-comparison.csv
- 021-full-parquet-equivalence.png
- 021-full-parquet-equivalence.csv

### Kiểm tra hiệu quả lưu trữ

- 022-original-storage-analysis.png
- 023-optimized-storage-analysis.png
- 024-storage-optimization-comparison.png

Thư mục minh chứng: ../evidence/tien/

## 7. Kết luận

Dữ liệu Parquet trước và sau tối ưu hoàn toàn
tương đương theo các truy vấn kiểm thử đã thực hiện.

Phương pháp tối ưu giảm 87.50% số lượng file
và 64.46% dung lượng lưu trữ mà không làm
thay đổi nội dung dữ liệu đầu ra.

Nhiệm vụ T04 đạt yêu cầu kiểm thử.

## 8. Sử dụng AI

AI hỗ trợ xây dựng câu lệnh SQL, mã Python,
hướng dẫn thao tác và tổng hợp báo cáo.

Sinh viên trực tiếp thực hiện kiểm thử trên AWS,
đối chiếu kết quả và thu thập minh chứng.
