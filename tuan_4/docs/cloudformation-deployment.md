# V03 – Triển khai CloudFormation Stack và kiểm thử Workflow tự động

## 1. Thông tin thực hiện

- Sinh viên: Nguyễn Hữu Vinh
- MSSV: 24110066
- Ngày thực hiện: 27/12/2026
- AWS Account ID: 895744494442
- Region: us-east-1
- IAM Role: LabRole
- Stack Name: retail-etl-week4-stack

## 2. Mục tiêu

Triển khai thực tế template Infrastructure as Code (IaC) đã xây dựng ở tuần 3 bằng AWS CloudFormation.

Tự động hóa quy trình ETL từ CSV sang Parquet thông qua AWS Glue Workflow, kiểm tra khả năng thực thi theo lịch, ghi nhận runtime, DPU và kết quả đầu ra.

## 3. Chuẩn bị triển khai

- Sao chép template glue-workflow.yaml từ tuần 3 sang tuần 4.
- Upload template lên AWS CloudShell.
- Kiểm tra tính hợp lệ bằng CloudFormation Validate Template.
- Xác minh hai Glue Jobs và hai Crawlers đã được khôi phục ở V02.
- Kiểm tra không có Workflow và Trigger trùng tên.
- Truyền tham số ScheduleExpression mới khi triển khai Stack.

Lịch chạy thực tế:

- Cron Expression: cron(09 11 27 12 ? 2026)
- Thời gian UTC: 11:09 ngày 27/12/2026.
- Thời gian Việt Nam: 18:09 ngày 27/12/2026.

## 4. Kết quả triển khai CloudFormation

CloudFormation Stack được triển khai thành công với trạng thái CREATE_COMPLETE.

| Tài nguyên | Loại | Trạng thái |
|---|---|---|
| retail-etl-workflow | AWS::Glue::Workflow | CREATE_COMPLETE |
| retail-scheduled-trigger | AWS::Glue::Trigger | CREATE_COMPLETE |
| retail-etl-trigger | AWS::Glue::Trigger | CREATE_COMPLETE |
| retail-curated-trigger | AWS::Glue::Trigger | CREATE_COMPLETE |

Cả ba Trigger được xác nhận ở trạng thái ACTIVATED trước thời điểm chạy theo lịch.

Workflow có Max Concurrent Runs bằng 1 và gồm 6 Nodes: 3 Triggers, 2 Crawlers và 1 Glue Job.

## 5. Quy trình hoạt động

Scheduled Trigger → Raw Crawler → ETL Trigger → Glue Job PySpark → Curated Trigger → Curated Crawler.

Raw Crawler cập nhật metadata của dữ liệu CSV trong Glue Data Catalog.

Glue Job thực hiện đọc, làm sạch, loại bỏ dữ liệu trùng lặp, xử lý dữ liệu không hợp lệ và chuyển đổi CSV sang Parquet có phân vùng.

Curated Crawler cập nhật metadata của dữ liệu đầu ra phục vụ truy vấn Athena.

## 6. Kết quả thực thi Workflow

| Thông số | Kết quả |
|---|---|
| Workflow Status | COMPLETED |
| Started UTC | 27/12/2026 11:09:19.262 |
| Completed UTC | 27/12/2026 11:12:08.012 |
| Tổng Runtime | 168,75 giây |
| Total Actions | 3 |
| Succeeded Actions | 3 |
| Failed Actions | 0 |
| Timeout Actions | 0 |
| Stopped Actions | 0 |
| Errored Actions | 0 |
| Tỷ lệ thành công | 100% |

Workflow được thực thi tự động theo lịch đã thiết lập, không cần khởi chạy thủ công.

## 7. Runtime và DPU của Glue Job

| Thông số | Kết quả |
|---|---|
| Job Name | retail-csv-to-parquet |
| Job Run State | SUCCEEDED |
| Glue Version | 5.0 |
| Worker Type | G.1X |
| Number of Workers | 2 |
| Execution Time | 99 giây |
| DPU Seconds | 199 |
| DPU Hours | 0,05528 |

Chi phí Glue Job ước tính:

199 / 3600 × 0,44 = 0,02432 USD.

Đây là chi phí ước tính riêng của Glue Job theo đơn giá giả định 0,44 USD/DPU-hour, chưa bao gồm Crawlers, S3, CloudWatch và các dịch vụ liên quan.

Chi phí thực tế sẽ được tổng hợp ở nhiệm vụ kiểm tra chi phí.

## 8. Kết quả Crawlers và dữ liệu đầu ra

| Tài nguyên | State | Last Crawl Status |
|---|---|---|
| retail-raw-crawler | READY | SUCCEEDED |
| retail-curated-crawler | READY | SUCCEEDED |

