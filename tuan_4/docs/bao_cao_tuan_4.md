# BÁO CÁO TUẦN 4
# KIỂM THỬ, TỐI ƯU VÀ HOÀN THIỆN ETL PIPELINE WITH AWS GLUE

## 1. Thông tin đề tài

- **Tên đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet
- **Nhóm:** Data & Analytics
- **Môn học:** Cloud Computing
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng
- **Học kỳ:** HK1 năm học 2026–2027
- **AWS Region:** us-east-1

### Thành viên

| STT | MSSV | Họ và tên |
|---|---|---|
| 1 | 24110066 | Nguyễn Hữu Vinh |
| 2 | 24110061 | Trần Nguyễn Tân Tiến |

## 2. Mục tiêu Tuần 4

Tuần 4 tập trung hoàn thiện và đánh giá toàn bộ hệ thống ETL đã xây dựng trong các tuần trước.

Các mục tiêu chính:

- Kiểm tra môi trường phát triển và cấu hình AWS.
- Kiểm thử chất lượng dữ liệu đầu vào bằng PySpark.
- Xác thực kết quả ETL bằng Amazon Athena.
- So sánh hiệu suất giữa Baseline và Optimized Glue Job.
- Tự động hóa quy trình ETL bằng AWS Glue Workflow.
- Triển khai hạ tầng bằng AWS CloudFormation.
- Kiểm tra IAM, S3, Glue Data Catalog và CloudWatch.
- Sao lưu dữ liệu, dọn dẹp tài nguyên AWS và hoàn thiện tài liệu bàn giao.

## 3. Nội dung thực hiện

### 3.1. Kiểm tra môi trường và repository

- Kiểm tra cấu trúc repository GitHub.
- Xác nhận môi trường Python và PySpark.
- Kiểm tra AWS CLI và thông tin tài khoản.
- Xác nhận Region triển khai là us-east-1.
- Kiểm tra các tài nguyên AWS hiện có.

### 3.2. Kiểm thử quy trình ETL bằng PySpark

- Kiểm tra dữ liệu CSV đầu vào.
- Kiểm tra các trường dữ liệu không hợp lệ.
- Kiểm thử Glue Job Baseline.
- Kiểm thử Glue Job Optimized.
- So sánh dữ liệu đầu ra của hai phiên bản.
- Xác nhận dữ liệu Parquet được tạo thành công.

Kết quả: 43 bài kiểm thử PySpark thành công.

### 3.3. Xác thực dữ liệu bằng Amazon Athena

Thực hiện truy vấn SQL để:

- Kiểm tra tổng số bản ghi.
- Phát hiện dữ liệu trùng lặp.
- Kiểm tra dữ liệu không hợp lệ.
- Kiểm tra tổng doanh thu.
- Kiểm tra dữ liệu phân vùng theo năm và tháng.
- Kiểm tra dữ liệu sau thời gian lưu trữ.

Kết quả: 7 truy vấn kiểm tra Athena thành công.

### 3.4. Tối ưu hiệu suất ETL

So sánh hai Glue Job:

| Tiêu chí | Baseline | Optimized |
|---|---:|---:|
| Trạng thái | SUCCEEDED | SUCCEEDED |
| Thời gian chạy | 99 giây | 88 giây |
| DPU-seconds | 199 | 177 |
| Worker Type | G.1X | G.1X |
| Số Workers | 2 | 2 |

Kết quả:
- Thời gian chạy giảm khoảng 11,11%.
- DPU-seconds giảm khoảng 11,06%.
- Hai phiên bản cho kết quả dữ liệu tương đương theo các truy vấn kiểm tra.

### 3.5. Tự động hóa bằng AWS Glue Workflow

Sử dụng AWS CloudFormation để triển khai:

- Glue Workflow.
- Scheduled Trigger.
- Conditional Trigger cho Raw Crawler.
- Conditional Trigger cho Glue ETL Job.
- Conditional Trigger cho Curated Crawler.

Kết quả kiểm thử:

- CloudFormation Stack: CREATE_COMPLETE.
- Workflow: retail-etl-workflow.
- Max Concurrent Runs: 1.
- Workflow Run: COMPLETED.
- Tổng số hành động: 3.
- Thành công: 3.
- Thất bại: 0.

