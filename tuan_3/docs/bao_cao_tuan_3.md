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

Tuần 3 tập trung tích hợp các thành phần ETL, tự động hóa AWS Glue Workflow, kiểm tra bảo mật, giám sát hệ thống bằng CloudWatch, xây dựng Infrastructure as Code và thử nghiệm tối ưu hiệu suất xử lý dữ liệu.

## 3. Kiến trúc hệ thống

![Kiến trúc AWS ETL](../diagrams/week3-architecture.png)

Hệ thống sử dụng các dịch vụ Amazon S3, AWS Glue Crawler, Glue Job, Glue Data Catalog, Glue Workflow, Trigger, Amazon Athena, Amazon CloudWatch và AWS CloudFormation.

Sơ đồ kiến trúc được lưu dưới hai định dạng Draw.io và PNG để thuận tiện chỉnh sửa và trình bày.

## 4. Công việc triển khai

### Nguyễn Hữu Vinh – 24110066

- Khôi phục môi trường AWS của tuần 2.
- Kiểm tra và cấu hình Amazon S3.
- Tích hợp Raw Crawler, Glue Job và Curated Crawler.
- Xây dựng AWS Glue Workflow và các Trigger.
- Cấu hình Scheduled Trigger.
- Kiểm thử lịch chạy tự động.
- Kiểm tra bảo mật S3 và IAM.
- Theo dõi hoạt động bằng CloudWatch.
- Xây dựng CloudFormation template.
- Thử nghiệm tối ưu Parquet.
- Xây dựng sơ đồ kiến trúc và tài liệu triển khai.
- Tổng hợp chi phí vận hành AWS.

### Trần Nguyễn Tân Tiến – 24110061

- Rà soát repository và mã nguồn.
- Kiểm thử dữ liệu nguồn và chất lượng dữ liệu.
- Kiểm thử PySpark gốc và phiên bản tối ưu.
- Đối chiếu kết quả xử lý bằng AWS Athena.
- Kiểm tra bản ghi trùng lặp và dữ liệu không hợp lệ.
- Kiểm tra doanh thu và phân vùng dữ liệu.
- Đánh giá tính tương đương trước và sau tối ưu.
- Kiểm tra Workflow và Trigger.
- Rà soát bảo mật, CloudWatch và CloudFormation.
- Tổng hợp báo cáo kiểm thử và Worklog.

## 5. Kết quả kiểm thử PySpark và dữ liệu

Kết quả kiểm thử:

- Kiểm thử dữ liệu nguồn: PASS.
- Kiểm thử PySpark gốc: PASS.
- Kiểm thử PySpark tối ưu: PASS.
- Kiểm thử tương đương dữ liệu: 12/12 PASS.
- Tổng số kiểm thử trong báo cáo của Tiến: 43/43 PASS.

### Kết quả chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Input records | 10.100 |
| Duplicates removed | 100 |
| Records after deduplication | 10.000 |
| Invalid records removed | 133 |
| Output records | 9.867 |
| Unique orders | 9.867 |
| Retention rate | 97,69% |
| Partitions | 12 |

Kết quả đối chiếu giữa phiên bản gốc và phiên bản tối ưu cho thấy dữ liệu đầu ra tương đương về số lượng bản ghi, nội dung và cấu trúc dữ liệu.

## 6. Kết quả triển khai Workflow

**Workflow:** `retail-etl-workflow`

Quy trình:

Raw Crawler → ETL Job → Curated Crawler.

Kết quả kiểm thử:

- Hai lần chạy Workflow thủ công: COMPLETED.
- Một lần chạy theo lịch: COMPLETED.
- Tổng số tác vụ thành công trong lần chạy theo lịch: 3/3.
- Số tác vụ thất bại: 0.

### Kết quả Scheduled Workflow

- Lịch dự kiến: 00:30 ngày 22/12/2026 (giờ Việt Nam).
- Thời điểm bắt đầu: 00:30:09.137.
- Thời điểm kết thúc: 00:34:39.703.
- Thời gian thực thi: 270,566 giây.
- Trạng thái: COMPLETED.

Minh chứng:

![Scheduled Workflow](../evidence/vinh/44-scheduled-workflow-execution.png)

## 7. Kết quả tối ưu Parquet

Nhóm tiến hành so sánh dữ liệu Parquet trước và sau khi tối ưu.

Các chỉ tiêu được kiểm tra:

