# T05 – KIỂM CHỨNG WORKFLOW, TRIGGER VÀ CLOUDFORMATION

## 1. Thông tin thực hiện

- Đề tài: ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet.
- Nhóm: Data & Analytics.
- Sinh viên: Trần Nguyễn Tân Tiến.
- MSSV: 24110061.
- Giảng viên hướng dẫn: Huỳnh Xuân Phụng.
- Tuần thực hiện: Tuần 4.
- Ngày thực hiện: 28/12/2026.
- Nhiệm vụ: T05 – Workflow, Trigger and CloudFormation Validation.
- Trạng thái: Hoàn thành.

## 2. Mục tiêu

Kiểm chứng độc lập kết quả triển khai Infrastructure as Code (IaC), AWS Glue Workflow và Trigger do thành viên Nguyễn Hữu Vinh thực hiện trong nhiệm vụ V03.

Các nội dung kiểm chứng bao gồm:

- Trạng thái triển khai CloudFormation Stack.
- Danh sách tài nguyên được quản lý bởi CloudFormation.
- Cấu trúc AWS Glue Workflow.
- Cấu hình Scheduled Trigger và Conditional Trigger.
- Lịch sử thực thi Workflow.
- Kết quả thực thi của từng Crawler và Glue Job.
- Tính hợp lệ của CloudFormation Template.
- Các tham số triển khai thực tế.
- Xuất kết quả kiểm chứng phục vụ báo cáo và bàn giao.

## 3. Môi trường thực hiện

| Thành phần | Thông tin |
|---|---|
| Môi trường | AWS Academy Learner Lab |
| AWS Account ID | 895744494442 |
| Region | us-east-1 |
| CloudFormation Stack | retail-etl-week4-stack |
| Glue Workflow | retail-etl-workflow |
| Glue Database | retail_etl_db |
| IAM Role | LabRole |
| Công cụ kiểm chứng | AWS CloudShell, AWS CLI, jq, VS Code, Git |

Quá trình kiểm chứng sử dụng các tài nguyên AWS đã được triển khai trong nhiệm vụ V03, không tạo thêm CloudFormation Stack hoặc khởi chạy thêm Glue Job.

## 4. Kiểm chứng CloudFormation Stack

Thời điểm kiểm chứng: 28/12/2026 00:26:13 UTC+7.

Sử dụng AWS CLI describe-stacks và list-stack-resources để kiểm tra trạng thái triển khai.

| Thông tin | Kết quả |
|---|---|
| Stack Name | retail-etl-week4-stack |
| Stack Status | CREATE_COMPLETE |
| Creation Time | 2026-12-27T10:49:35.659000+00:00 |
| Tổng số tài nguyên | 4 |

Danh sách tài nguyên:

| Logical Resource ID | Resource Type | Status |
|---|---|---|
| RetailCuratedTrigger | AWS::Glue::Trigger | CREATE_COMPLETE |
| RetailETLTrigger | AWS::Glue::Trigger | CREATE_COMPLETE |
| RetailETLWorkflow | AWS::Glue::Workflow | CREATE_COMPLETE |
| RetailScheduledTrigger | AWS::Glue::Trigger | CREATE_COMPLETE |

Kết quả xác nhận CloudFormation Stack đã được triển khai thực tế trong AWS Academy Learner Lab.

CloudFormation quản lý một Workflow và ba Trigger. Hai Crawler và Glue Job được cấu hình riêng và được tham chiếu thông qua các tham số của Template.

Kết quả: **PASS – 4/4 tài nguyên CREATE_COMPLETE.**

**Minh chứng:** [25-cloudformation-stack-validation.png](../evidence/tien/25-cloudformation-stack-validation.png)

## 5. Kiểm chứng cấu hình AWS Glue Workflow

Thời điểm kiểm chứng: 28/12/2026 00:27:57 UTC+7.

Sử dụng AWS CLI get-workflow với tùy chọn include-graph để kiểm tra cấu trúc Workflow.

| Thông tin | Kết quả |
|---|---|
| Workflow Name | retail-etl-workflow |
| Max Concurrent Runs | 1 |
| Tổng số node | 6 |
| Trigger | 3 |
| Crawler | 2 |
| Glue Job | 1 |

