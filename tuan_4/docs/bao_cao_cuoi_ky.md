# BÁO CÁO TỔNG KẾT ĐỀ TÀI CLOUD COMPUTING

## ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet

**Giảng viên hướng dẫn:** Huỳnh Xuân Phụng

**Nhóm:** Data & Analytics

**Học kỳ:** HK1 – Năm học 2026–2027

## 1. Thành viên thực hiện

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – AWS Infrastructure, ETL và Automation |
| 24110061 | Trần Nguyễn Tân Tiến | Data & Analytics, Testing và Validation |

## 2. Giới thiệu đề tài

Đề tài xây dựng quy trình ETL xử lý dữ liệu bán hàng bằng AWS Glue và PySpark, chuyển đổi dữ liệu từ CSV sang Parquet nhằm nâng cao chất lượng dữ liệu, tối ưu lưu trữ và hỗ trợ truy vấn phân tích.

Hệ thống được triển khai trên AWS Academy Learner Lab tại Region us-east-1, sử dụng IAM LabRole có sẵn.

## 3. Kiến trúc hệ thống

![Kiến trúc ETL Pipeline](../../tuan_3/diagrams/week3-architecture.png)

Các dịch vụ chính:

- Amazon S3: Lưu trữ dữ liệu CSV, Parquet và mã nguồn.
- AWS Glue Crawler: Khám phá cấu trúc dữ liệu và cập nhật metadata.
- AWS Glue Job: Thực hiện ETL bằng PySpark.
- Glue Data Catalog: Quản lý bảng và phân vùng.
- Amazon Athena: Truy vấn và xác thực dữ liệu.
- AWS Glue Workflow và Trigger: Điều phối, tự động hóa quy trình.
- Amazon CloudWatch: Giám sát và theo dõi nhật ký.
- AWS CloudFormation: Triển khai Workflow và Trigger bằng Infrastructure as Code.

## 4. Tiến độ thực hiện trong 4 tuần

### Tuần 1 – Nghiên cứu và thiết lập nền tảng

Nhóm nghiên cứu các dịch vụ AWS, thiết kế kiến trúc ETL, xây dựng bộ dữ liệu bán hàng 10.100 bản ghi, thiết lập S3 Bucket, Glue Database, IAM LabRole và cấu hình bảo mật.

[Báo cáo tuần 1](../../tuan_1/docs/bao_cao_tuan_1.md)

### Tuần 2 – Triển khai chức năng ETL cốt lõi

Nhóm xây dựng Glue Job bằng PySpark để làm sạch dữ liệu, loại bỏ bản ghi trùng lặp và không hợp lệ, tính thành tiền, phân vùng theo năm và tháng, chuyển đổi CSV sang Parquet.

Thực hiện Crawler, Glue Data Catalog, kiểm thử dữ liệu bằng Athena và giám sát bằng CloudWatch.

[Báo cáo tuần 2](../../tuan_2/docs/bao_cao_tuan_2.md)

### Tuần 3 – Tích hợp và tự động hóa

Nhóm xây dựng Glue Workflow với luồng Raw Crawler → Glue Job → Curated Crawler, cấu hình Scheduled Trigger và Conditional Triggers.

Thực hiện kiểm tra bảo mật, giám sát, xây dựng CloudFormation Template và thử nghiệm tối ưu dữ liệu Parquet.

[Báo cáo tuần 3](../../tuan_3/docs/bao_cao_tuan_3.md)

### Tuần 4 – Kiểm thử tổng thể và hoàn thiện

Nhóm triển khai CloudFormation Stack thực tế, xác minh Workflow chạy theo lịch, thực hiện kiểm thử PySpark và Athena, đánh giá tối ưu hiệu suất, chi phí, sao lưu dữ liệu và Cleanup.

[Báo cáo tuần 4 và SHA từng nhiệm vụ](bao_cao_tuan_4.md)

## 5. Kết quả đạt được

| Chỉ tiêu | Kết quả |
|---|---:|
| Dữ liệu CSV đầu vào | 10.100 bản ghi |
| Bản ghi trùng lặp đã loại bỏ | 100 |
| Bản ghi không hợp lệ đã loại bỏ | 133 |
| Dữ liệu Parquet đầu ra | 9.867 bản ghi |
| Tỷ lệ giữ lại dữ liệu | 97,69% |
| Số partition | 12 |
| Kiểm thử PySpark | 43/43 PASS |
| Kiểm thử Athena của T03 tuần 4 | 7 truy vấn thành công |
| CloudFormation Stack | CREATE_COMPLETE |
| Workflow Execution | COMPLETED |
| Workflow Actions | 3/3 thành công |

## 6. Đánh giá hiệu suất

| Chỉ tiêu | Baseline | Optimized |
|---|---:|---:|
| Runtime | 99 giây | 88 giây |
| DPU-seconds | 199 | 177 |
| Số file Parquet | 96 | 12 |
| Dung lượng lưu trữ | 383138 bytes | 136181 bytes |
| Số bản ghi | 9867 | 9867 |

Kết quả thực nghiệm cho thấy phiên bản tối ưu giảm 87,50% số lượng file Parquet, giảm 64,46% dung lượng lưu trữ và giữ nguyên kết quả dữ liệu.