### 3.6. Kiểm tra bảo mật và giám sát

Thực hiện kiểm tra:

- IAM Role LabRole.
- Cấu hình Glue Jobs và Crawlers.
- S3 Block Public Access.
- S3 Server-Side Encryption AES256.
- Resource Tags.
- Glue Data Catalog.
- Athena Workgroup.
- CloudWatch Log Groups.
- Lịch sử chạy Glue Job và DPU-seconds.

Kết quả: Các cấu hình và tài nguyên được kiểm tra, xuất dữ liệu phục vụ báo cáo.

### 3.7. Sao lưu và dọn dẹp tài nguyên AWS

- Sao lưu dữ liệu S3 trước khi xóa.
- Sao lưu thông tin tài nguyên AWS.
- Xóa CloudFormation Workflow Stack.
- Xóa Glue Jobs và Crawlers theo kế hoạch Cleanup.
- Xóa các bảng và Glue Database.
- Xóa S3 Bucket sau khi hoàn thành sao lưu.
- Kiểm tra lại trạng thái tài nguyên sau Cleanup.

Dữ liệu sao lưu được lưu trong repository tại thư mục results.

## 4. Kết quả đạt được

| STT | Nội dung | Kết quả |
|---|---|---|
| 1 | Kiểm thử PySpark | 43 bài thành công |
| 2 | Kiểm tra Athena | 7 truy vấn thành công |
| 3 | Tối ưu ETL | Giảm thời gian và DPU |
| 4 | Workflow | 3/3 hành động thành công |
| 5 | CloudFormation | Triển khai thành công |
| 6 | Kiểm tra bảo mật | Hoàn thành xác thực |
| 7 | Sao lưu và Cleanup | Hoàn thành |
| 8 | Báo cáo và minh chứng | Đã tổng hợp |

## 5. Tổ chức lưu trữ tài liệu

```text
tuan_4/
├── README.md
├── docs/
├── evidence/
│   ├── tien/
│   └── vinh/
├── infra/
├── results/
│   ├── tien/
│   └── vinh/
└── sql/
```

Các tài liệu Markdown chứa nội dung báo cáo, ảnh minh chứng lưu trong evidence, dữ liệu kiểm thử và kết quả AWS được lưu trong results.

## 6. Khó khăn và hướng xử lý

**Khó khăn:**
- Việc kiểm tra và khôi phục tài nguyên AWS cần đối chiếu nhiều cấu hình.
- Cần đảm bảo dữ liệu Baseline và Optimized tương đương.
- Việc triển khai Workflow yêu cầu các Trigger được cấu hình đúng điều kiện.
- Cần sao lưu dữ liệu trước khi thực hiện Cleanup để tránh mất dữ liệu.

**Hướng xử lý:**
- Sử dụng AWS CLI để kiểm tra trực tiếp tài nguyên.
- Sử dụng PySpark và Athena để đối chiếu kết quả.
- Sử dụng CloudFormation để quản lý Workflow.
- Xuất dữ liệu JSON, TXT và lưu ảnh minh chứng.
- Kiểm tra lại tài nguyên sau khi dọn dẹp.

## 7. Tổng hợp thời gian làm việc

Thời gian làm việc được tổng hợp từ nhật ký START, END và PAUSE/RESUME của từng thành viên.

| Thành viên | MSSV | Số công việc | Thời gian thực tế |
|---|---|---:|---:|
| Nguyễn Hữu Vinh | 24110066 | 5 | 02:04:33 |
| Trần Nguyễn Tân Tiến | 24110061 | 8 | 02:23:53 |
| **Tổng cộng** | | **13** | **04:28:26** |

Thời gian được tính dựa trên các phiên làm việc đã ghi nhận, không bao gồm thời gian tạm dừng.

Chi tiết từng công việc được lưu trong file `worklog.csv`.

Lưu ý: Thời gian trên là thời gian được ghi nhận trong nhật ký hiện có, không đại diện cho toàn bộ thời gian nghiên cứu và làm dự án nếu có những phiên chưa được ghi nhận.

Tuần 4 đã hoàn thành các nội dung kiểm thử, xác thực dữ liệu, tối ưu hóa ETL, triển khai tự động hóa, kiểm tra bảo mật và dọn dẹp tài nguyên AWS.