Danh sách node:

| Node Name | Type |
|---|---|
| retail-scheduled-trigger | TRIGGER |
| retail-raw-crawler | CRAWLER |
| retail-etl-trigger | TRIGGER |
| retail-csv-to-parquet | JOB |
| retail-curated-trigger | TRIGGER |
| retail-curated-crawler | CRAWLER |

Luồng xử lý được cấu hình:

```mermaid
flowchart TD
    A[Scheduled Trigger] --> B[Raw Crawler]
    B --> C[ETL Conditional Trigger]
    C --> D[Glue ETL Job]
    D --> E[Curated Conditional Trigger]
    E --> F[Curated Crawler]
```

Workflow tự động hóa quá trình cập nhật metadata dữ liệu nguồn, xử lý ETL và cập nhật metadata dữ liệu đầu ra.

Giới hạn Max Concurrent Runs bằng 1 giúp hạn chế nhiều Workflow Run thực thi đồng thời.

Kết quả: **PASS.**

**Minh chứng:** [26-workflow-configuration-validation.png](../evidence/tien/26-workflow-configuration-validation.png)

## 6. Kiểm chứng Trigger

Thời điểm kiểm chứng: 28/12/2026 00:29:14 UTC+7.

### 6.1. Scheduled Trigger

| Thuộc tính | Giá trị |
|---|---|
| Name | retail-scheduled-trigger |
| Type | SCHEDULED |
| State | DEACTIVATED |
| Workflow | retail-etl-workflow |
| Schedule | cron(09 11 27 12 ? 2026) |
| Action | retail-raw-crawler |

Lịch thực thi tương ứng 11:09 UTC ngày 27/12/2026, tức 18:09 cùng ngày theo giờ Việt Nam.

### 6.2. ETL Conditional Trigger

| Thuộc tính | Giá trị |
|---|---|
| Name | retail-etl-trigger |
| Type | CONDITIONAL |
| State | DEACTIVATED |
| Logical | AND |
| Logical Operator | EQUALS |
| Condition | retail-raw-crawler SUCCEEDED |
| Action | retail-csv-to-parquet |

Trigger được cấu hình để khởi chạy Glue ETL Job sau khi Raw Crawler thực thi thành công.

### 6.3. Curated Conditional Trigger

| Thuộc tính | Giá trị |
|---|---|
| Name | retail-curated-trigger |
| Type | CONDITIONAL |
| State | DEACTIVATED |
| Logical | AND |
| Logical Operator | EQUALS |
| Condition | retail-csv-to-parquet SUCCEEDED |
| Action | retail-curated-crawler |

Trigger được cấu hình để khởi chạy Curated Crawler sau khi Glue ETL Job thực thi thành công.

### 6.4. Đánh giá trạng thái Trigger

Cả ba Trigger có cấu hình đúng về loại Trigger, điều kiện kích hoạt, Action và Workflow liên kết.

Tại thời điểm kiểm chứng, cả ba Trigger ở trạng thái DEACTIVATED.

Lịch thực thi đã qua và Workflow đã có lịch sử thực thi thành công. Tuy nhiên, chưa xác định được nguyên nhân chính xác khiến các Trigger chuyển sang trạng thái DEACTIVATED.

Sinh viên không kích hoạt lại Trigger hoặc thay đổi lịch chạy nhằm tránh phát sinh thêm chi phí.

Kết quả: **PASS về cấu hình; trạng thái hiện tại là DEACTIVATED.**

**Minh chứng:** [27-workflow-trigger-validation.png](../evidence/tien/27-workflow-trigger-validation.png)

## 7. Kiểm chứng lịch sử thực thi Workflow

Thời điểm kiểm chứng: 28/12/2026 00:32:25 UTC+7.

Sử dụng AWS CLI get-workflow-runs để kiểm tra lịch sử thực thi.

Workflow Run ID:

`wr_60d95516c0c7c7a6fd161572946722b8cc21a911d29a2bab17a7820e80f3f1cd`