Runtime và DPU-seconds giảm lần lượt 11,11% và 11,06% trong lần chạy được đối chiếu.

## 7. Quản lý chi phí

Ngân sách AWS Academy Learner Lab được cấp là 50 USD.

Tại thời điểm kiểm tra V04 tuần 4, ngân sách đã sử dụng là 0,60 USD, tương đương 1,20% ngân sách.

Do giới hạn quyền truy cập Cost Explorer, nhóm phân biệt rõ chi phí ETL ước tính từ DPU-seconds với chi phí thực tế của tài khoản.

Chi phí ETL ước tính của hai lần chạy Baseline và Optimized được đối chiếu lần lượt là 0,024322 USD và 0,021633 USD.

Số liệu ngân sách cuối cùng cần được xác nhận theo lần kiểm tra sau Cleanup và End Lab.

[Báo cáo chi phí và tối ưu](performance-cost-optimization.md)

## 8. Bảo mật và quản lý tài nguyên

- Sử dụng IAM LabRole có sẵn.
- Bật S3 Block Public Access.
- Sử dụng mã hóa SSE-S3.
- Gắn thẻ Project và Owner.
- Giới hạn Glue Job concurrency là 1.
- Sử dụng Glue 5.0 với 2 workers G.1X.
- Giám sát thực thi bằng CloudWatch.
- Không sử dụng EC2 hoặc EBS trong kiến trúc của đề tài.

## 9. Cleanup và bàn giao

Nhóm đã xóa CloudFormation Stack, Glue Workflow, Trigger, Glue Jobs, Crawlers, Glue Database và S3 Bucket thuộc dự án.

Dữ liệu CSV, Parquet, mã nguồn và kết quả truy vấn đã được sao lưu trước khi xóa tài nguyên.

- [Minh chứng Cleanup](../evidence/vinh/38-final-aws-resource-cleanup.png)
- [Bản sao lưu dữ liệu](../results/vinh/V05/)
- [CloudFormation Cleanup](T07-cloudformation-cleanup.md)
- [Báo cáo Final Cleanup](final-resource-cleanup.md)

## 10. Worklog và phân công

- [Worklog tuần 1](../../tuan_1/docs/worklog.csv)
- [Worklog tuần 2](../../tuan_2/docs/worklog.csv)
- [Worklog tuần 3](../../tuan_3/docs/worklog.csv)
- [Worklog tuần 4](worklog.csv)
- [Phân công tuần 4](phan_cong_cong_viec.md)

Thời gian thực tế được ghi nhận theo từng thành viên và từng nhiệm vụ. Các khoảng thời gian chưa được ghi nhận cần được sinh viên xác nhận riêng.

## 11. Công cụ AI hỗ trợ

Nhóm sử dụng OpenAI Codex (GPT-6.2 Thinking) và ChatGPT để hỗ trợ tham khảo kiến trúc AWS, rà soát mã PySpark, đề xuất truy vấn Athena SQL, rà soát mẫu CloudFormation, phân tích lỗi và biên tập báo cáo. Hai thành viên trực tiếp triển khai, kiểm thử, đối chiếu kết quả và thu thập minh chứng trên AWS Learner Lab. Hai thành viên chịu trách nhiệm giải thích mã nguồn và cấu hình khi phản biện.

## 12. Tài liệu và mã nguồn

- [GitHub Repository](https://github.com/24110066-hue/AWS-Glue-ETL-Project)
- [Mã nguồn ETL Baseline](../../tuan_2/scripts/glue_etl.py)
- [Mã nguồn ETL Optimized](../../tuan_3/scripts/glue_etl_optimized.py)
- [CloudFormation Template](../infra/glue-workflow.yaml)
- [Sơ đồ kiến trúc Draw.io](../../tuan_3/diagrams/week3-architecture.drawio)
- [Minh chứng Nguyễn Hữu Vinh](../evidence/vinh/)
- [Minh chứng Trần Nguyễn Tân Tiến](../evidence/tien/)

## 13. Video demo

Video demo trình bày kiến trúc, mã nguồn ETL, quá trình triển khai AWS, Workflow, kết quả kiểm thử, tối ưu hiệu suất và Cleanup.

Liên kết video: Cập nhật sau khi hoàn thành quay và tải video lên.

Thời lượng tối đa: 10 phút.

## 14. Kết luận

Qua 4 tuần thực hiện, nhóm đã xây dựng được quy trình ETL sử dụng AWS Glue và PySpark để chuyển đổi dữ liệu CSV sang Parquet, kết hợp các dịch vụ AWS nhằm tự động hóa, quản lý metadata, truy vấn dữ liệu, giám sát và kiểm soát chi phí.

Hệ thống đã được triển khai và kiểm thử thực tế trên AWS Academy Learner Lab. Các kết quả cho thấy dữ liệu đầu ra đáp ứng yêu cầu chất lượng và có thể được tối ưu nhằm giảm số lượng file và dung lượng lưu trữ.

Đề tài giúp nhóm tiếp cận quy trình Data Engineering trên nền tảng điện toán đám mây, đồng thời nâng cao kỹ năng triển khai hạ tầng, lập trình xử lý dữ liệu và kiểm thử hệ thống.
