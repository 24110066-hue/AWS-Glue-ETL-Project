# BÁO CÁO TIẾN ĐỘ TUẦN 3

## ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet

**Giảng viên hướng dẫn:** Huỳnh Xuân Phụng

**Nhóm:** Data & Analytics

**Học kỳ:** HK1 2026–2027

## 1. Thành viên

| MSSV | Họ tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm |
| 24110061 | Trần Nguyễn Tân Tiến | Thành viên |

## 2. Mục tiêu tuần 3

Tuần 3 tập trung tích hợp các thành phần ETL, tự động hóa Workflow, kiểm tra bảo mật, giám sát hệ thống, xây dựng Infrastructure as Code và thử nghiệm tối ưu hiệu suất.

## 3. Kiến trúc hệ thống

![Kiến trúc AWS ETL](../diagrams/week3-architecture.png)

Hệ thống sử dụng Amazon S3, AWS Glue Crawler, Glue Job, Glue Data Catalog, Workflow, Trigger, Athena, CloudWatch và CloudFormation.

## 4. Công việc triển khai

Nguyễn Hữu Vinh thực hiện:

- Khôi phục môi trường AWS của tuần 2.
- Tích hợp Raw Crawler, Glue Job và Curated Crawler.
- Cấu hình Workflow và Trigger.
- Kiểm thử lịch chạy tự động.
- Kiểm tra bảo mật và giám sát.
- Xây dựng CloudFormation template.
- Thử nghiệm tối ưu Parquet.
- Xây dựng sơ đồ kiến trúc và tài liệu triển khai.

## 5. Công việc kiểm thử

Trần Nguyễn Tân Tiến thực hiện các nhiệm vụ kiểm thử:

- Rà soát repository.
- Kiểm thử PySpark và dữ liệu lỗi.
- Đối chiếu dữ liệu bằng Athena.
- Kiểm tra tính tương đương trước và sau tối ưu.
- Kiểm tra Workflow và Trigger.
- Rà soát bảo mật, giám sát và IaC.
- Tổng hợp báo cáo kiểm thử và minh chứng.

Kết quả bàn giao cuối cùng được đối chiếu với báo cáo T07 và Worklog của thành viên.

## 6. Kết quả triển khai Workflow

Workflow: retail-etl-workflow.

- Hai lần kiểm thử thủ công: COMPLETED.
- Một lần kiểm thử theo lịch: COMPLETED.
- Lịch dự kiến: 00:30 ngày 22/12/2026.
- Bắt đầu thực tế: 00:30:09.137.
- Kết thúc: 00:34:39.703.
- Runtime: 270,566 giây.
- Tác vụ thành công: 3/3.
- Tác vụ thất bại: 0.

![Scheduled Workflow](../evidence/vinh/44-scheduled-workflow-execution.png)

## 7. Kết quả chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Input records | 10100 |
| Duplicates removed | 100 |
| Invalid records removed | 133 |
| Output records | 9867 |
| Unique orders | 9867 |
| Retention rate | 97,69% |
| Partitions | 12 |

## 8. Kết quả tối ưu

| Chỉ tiêu | Bản gốc | Bản tối ưu |
|---|---:|---:|
| File Parquet | 96 | 12 |
| Dung lượng (byte) | 383138 | 136181 |
| Số bản ghi | 9867 | 9867 |
| Phân vùng | 12 | 12 |

Số lượng file giảm 87,50% và dung lượng giảm 64,46%.

Kết quả được xác nhận trên tập dữ liệu thử nghiệm, chưa đủ cơ sở kết luận runtime luôn được cải thiện.

## 9. Bảo mật và giám sát

- Kiểm tra S3 Block Public Access.
- Kiểm tra mã hóa SSE-S3.
- Sử dụng IAM LabRole.
- Theo dõi log bằng CloudWatch.
- Kiểm tra Runtime và DPU Consumption.
- Quản lý tài nguyên bằng thẻ Project và Owner.

## 10. Infrastructure as Code

CloudFormation template mô tả Workflow và ba Trigger.

- cfn-lint: PASS.
- CloudFormation validate-template: PASS.
- CloudFormation stack deployment: Chưa thực hiện.

## 11. Chi phí

Bốn lần chạy Glue Job trước lần Scheduled Workflow có tổng mức tiêu thụ 1139 DPU-seconds, tương đương khoảng 0,3164 DPU-hours.

Với giả định 0,44 USD/DPU-hour, chi phí ước tính là 0,1392 USD.

Chưa bao gồm chi phí lần chạy Job theo lịch mới và các dịch vụ AWS khác.

## 12. Minh chứng

- [Minh chứng Nguyễn Hữu Vinh](../evidence/vinh/)
- [Minh chứng Trần Nguyễn Tân Tiến](../evidence/tien/)

Minh chứng của Vinh gồm 72 ảnh, được đánh số từ 00 đến 71.

Minh chứng của Tiến được tổng hợp trong báo cáo kiểm thử T07.

## 13. Worklog

Thời gian làm việc được ghi nhận tại [worklog.csv](worklog.csv).

Chỉ sử dụng thời gian thực tế có căn cứ xác nhận, không suy ra số giờ từ số lượng ảnh hoặc commit.

Việc đáp ứng yêu cầu tối thiểu 8 giờ thực tế mỗi thành viên cần được đối chiếu trước khi nghiệm thu.

## 14. Công việc bàn giao còn lại

- Hoàn thiện báo cáo kiểm thử T05 và T07.
- Xác nhận Worklog của hai thành viên.
- Xác minh tag của Glue Job tối ưu.
- Tổng hợp chi phí thực tế.
- Cleanup tài nguyên AWS và lưu minh chứng.

## 15. Kế hoạch tuần 4

- Kiểm thử tổng thể hệ thống.
- Đánh giá hiệu suất và chi phí.
- Hoàn thiện báo cáo cuối kỳ.
- Chuẩn bị nội dung demo.
- Chuẩn bị video trình bày.
- Kiểm tra và cleanup tài nguyên.

## 16. Công cụ AI hỗ trợ

ChatGPT được sử dụng để hỗ trợ hướng dẫn triển khai, viết mã nguồn, xây dựng kiểm thử, phân tích kết quả và trình bày báo cáo.

Các thành viên chịu trách nhiệm kiểm chứng kết quả trên môi trường AWS thực tế.

## 17. Kết luận

Tuần 3 đã đạt các kết quả kỹ thuật chính về tích hợp ETL, tự động hóa Workflow, kiểm tra bảo mật, giám sát và tối ưu Parquet.

Scheduled Workflow đã thực thi thành công đúng lịch với ba tác vụ hoàn thành và không có tác vụ thất bại.

Các công việc xác nhận Worklog, bàn giao tài liệu và tổng hợp chi phí cần được hoàn thiện trước khi nghiệm thu toàn bộ tuần 3.