Kết quả cho thấy quy trình ETL có thể chuyển đổi dữ liệu CSV sang Parquet, hỗ trợ phân vùng dữ liệu, truy vấn bằng Athena và cải thiện thời gian xử lý thông qua tối ưu hóa.

Các báo cáo, dữ liệu kiểm thử và ảnh minh chứng đã được lưu trữ trong repository GitHub để phục vụ đánh giá và bàn giao dự án.

**Lưu ý:** Worklog chi tiết của hai thành viên được tổng hợp trong tài liệu phân công và nhật ký làm việc riêng.

---

**ĐẠI DIỆN NHÓM**

Nguyễn Hữu Vinh – 24110066

Trần Nguyễn Tân Tiến – 24110061


## 8. Tổng hợp SHA commit từng nhiệm vụ

### Nguyễn Hữu Vinh – 24110066

| Mã | Nội dung | Commit SHA |
|---|---|---|
| V01 | Kiểm tra môi trường AWS | [b245170](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/b2451705133d3e2b8ab80ea0631d44c00118d14a) |
| V02 | Khôi phục Glue Jobs, Crawlers và Tags | [d18ad73](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/d18ad734d70c4aa7ced052e214b46aa9d2287622) |
| V03 | Triển khai CloudFormation và Workflow | [a1fff50](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/a1fff502d8132073b6f16548cb5dc68c8b4758fc) |
| V04 | Kiểm thử tổng thể và tối ưu chi phí | [efdbb09](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/efdbb09ac170997302d015cec2b789db9c4f8aac) |
| V05 | Sao lưu và Cleanup AWS | [7ccf90b](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/7ccf90b008c3c72a85685be4dae885e57cf6ea04) |

### Trần Nguyễn Tân Tiến – 24110061

| Mã | Nội dung | Commit SHA |
|---|---|---|
| T01 | Kiểm tra repository và môi trường | [c76dd41](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/c76dd41d526813ae4c6acb94af406235ad80d71e) |
| T02 | Kiểm thử PySpark | [ff65895](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/ff65895eb8f87d5b1c919b1c1f5acb70af2e3378) |
| T03 | Kiểm thử Athena | [352730a](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/352730aacd61c3eb8819a749c674047cf9855bc8) |
| T04 | Kiểm thử tối ưu ETL | [1cffba1](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/1cffba10295e8b37285b4ce18605668dc6da005c) |
| T05 | Xác minh Workflow và CloudFormation | [6f2af9b](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/6f2af9b3af6e9d5684ea89b37da6e593c0dbfddf) |
| T06 | Kiểm tra bảo mật và giám sát | [c4c7e78](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/c4c7e7807da860e7365a7a95a4a91e9c5d2d927a) |
| T07 | CloudFormation Cleanup | [79948e7](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/79948e784d9bf7b2477adf08cae0895746f373be) |
| T08 | Tổng hợp kiểm thử và bàn giao | [dbee5d5](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/dbee5d5a962849c2ccf2e8f513adfea637d9b944) |

## 9. Tổng hợp kết quả chất lượng dữ liệu

| Chỉ tiêu | Kết quả |
|---|---:|
| Tổng bản ghi đầu vào | 10100 |
| Bản ghi trùng lặp đã loại bỏ | 100 |
| Bản ghi không hợp lệ đã loại bỏ | 133 |
| Tổng bản ghi bị loại bỏ | 233 |
| Số trường được chuẩn hóa khoảng trắng | 40 |
| Bản ghi đầu ra | 9867 |
| Mã đơn hàng duy nhất | 9867 |
| Tỷ lệ giữ lại dữ liệu | 97,69% |
| Partition | 12 |
| Kiểm thử PySpark | 43/43 PASS |

Hai phiên bản Baseline và Optimized có kết quả dữ liệu tương đương khi đối chiếu toàn bộ bản ghi bằng Amazon Athena.

## 10. Tối ưu hiệu suất và chi phí