| Thông tin | Kết quả |
|---|---|
| Workflow Status | COMPLETED |
| Started On | 2026-12-27T11:09:19.262000+00:00 |
| Completed On | 2026-12-27T11:12:08.012000+00:00 |
| Thời gian theo timestamp Workflow | 168,75 giây |
| Total Actions | 3 |
| Succeeded Actions | 3 |
| Failed Actions | 0 |
| Timeout Actions | 0 |
| Stopped Actions | 0 |
| Errored Actions | 0 |
| Running Actions | 0 |
| Waiting Actions | 0 |

Tỷ lệ Action thực thi thành công:

Success Rate = 3 / 3 × 100% = 100%.

Kết quả AWS CLI xác nhận Workflow đã thực thi thành công với đầy đủ ba Action.

Thời gian 168,75 giây được tính từ hai timestamp của Workflow do AWS trả về. Điểm bất nhất với timestamp của Curated Crawler được trình bày tại mục 8.

Kết quả: **PASS về trạng thái thực thi.**

**Minh chứng:** [28-workflow-run-validation.png](../evidence/tien/28-workflow-run-validation.png)

## 8. Kiểm chứng từng node thực thi

Thời điểm kiểm chứng: 28/12/2026 00:34:19 UTC+7.

Sử dụng AWS CLI get-workflow-run với tùy chọn include-graph để lấy thông tin chi tiết của từng node thuộc Workflow Run.

### 8.1. Raw Crawler

| Thuộc tính | Kết quả |
|---|---|
| Name | retail-raw-crawler |
| Type | CRAWLER |
| State | SUCCEEDED |
| Started On | 2026-12-27T11:09:19+00:00 |

Raw Crawler thực thi thành công.

### 8.2. Glue ETL Job

Job Run ID:

`jr_4bc7b486ce3f23427a4667c5c313aa03783a83eb9a4fe6bf8d3f53b05c207bba`

| Thuộc tính | Kết quả |
|---|---|
| Job Name | retail-csv-to-parquet |
| Job Run State | SUCCEEDED |
| Trigger Name | retail-etl-trigger |
| Started On | 2026-12-27T11:10:19.900000+00:00 |
| Completed On | 2026-12-27T11:12:08.012000+00:00 |
| Execution Time | 99 giây |
| DPU Seconds | 199 |
| Glue Version | 5.0 |
| Worker Type | G.1X |
| Number of Workers | 2 |
| Timeout | 15 phút |
| Execution Class | STANDARD |
| Attempt | 0 |

Kết quả Runtime và DPU Seconds khớp với số liệu Baseline đã được kiểm chứng trong nhiệm vụ T04.

### 8.3. Curated Crawler

| Thuộc tính | Kết quả |
|---|---|
| Name | retail-curated-crawler |
| Type | CRAWLER |
| State | SUCCEEDED |
| Started On | 2026-12-27T11:12:39+00:00 |

Curated Crawler có trạng thái thực thi thành công.

### 8.4. Tổng hợp kết quả

| Action | Trạng thái |
|---|---|
| Raw Crawler | SUCCEEDED |
| Glue ETL Job | SUCCEEDED |
| Curated Crawler | SUCCEEDED |

Tổng cộng: 3/3 Action có trạng thái SUCCEEDED.

### 8.5. Ghi chú về timestamp

Kết quả AWS CLI ghi nhận thời điểm Workflow hoàn thành là 11:12:08.012 UTC, trong khi Curated Crawler có thời điểm bắt đầu là 11:12:39 UTC.

Hai mốc thời gian này chưa nhất quán.

Sinh viên giữ nguyên thông tin AWS trả về trong file JSON và báo cáo, không tự điều chỉnh timestamp hoặc suy đoán nguyên nhân khi chưa có đủ dữ liệu xác minh.

Kết quả kiểm chứng thành công dựa trên trạng thái COMPLETED của Workflow và trạng thái SUCCEEDED của cả ba Action. Không khẳng định tính nhất quán tuyệt đối của toàn bộ timestamp thực thi.

Kết quả: **PASS về trạng thái thực thi, có ghi chú về timestamp.**

**Minh chứng:** [29-workflow-node-execution-validation.png](../evidence/tien/29-workflow-node-execution-validation.png)

## 9. Kiểm chứng CloudFormation Template

Thời điểm kiểm chứng: 28/12/2026 00:35:43 UTC+7.