- Số lượng bản ghi đầu ra.
- Số lượng file Parquet.
- Tổng dung lượng lưu trữ.
- Số lượng partition.
- Tính tương đương của dữ liệu.

Kết quả xác nhận:

- Dữ liệu đầu ra: 9.867 bản ghi.
- Số lượng file giảm 87,50%.
- Dung lượng lưu trữ giảm 64,46%.
- Dữ liệu đầu ra vẫn đảm bảo tính tương đương.

Các kết quả được trình bày chi tiết trong báo cáo T04.

## 8. Tổng hợp chi phí vận hành AWS

Nhóm sử dụng AWS Cost Explorer để thống kê chi phí trong khoảng thời gian từ ngày 20/12/2026 đến 22/12/2026 tại Region `us-east-1`.

### 8.1. Chi phí theo dịch vụ

| Dịch vụ | Chi phí (USD) |
|---|---:|
| AWS Glue | 0.37810608 |
| Amazon S3 | 0.00661320 |
| Amazon CloudWatch | 0.02384940 |
| AWS CloudShell | 0 |
| **Tổng cộng** | **0.40856868** |

### 8.2. Phân tích chi phí AWS Glue

| Thành phần | Chi phí (USD) |
|---|---:|
| Glue Crawler DPU-Hour | 0.23803956 |
| Glue ETL DPU-Hour | 0.14006652 |
| Glue Catalog Request | 0 |
| Glue Catalog Storage | 0 |
| **Tổng cộng** | **0.37810608** |

### 8.3. Đánh giá chi phí

- AWS Glue chiếm phần lớn chi phí vận hành.
- Chi phí Crawler cao hơn chi phí ETL Job.
- Amazon S3 có chi phí thấp do dung lượng dữ liệu thử nghiệm còn nhỏ.
- Amazon CloudWatch phát sinh chi phí cho hoạt động giám sát và lưu trữ log.
- Tổng chi phí ghi nhận khoảng 0,41 USD.

Dữ liệu Cost Explorer tại thời điểm truy vấn có trạng thái `Estimated = True`, vì vậy chi phí có thể tiếp tục được điều chỉnh.

## 9. Bảo mật và giám sát

Các hạng mục đã kiểm tra:

- Amazon S3 Block Public Access.
- Mã hóa dữ liệu SSE-S3.
- IAM Role LabRole.
- CloudWatch Log Groups.
- Giám sát hoạt động Glue Job.
- Theo dõi Runtime và DPU Consumption.

### Quản lý Tag

Hai Glue Job đã được gắn và xác minh thành công ba Tag:

| Key | Value |
|---|---|
| Project | AWS-Glue-ETL-Project |
| Owner | 24110066-24110061 |
| Environment | Week3 |

Các Job:

- `retail-csv-to-parquet`
- `retail-csv-to-parquet-optimized`

## 10. Infrastructure as Code

Nhóm xây dựng CloudFormation template tại:

`tuan_3/infra/glue-workflow.yaml`

Template mô tả:

- AWS Glue Workflow.
- Scheduled Trigger.
- Conditional Trigger cho Raw Crawler.
- Conditional Trigger cho Curated Crawler.

Kết quả kiểm tra:

| Hạng mục | Kết quả |
|---|---|
| cfn-lint | PASS |
| CloudFormation validate-template | PASS |
| CloudFormation Stack Deployment | Chưa thực hiện |

Lưu ý: Template đã được kiểm tra cú pháp và cấu trúc nhưng chưa triển khai thành CloudFormation Stack thực tế.

## 11. Worklog và thời gian thực tế

Thời gian làm việc được ghi nhận trong `worklog.csv`, dựa trên các mốc START, PAUSE, RESUME và END từ PowerShell.

| Thành viên | MSSV | Thời gian thực tế ghi nhận |
|---|---|---:|
| Nguyễn Hữu Vinh | 24110066 | 3,847779 giờ |
| Trần Nguyễn Tân Tiến | 24110061 | 2,125277 giờ |

Các giá trị được tổng hợp từ Worklog hiện tại. Không tự suy diễn thời gian từ số lượng commit, ảnh minh chứng hoặc thời gian chờ.

Việc đáp ứng yêu cầu tối thiểu 8 giờ thực tế mỗi thành viên cần được đối chiếu với quy định của giảng viên trước khi nghiệm thu.

## 12. Minh chứng

Minh chứng được tổ chức riêng theo từng thành viên:

- Nguyễn Hữu Vinh: `tuan_3/evidence/vinh/`
- Trần Nguyễn Tân Tiến: `tuan_3/evidence/tien/`

Các minh chứng bao gồm:

- Ảnh cấu hình môi trường AWS.
- Ảnh cấu hình S3 và Glue.
- Kết quả kiểm thử PySpark.
- Kết quả truy vấn Athena.
- Kết quả Workflow và Trigger.
- Kết quả bảo mật và CloudWatch.
- Kết quả CloudFormation validation.
- Kết quả kiểm tra Tag.
- Kết quả thống kê chi phí AWS.

Báo cáo chi tiết được lưu trong thư mục `tuan_3/docs/`.

## 13. Công việc bàn giao

Các nội dung kỹ thuật chính của tuần 3 đã được triển khai và kiểm thử.

Những công việc cần hoàn thiện trước khi nghiệm thu:

- Kiểm tra lại toàn bộ đường dẫn minh chứng.
- Đối chiếu Worklog với yêu cầu thời gian thực tế của giảng viên.
- Kiểm tra commit cuối cùng của hai thành viên.
- Lưu minh chứng Cost Explorer và Tag vào repository.
- Kiểm tra trạng thái tài nguyên AWS trước khi cleanup.
- Hoàn thiện việc cleanup sau khi đã lưu đủ dữ liệu và minh chứng.

## 14. Kế hoạch tuần 4

- Kiểm thử tổng thể hệ thống.
- Đánh giá hiệu suất và chi phí.
- Hoàn thiện báo cáo cuối kỳ.
- Chuẩn bị nội dung demo.
- Chuẩn bị video trình bày.
- Kiểm tra và cleanup tài nguyên AWS.

## 15. Công cụ AI hỗ trợ

ChatGPT được sử dụng để hỗ trợ:

- Hướng dẫn triển khai AWS.
- Xây dựng và kiểm tra mã nguồn.
- Hỗ trợ viết các câu lệnh AWS CLI.
- Xây dựng kiểm thử.
- Phân tích kết quả xử lý dữ liệu.
- Hỗ trợ tổng hợp và trình bày báo cáo.

Các thành viên chịu trách nhiệm kiểm chứng kết quả trên môi trường AWS thực tế.

## 16. Kết luận

Trong tuần 3, nhóm đã hoàn thành các hạng mục kỹ thuật trọng tâm gồm tích hợp quy trình ETL, xây dựng AWS Glue Workflow, cấu hình Trigger và Scheduled Trigger, kiểm thử dữ liệu, tối ưu Parquet, kiểm tra bảo mật và giám sát hệ thống.

Scheduled Workflow đã thực thi thành công theo lịch với 3/3 tác vụ hoàn thành.

Nhóm cũng đã xây dựng CloudFormation template, kiểm tra cấu hình và tổng hợp chi phí vận hành AWS thông qua Cost Explorer.

Các minh chứng và báo cáo được tổ chức riêng theo từng thành viên nhằm thuận tiện cho việc kiểm tra, đối chiếu và nghiệm thu.

Những công việc còn lại tập trung vào xác nhận Worklog, kiểm tra repository lần cuối và cleanup tài nguyên AWS theo quy định phòng Lab.


## AWS Cleanup và quản lý tài nguyên sau kiểm thử

Sau khi hoàn thành kiểm thử tích hợp và xác minh Scheduled Workflow, nhóm tiến hành cleanup các tài nguyên AWS Glue để tránh phát sinh chi phí không cần thiết.

Các tài nguyên đã xóa:

- 03 Glue Triggers.
- 01 Glue Workflow.
- 02 Glue Crawlers.
- 02 Glue Jobs (bản gốc và bản tối ưu).

Kết quả xác minh sau cleanup:

| Tài nguyên | Kết quả |
|---|---|
| Glue Jobs | Không còn |
| Glue Crawlers | Không còn |
| Glue Workflows | Không còn |
| Glue Triggers | Không còn |

Nhóm giữ lại S3 Bucket chứa dữ liệu CSV, Parquet và các tài liệu cần thiết. CloudWatch Logs được giữ lại để phục vụ đối chiếu kết quả kiểm thử.

Minh chứng cleanup: `evidence/vinh/72-aws-glue-cleanup-completed.webp`.

Việc cleanup được thực hiện sau khi toàn bộ kết quả kiểm thử cần thiết đã được ghi nhận.