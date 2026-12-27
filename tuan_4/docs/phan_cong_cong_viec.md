# BẢNG PHÂN CÔNG CÔNG VIỆC TUẦN 4
# DỰ ÁN AWS GLUE ETL PIPELINE

## 1. Thông tin nhóm

- **Tên nhóm:** Data & Analytics
- **Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng
- **Học kỳ:** HK1 năm học 2026–2027

| STT | MSSV | Họ và tên | Vai trò |
|---|---|---|---|
| 1 | 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – AWS Infrastructure |
| 2 | 24110061 | Trần Nguyễn Tân Tiến | Data & Analytics – Testing và Validation |

## 2. Phân công nhiệm vụ

### 2.1. Nguyễn Hữu Vinh – 24110066

**Vai trò:** Trưởng nhóm, phụ trách hạ tầng AWS, triển khai Workflow và quản lý tài nguyên.

| Mã công việc | Nội dung | Kết quả |
|---|---|---|
| V01 | Kiểm tra môi trường AWS và tài nguyên hiện có | Hoàn thành |
| V02 | Khôi phục Glue Jobs, Crawlers và Resource Tags | Hoàn thành |
| V03 | Triển khai CloudFormation và kiểm tra Glue Workflow | Hoàn thành |
| V04 | Kiểm thử tổng thể, xác thực dữ liệu và tối ưu chi phí | Hoàn thành |
| V05 | Sao lưu dữ liệu và dọn dẹp tài nguyên AWS | Hoàn thành |

**Nhiệm vụ chi tiết:**
- Kiểm tra tài khoản AWS, Region và các dịch vụ hiện có.
- Khôi phục các Glue Jobs và Crawlers cần thiết.
- Cấu hình IAM Role và Resource Tags.
- Xây dựng và triển khai CloudFormation Template.
- Kiểm tra Glue Workflow và Scheduled Trigger.
- Đối chiếu kết quả thực thi ETL.
- Sao lưu dữ liệu S3 và kết quả trước khi Cleanup.
- Dọn dẹp các tài nguyên AWS sau khi hoàn thành.

### 2.2. Trần Nguyễn Tân Tiến – 24110061

**Vai trò:** Phụ trách Data & Analytics, kiểm thử ETL, xác thực dữ liệu và tối ưu hiệu suất.

| Mã công việc | Nội dung | Kết quả |
|---|---|---|
| T01 | Kiểm tra repository và môi trường kiểm thử | Hoàn thành |
| T02 | Kiểm thử PySpark và tính tương đương ETL | Hoàn thành |
| T03 | Xác thực dữ liệu bằng Amazon Athena | Hoàn thành |
| T04 | Kiểm tra tối ưu hiệu suất và chi phí | Hoàn thành |
| T05 | Kiểm tra CloudFormation và Glue Workflow | Hoàn thành |
| T06 | Kiểm tra bảo mật, giám sát và thống kê tài nguyên | Hoàn thành |
| T07 | Kiểm tra Cleanup và bảo toàn tài nguyên | Hoàn thành |
| T08 | Tổng hợp kết quả kiểm thử và bàn giao | Hoàn thành |

**Nhiệm vụ chi tiết:**
- Kiểm tra môi trường Python, PySpark và repository.
- Viết và thực hiện các bài kiểm thử dữ liệu đầu vào.
- Kiểm thử Baseline Glue Job và Optimized Glue Job.
- Đối chiếu kết quả dữ liệu sau ETL.
- Viết truy vấn SQL trên Amazon Athena.
- Kiểm tra dữ liệu trùng lặp, dữ liệu lỗi và doanh thu.
- So sánh thời gian chạy và DPU-seconds.
- Kiểm tra cấu hình CloudFormation và Glue Workflow.
- Kiểm tra IAM, S3, Glue Data Catalog và CloudWatch.
- Tổng hợp ảnh minh chứng và kết quả kiểm thử.
- Hoàn thiện báo cáo và tài liệu bàn giao.

## 3. Phối hợp giữa các thành viên

Hai thành viên phối hợp trong các công việc:

1. Thống nhất cấu hình AWS và kiến trúc ETL.
2. Đối chiếu Glue Job với kết quả dữ liệu trên S3.
3. Kiểm tra dữ liệu Parquet bằng Athena.
4. Đối chiếu kết quả tối ưu hóa.
5. Kiểm tra Workflow sau khi triển khai.
6. Sao lưu dữ liệu và xác nhận Cleanup.
7. Tổng hợp tài liệu, ảnh minh chứng và kết quả GitHub.

## 4. Kết quả đóng góp

| Nội dung | Nguyễn Hữu Vinh | Trần Nguyễn Tân Tiến |
|---|---|---|
| AWS Infrastructure | Phụ trách chính | Phối hợp kiểm tra |
| Glue Jobs và Crawlers | Khôi phục tài nguyên | Kiểm thử |
| CloudFormation | Triển khai | Xác thực |
| PySpark Testing | Phối hợp | Phụ trách chính |
| Athena Validation | Phối hợp | Phụ trách chính |
| Optimization | Phối hợp | Phụ trách chính |
| Security Validation | Phối hợp | Phụ trách chính |
| Cleanup và Backup | Phụ trách chính | Kiểm tra kết quả |
| Báo cáo | Phối hợp | Phối hợp |

## 5. Nhật ký thời gian làm việc

Thời gian thực tế được ghi nhận bằng nhật ký START, END và các mốc PAUSE/RESUME riêng của từng thành viên.

| Thành viên | Nhật ký |
|---|---|
| Nguyễn Hữu Vinh | week4-time-24110066.log |
| Trần Nguyễn Tân Tiến | week4-time-24110061.log |

**Lưu ý:** Tổng thời gian làm việc cuối cùng sẽ được tính từ nhật ký thực tế của từng thành viên, loại trừ thời gian tạm dừng. Không sử dụng thời gian ước lượng thay cho thời gian thực tế.

## 6. Kết luận

Các công việc Tuần 4 được phân chia theo hai nhóm nhiệm vụ chính: triển khai và quản lý hạ tầng AWS; kiểm thử, phân tích và xác thực dữ liệu.

Nguyễn Hữu Vinh phụ trách chính phần AWS Infrastructure và Cleanup. Trần Nguyễn Tân Tiến phụ trách chính phần Data & Analytics, Testing, Validation và Optimization.

Hai thành viên phối hợp kiểm tra kết quả, lưu trữ minh chứng và hoàn thiện tài liệu để đảm bảo dự án có đầy đủ hồ sơ phục vụ đánh giá.


## 7. Tổng kết đóng góp của các thành viên

**Nguyễn Hữu Vinh – 24110066**

Phụ trách chính việc kiểm tra và quản lý hạ tầng AWS, khôi phục tài nguyên, triển khai CloudFormation, kiểm tra Workflow, sao lưu dữ liệu và thực hiện Cleanup.

**Trần Nguyễn Tân Tiến – 24110061**

Phụ trách chính việc kiểm thử PySpark, xác thực dữ liệu bằng Athena, so sánh hiệu suất ETL, kiểm tra bảo mật, giám sát và tổng hợp kết quả.

**Kết quả phối hợp:**

Hai thành viên đã hoàn thành các nhiệm vụ được phân công, phối hợp đối chiếu dữ liệu, lưu trữ minh chứng và tổng hợp tài liệu bàn giao dự án.

Nhật ký thời gian chi tiết được lưu tại `worklog.csv`.


---

**XÁC NHẬN THÀNH VIÊN**

- Nguyễn Hữu Vinh – 24110066
- Trần Nguyễn Tân Tiến – 24110061