File Template sử dụng:

`tuan_4/infra/glue-workflow.yaml`

File tồn tại trên AWS CloudShell với dung lượng hiển thị khoảng 2,2 KB.

Sử dụng lệnh AWS CLI cloudformation validate-template để kiểm tra tính hợp lệ của Template.

Kết quả xác nhận Template hợp lệ và có năm Parameters.

| Parameter | Default Value |
|---|---|
| CuratedCrawlerName | retail-curated-crawler |
| ScheduleExpression | cron(30 17 21 12 ? 2026) |
| GlueJobName | retail-csv-to-parquet |
| RawCrawlerName | retail-raw-crawler |
| WorkflowName | retail-etl-workflow |

Mô tả Template vẫn sử dụng nội dung từ tuần 3 do nhóm tái sử dụng Infrastructure as Code đã xây dựng trước đó.

Việc kiểm tra Template hợp lệ xác nhận cấu trúc Template được CloudFormation chấp nhận. Kết quả triển khai thực tế được kiểm chứng riêng thông qua Stack Status và danh sách tài nguyên.

Kết quả: **PASS.**

## 10. Kiểm chứng tham số triển khai thực tế

Sử dụng AWS CLI describe-stacks để đối chiếu các Parameters của CloudFormation Stack.

| Parameter | Deployed Value |
|---|---|
| CuratedCrawlerName | retail-curated-crawler |
| ScheduleExpression | cron(09 11 27 12 ? 2026) |
| GlueJobName | retail-csv-to-parquet |
| RawCrawlerName | retail-raw-crawler |
| WorkflowName | retail-etl-workflow |

Giá trị ScheduleExpression mặc định trong Template thuộc lịch thực thi tuần 3.

Khi triển khai Stack tuần 4, nhóm đã ghi đè tham số này bằng lịch thực thi ngày 27/12/2026.

Điều này thể hiện khả năng tái sử dụng CloudFormation Template và thay đổi cấu hình triển khai thông qua Parameters mà không cần thay đổi cấu trúc tài nguyên.

Kết quả: **PASS.**

**Minh chứng mục 9 và 10:** [30-cloudformation-template-validation.png](../evidence/tien/30-cloudformation-template-validation.png)

## 11. Xuất kết quả kiểm chứng

Sinh viên sử dụng AWS CLI để xuất kết quả kiểm chứng dưới định dạng JSON, nén thành file ZIP và tải về máy tính.

Các file được lưu tại:

`tuan_4/results/tien/T05/`

| File | Dung lượng | Nội dung |
|---|---:|---|
| stack-description.json | 2926 bytes | Thông tin CloudFormation Stack |
| stack-resources.json | 1692 bytes | Danh sách tài nguyên Stack |
| template-validation.json | 909 bytes | Kết quả kiểm tra Template |
| trigger-configuration.json | 1839 bytes | Cấu hình ba Trigger |
| workflow-configuration.json | 15217 bytes | Cấu hình và Graph Workflow |
| workflow-run-detail.json | 8498 bytes | Chi tiết Workflow Run |

Liên kết kết quả:

- [stack-description.json](../results/tien/T05/stack-description.json)
- [stack-resources.json](../results/tien/T05/stack-resources.json)
- [template-validation.json](../results/tien/T05/template-validation.json)
- [trigger-configuration.json](../results/tien/T05/trigger-configuration.json)
- [workflow-configuration.json](../results/tien/T05/workflow-configuration.json)
- [workflow-run-detail.json](../results/tien/T05/workflow-run-detail.json)

Đã kiểm tra sự tồn tại và dung lượng của đầy đủ sáu file JSON sau khi giải nén.

**Minh chứng:** [31-workflow-cloudformation-exported-results.png](../evidence/tien/31-workflow-cloudformation-exported-results.png)

## 12. Kiểm soát chi phí và tài nguyên

Trong nhiệm vụ T05, sinh viên chỉ thực hiện các thao tác đọc cấu hình, kiểm tra lịch sử thực thi và xuất kết quả.

Không thực hiện:

- Tạo CloudFormation Stack mới.
- Khởi chạy thêm Glue Job.
- Khởi chạy thêm Crawler.
- Khởi chạy thêm Workflow.
- Kích hoạt lại Trigger.
- Thay đổi IAM Role.
- Thay đổi lịch thực thi.

