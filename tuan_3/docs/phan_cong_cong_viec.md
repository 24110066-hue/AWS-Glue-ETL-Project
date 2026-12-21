# PHÂN CÔNG CÔNG VIỆC TUẦN 3

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**GVHD:** Huỳnh Xuân Phụng  
**Nhóm:** Data & Analytics — HK1 2026–2027

## 1. Thành viên

| MSSV | Họ tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm, triển khai và tích hợp AWS |
| 24110061 | Trần Nguyễn Tân Tiến | Thành viên, kiểm thử và đối chiếu dữ liệu |

## 2. Mục tiêu tuần 3

Tích hợp Raw Crawler → ETL Job → Curated Crawler; cấu hình Trigger/Schedule, giám sát CloudWatch, kiểm tra bảo mật, xây dựng IaC và đánh giá tối ưu hiệu suất. Mỗi thành viên ghi giờ thực tế, minh chứng và commit tương ứng; yêu cầu tối thiểu 8 giờ thực tế/người/tuần.

## 3. Phần công việc của Vinh

| Mã | Nhiệm vụ | Sản phẩm bàn giao |
|---|---|---|
| V01 | Rà soát Git, môi trường và cấu hình tuần 2 | Nhật ký thao tác, cấu hình đối chiếu |
| V02 | Khôi phục S3, Glue Database, upload CSV/script, tạo crawler, job và workflow | Minh chứng 00–23, kết quả chạy workflow |
| V03 | Cấu hình lịch chạy, trigger, CloudWatch, kiến trúc và CloudFormation | architecture.md, week3-architecture.drawio, week3-architecture.png, glue-workflow.yaml, minh chứng 24–43 |
| V04 | Kiểm thử tích hợp, tính toàn vẹn dữ liệu, bảo mật S3 và IAM | Minh chứng 45–60 |
| V05 | Đánh giá runtime, DPU, chi phí và thử nghiệm tối ưu Parquet | glue_etl_optimized.py, performance-optimization.md, minh chứng 61–71 |


## 4. Phần công việc của Tiến (kế hoạch đề xuất)

| Mã đề xuất | Nhiệm vụ | Sản phẩm dự kiến |
|---|---|---|
| T01 | Tiếp nhận repository và rà soát pipeline tuần 3 | Checklist tiếp nhận |
| T02 | Kiểm thử PySpark và các trường hợp dữ liệu lỗi | Mã kiểm thử, kết quả chạy |
| T03 | Đối chiếu CSV và Parquet bằng Athena | SQL và kết quả truy vấn |
| T04 | So sánh chất lượng dữ liệu trước/sau tối ưu | Bảng đối chiếu số dòng, trùng lặp, partition |
| T05 | Rà soát Workflow, Trigger và kết quả tích hợp | Checklist và minh chứng kiểm thử |
| T06 | Rà soát cấu hình bảo mật, giám sát và IaC | Báo cáo kiểm tra |
| T07 | Tổng hợp báo cáo kiểm thử và minh chứng | Tài liệu, ảnh, commit |
| T08 | Cập nhật worklog, bàn giao kết quả cho trưởng nhóm | Worklog và liên kết commit |

## 5. Bàn giao và nghiệm thu

- Vinh lưu mã nguồn, tài liệu, minh chứng và commit lên GitHub; Tiến pull trước khi kiểm thử.
- Không chia sẻ thông tin đăng nhập AWS. Phối hợp kiểm thử trên môi trường được cấp quyền.
- Xác nhận Scheduled Trigger thực tế, kiểm tra tag job tối ưu, tổng hợp đóng góp và chi phí, sau đó cleanup theo yêu cầu học phần.
- Ghi thời gian thực tế và kết quả thực hiện trong `../worklog.csv`.
- AI hỗ trợ hướng dẫn thao tác, soạn tài liệu và tổng hợp worklog; thành viên chịu trách nhiệm kiểm chứng kết quả thực tế.