Dữ liệu đầu ra:

- S3 Bucket: aws-glue-etl-24110066-24110061.
- Output Prefix: curated/sales/.
- Định dạng: Snappy Parquet.
- Tổng số đối tượng: 96.
- Tổng dung lượng: 374,2 KiB.
- Dữ liệu được phân vùng theo year và month.

Tính chính xác của bản ghi, số lượng dữ liệu hợp lệ và kết quả truy vấn Athena sẽ được kiểm tra ở V04.

## 9. Quản lý tài nguyên và kiểm soát chi phí

- Sử dụng IAM LabRole có sẵn.
- Không tạo thêm IAM User hoặc IAM Role.
- Sử dụng Region us-east-1.
- Glue Job sử dụng 2 Workers G.1X.
- Giới hạn số lượt chạy đồng thời bằng 1.
- Stack được gắn Tags Project, Owner và Environment.
- Sử dụng lịch chạy tại một thời điểm cụ thể để tránh phát sinh các lượt chạy lặp lại không cần thiết.
- Không chạy thêm Glue Job thủ công trong V03.

CloudFormation Stack được giữ lại để phục vụ các kiểm thử tiếp theo. Việc xóa Stack và xác minh cleanup sẽ được thực hiện sau khi hoàn tất các kiểm thử cần thiết của nhóm.

## 10. Minh chứng thực hiện

| Minh chứng | Nội dung |
|---|---|
| [Ảnh 06](../evidence/vinh/06-cloudformation-template-validation.png) | Validate Template |
| [Ảnh 07](../evidence/vinh/07-cloudformation-pre-deployment-check.png) | Kiểm tra trước triển khai |
| [Ảnh 08](../evidence/vinh/08-cloudformation-stack-creation.png) | Tạo CloudFormation Stack |
| [Ảnh 09](../evidence/vinh/09-cloudformation-stack-create-complete.png) | Stack CREATE_COMPLETE |
| [Ảnh 10](../evidence/vinh/10-cloudformation-stack-resources.png) | Xác minh 4 tài nguyên |
| [Ảnh 11](../evidence/vinh/11-cloudformation-triggers-activated.png) | Xác minh Trigger ACTIVATED |
| [Ảnh 12](../evidence/vinh/12-cloudformation-workflow-graph.png) | Workflow Graph |
| [Ảnh 13](../evidence/vinh/13-cloudformation-scheduled-workflow-run.png) | Workflow chạy tự động thành công |
| [Ảnh 14](../evidence/vinh/14-cloudformation-job-runtime-dpu.png) | Runtime và DPU |
| [Ảnh 15](../evidence/vinh/15-cloudformation-crawler-execution-results.png) | Kết quả Crawlers |
| [Ảnh 16](../evidence/vinh/16-cloudformation-parquet-output.png) | Dữ liệu Parquet đầu ra |

## 11. Template và file kết quả thực tế

- [glue-workflow.yaml](../infra/glue-workflow.yaml)
- [stack-description.json](../infra/v03/stack-description.json)
- [stack-resources.json](../infra/v03/stack-resources.json)
- [stack-events.json](../infra/v03/stack-events.json)
- [workflow-config.json](../infra/v03/workflow-config.json)
- [workflow-run.json](../infra/v03/workflow-run.json)
- [trigger-config.json](../infra/v03/trigger-config.json)
- [job-run.json](../infra/v03/job-run.json)
- [crawler-results.json](../infra/v03/crawler-results.json)
- [parquet-output.txt](../infra/v03/parquet-output.txt)

## 12. Sử dụng AI

Sử dụng ChatGPT để hỗ trợ phân tích CloudFormation Template, xây dựng lệnh AWS CLI, kiểm tra kết quả, tính toán DPU và soạn thảo báo cáo.

Sinh viên trực tiếp triển khai tài nguyên, thực thi các lệnh trên AWS Learner Lab, kiểm tra trạng thái và thu thập minh chứng thực tế.

## 13. Kết luận

V03 đạt yêu cầu triển khai CloudFormation Stack thực tế. Toàn bộ bốn tài nguyên thuộc Stack được tạo thành công.

Workflow tự động chạy theo lịch với 3/3 Actions thành công, không có lỗi. Glue Job hoàn thành trong 99 giây, sử dụng 199 DPU Seconds và tạo dữ liệu Parquet đầu ra.

Kết quả xác nhận khả năng triển khai Infrastructure as Code và tự động hóa ETL Pipeline trên AWS. Các kiểm thử chất lượng dữ liệu, tối ưu chi phí và cleanup sẽ được tiếp tục ở những nhiệm vụ sau.