Việc sử dụng lại kết quả triển khai của nhiệm vụ V03 giúp hạn chế phát sinh thêm chi phí xử lý Glue.

Các tài nguyên được giữ lại trong phiên làm việc để tiếp tục kiểm chứng và ghi hình demo. Công việc cleanup sẽ do thành viên Nguyễn Hữu Vinh thực hiện trong nhiệm vụ V05.

Không xem việc hoàn thành T05 là đã hoàn thành cleanup.

## 13. Tổng hợp kết quả kiểm chứng

| STT | Nội dung | Kết quả |
|---|---|---|
| 1 | CloudFormation Stack | PASS |
| 2 | Cấu hình Workflow | PASS |
| 3 | Cấu hình Trigger | PASS |
| 4 | Lịch sử Workflow Run | PASS |
| 5 | Trạng thái từng Action | PASS |
| 6 | CloudFormation Template | PASS |
| 7 | Tham số triển khai | PASS |
| 8 | Xuất và lưu kết quả kiểm chứng | Hoàn thành |

Các ghi chú cần lưu ý:

- Ba Trigger hiện ở trạng thái DEACTIVATED.
- Timestamp hoàn thành Workflow và thời điểm bắt đầu Curated Crawler chưa nhất quán.
- Không thực hiện thêm Workflow Run trong nhiệm vụ T05.
- Cleanup chưa được thực hiện trong nhiệm vụ này.

## 14. Quản lý mã nguồn và Commit SHA

Repository:

https://github.com/24110066-hue/AWS-Glue-ETL-Project

Branch: main.

Commit SHA triển khai CloudFormation trong nhiệm vụ V03:

`a1fff502d8132073b6f16548cb5dc68c8b4758fc`

Liên kết:

https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/a1fff502d8132073b6f16548cb5dc68c8b4758fc

Tài liệu triển khai liên quan:

- [cloudformation-deployment.md](cloudformation-deployment.md)
- [glue-workflow.yaml](../infra/glue-workflow.yaml)

Commit SHA của nhiệm vụ T05 sẽ được cập nhật trong báo cáo tổng hợp và worklog tuần 4 sau khi hoàn tất commit.

## 15. Sử dụng công cụ AI

ChatGPT được sử dụng để hỗ trợ xây dựng các lệnh AWS CLI, giải thích cấu trúc Workflow, Trigger, CloudFormation Template, hướng dẫn xuất file JSON và trình bày báo cáo.

Sinh viên trực tiếp thực hiện các thao tác kiểm chứng trong AWS Academy Learner Lab, kiểm tra kết quả AWS CLI, tải file JSON, lưu ảnh minh chứng và cập nhật repository GitHub.

Các kết quả kiểm chứng được ghi nhận từ tài nguyên AWS thực tế, không sử dụng dữ liệu mô phỏng để thay thế kết quả triển khai.

## 16. Kết luận

Nhiệm vụ T05 đã hoàn thành các nội dung kiểm chứng Workflow, Trigger và CloudFormation.

Các kết quả chính:

- CloudFormation Stack được triển khai thành công.
- 4/4 tài nguyên CloudFormation có trạng thái CREATE_COMPLETE.
- Workflow có đầy đủ sáu node.
- Cấu hình ba Trigger đúng với luồng ETL.
- Workflow có trạng thái COMPLETED.
- 3/3 Action có trạng thái SUCCEEDED.
- Glue Job Baseline có Execution Time 99 giây và 199 DPU Seconds.
- CloudFormation Template hợp lệ.
- Năm tham số triển khai được cấu hình chính xác.
- Đã lưu bảy ảnh minh chứng và sáu file JSON.

Kết quả xác nhận nhóm đã triển khai Infrastructure as Code và tự động hóa ETL thực tế trên AWS Academy Learner Lab.

Các điểm chưa nhất quán về timestamp và trạng thái hiện tại của Trigger được ghi nhận trung thực trong báo cáo.

Tiếp tục nhiệm vụ T06 – Kiểm chứng bảo mật, cấu hình và tài nguyên AWS.