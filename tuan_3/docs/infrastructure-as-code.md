# TUẦN 3 – INFRASTRUCTURE AS CODE

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

## 1. Mục tiêu

Sử dụng AWS CloudFormation để mô tả cấu hình Workflow và Trigger dưới dạng YAML, hỗ trợ quản lý phiên bản, kiểm tra cấu hình và tái sử dụng.

## 2. Template

File: [glue-workflow.yaml](../infra/glue-workflow.yaml).

Template sử dụng định dạng AWSTemplateFormatVersion 2010-09-09.

## 3. Các tham số

| Parameter | Giá trị mặc định |
|---|---|
| WorkflowName | retail-etl-workflow |
| RawCrawlerName | retail-raw-crawler |
| GlueJobName | retail-csv-to-parquet |
| CuratedCrawlerName | retail-curated-crawler |
| ScheduleExpression | cron(30 17 21 12 ? 2026) |

## 4. Các tài nguyên được mô tả

| Logical ID | Resource Type |
|---|---|
| RetailETLWorkflow | AWS::Glue::Workflow |
| RetailScheduledTrigger | AWS::Glue::Trigger |
| RetailETLTrigger | AWS::Glue::Trigger |
| RetailCuratedTrigger | AWS::Glue::Trigger |

Workflow được cấu hình MaxConcurrentRuns bằng 1.

Các Trigger được cấu hình StartOnCreation bằng true.

Conditional Trigger sử dụng điều kiện SUCCEEDED để kích hoạt thành phần tiếp theo.

## 5. Quản lý tài nguyên

Workflow được khai báo các thẻ:

- Project: aws-glue-etl.
- Owner: 24110066-24110061.

Template tham chiếu crawler và Glue Job đã tồn tại, không tạo mới toàn bộ hệ thống S3, IAM và ETL Pipeline.

## 6. Kiểm tra template

| Nội dung | Kết quả |
|---|---|
| cfn-lint version | 1.58.0 |
| cfn-lint exit code | 0 |
| CloudFormation validate-template | PASS |
| CloudFormation stack deployment | Chưa thực hiện |

Lệnh kiểm tra cfn-lint:

    cfn-lint tuan_3/infra/glue-workflow.yaml

Lệnh kiểm tra AWS CloudFormation:

    aws cloudformation validate-template --template-body file://tuan_3/infra/glue-workflow.yaml --region us-east-1

## 7. Đối chiếu với môi trường AWS

Workflow được tạo trực tiếp trên AWS và kiểm thử theo lịch đã khai báo trong template.

| Thông số | Kết quả |
|---|---|
| Lịch dự kiến | 00:30 ngày 22/12/2026 |
| Bắt đầu | 00:30:09.137 |
| Kết thúc | 00:34:39.703 |
| Runtime | 270,566 giây |
| Status | COMPLETED |
| SucceededActions | 3/3 |
| FailedActions | 0 |
| Kiểm thử lịch | PASS |

Run ID:

wr_08d780d6b7a8bb907275b08fe65cfb74dd695cb58d7967125db8b99fe105efe3

Thời gian được trình bày theo múi giờ Việt Nam.

## 8. Giới hạn

- Template đã được kiểm tra cú pháp và cấu trúc.
- Chưa triển khai CloudFormation stack thực tế.
- Kết quả Workflow chạy thành công không chứng minh CloudFormation stack đã được deploy.
- Không triển khai chồng lên các tài nguyên cùng tên đang tồn tại.
- Cần kiểm tra quyền Learner Lab trước khi triển khai.
- Cần cập nhật tham số lịch nếu tái sử dụng template trong tương lai.

## 9. Minh chứng

Thư mục: ../evidence/vinh/.

- Ảnh 40: CloudFormation template validation.
- Ảnh 41: cfn-lint validation.
- Ảnh 42: CloudFormation final validation.
- Ảnh 43: Scheduled Trigger trước khi thực thi.
- Ảnh 44: Scheduled Workflow thực thi thành công.

![CloudFormation Validation](../evidence/vinh/42-cloudformation-final-validation.png)

![Scheduled Workflow](../evidence/vinh/44-scheduled-workflow-execution.png)

## 10. Kết luận

CloudFormation template đạt yêu cầu kiểm tra cú pháp và cấu trúc.

Workflow được triển khai trực tiếp trên AWS đã chạy thành công theo lịch. Việc triển khai CloudFormation stack thực tế chưa được thực hiện.

## 11. Công cụ hỗ trợ

ChatGPT hỗ trợ xây dựng cấu hình YAML, hướng dẫn kiểm tra template và trình bày tài liệu.