| Chỉ tiêu | Baseline | Optimized | Mức giảm |
|---|---:|---:|---:|
| Runtime (giây) | 99 | 88 | 11,11% |
| DPU-seconds | 199 | 177 | 11,06% |
| Số file Parquet | 96 | 12 | 87,50% |
| Dung lượng (bytes) | 383138 | 136181 | 64,46% |
| Chi phí ETL ước tính (USD) | 0,024322 | 0,021633 | 11,06% |

Kỹ thuật coalesce(1) giúp giảm số lượng file Parquet nhỏ trong bộ dữ liệu thử nghiệm. Kết quả Runtime và DPU được ghi nhận từ hai lần chạy thực tế, không đại diện cho mọi khối lượng dữ liệu.

### Ngân sách AWS Learner Lab

- Ngân sách được cấp: 50 USD.
- Ngân sách đã sử dụng tại thời điểm V04: 0,60 USD.
- Ngân sách còn lại tại thời điểm V04: 49,40 USD.
- Tỷ lệ sử dụng: 1,20%.

AWS Cost Explorer bị giới hạn quyền truy cập. Chi phí ETL được ước tính theo DPU-seconds và đơn giá tham chiếu 0,44 USD/DPU-hour.

Số liệu 0,60 USD là ngân sách đã sử dụng tại thời điểm kiểm tra, không phải chi phí cuối cùng đã xác nhận sau End Lab.

Minh chứng:

- [Ngân sách Learner Lab](../evidence/vinh/31-learner-lab-budget-verification.png)
- [Cost Explorer Access Denied](../evidence/vinh/32-cost-explorer-access-denied.png)
- [Báo cáo tối ưu](performance-cost-optimization.md)

## 11. CloudFormation và Cleanup

CloudFormation Stack retail-etl-week4-stack đã được triển khai thành công trên AWS Learner Lab tại Region us-east-1.

Workflow tự động chạy theo lịch và hoàn thành 3/3 tác vụ.

Sau khi hoàn thành kiểm thử, nhóm đã xóa CloudFormation Stack, Workflow, Trigger, Glue Jobs, Crawlers, Glue Database và S3 Bucket thuộc dự án.

Dữ liệu đã được sao lưu trước khi xóa tài nguyên.

Minh chứng:

- [CloudFormation Template](../infra/glue-workflow.yaml)
- [Stack CREATE_COMPLETE](../evidence/vinh/09-cloudformation-stack-create-complete.png)
- [Scheduled Workflow Execution](../evidence/vinh/13-cloudformation-scheduled-workflow-run.png)
- [CloudFormation Cleanup](../evidence/tien/39-cloudformation-stack-cleanup.png)
- [Final AWS Cleanup](../evidence/vinh/38-final-aws-resource-cleanup.png)
- [Backup dữ liệu](../results/vinh/V05/)

Trạng thái CloudWatch Logs sau Cleanup cuối kỳ cần được xác minh riêng.

## 12. Khai báo sử dụng công cụ AI

Công cụ sử dụng: ChatGPT.

AI được sử dụng để hỗ trợ:

- Tham khảo và thiết kế kiến trúc AWS Glue ETL.
- Xây dựng, kiểm tra và xử lý lỗi mã nguồn PySpark.
- Xây dựng truy vấn SQL kiểm thử.
- Hướng dẫn thao tác AWS CLI.
- Hỗ trợ xây dựng CloudFormation Template.
- Phân tích hiệu suất, Runtime và DPU.
- Tổng hợp báo cáo và Worklog.

Hai sinh viên trực tiếp triển khai tài nguyên, chạy Glue Jobs, Crawlers, Workflow, thực hiện kiểm thử, xác minh kết quả, chụp minh chứng, sao lưu và Cleanup trên AWS Learner Lab.

Các thành viên chịu trách nhiệm kiểm chứng và giải thích các đoạn mã nguồn, cấu hình và kết quả thực nghiệm.

## 13. Kết luận

Tuần 4 đã hoàn thành các mục tiêu kỹ thuật về kiểm thử tổng thể, tối ưu ETL, triển khai Infrastructure as Code, tự động hóa Workflow, kiểm tra bảo mật và Cleanup các tài nguyên chính của dự án.

Các nhiệm vụ đều có commit SHA, báo cáo và minh chứng tương ứng trên GitHub.

Báo cáo tổng kết dự án: [Báo cáo cuối kỳ](bao_cao_cuoi_ky.md).


