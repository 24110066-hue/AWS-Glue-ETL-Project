# TUẦN 3 – KIỂM THỬ WORKFLOW VÀ TRIGGER

**Người thực hiện:** Trần Nguyễn Tân Tiến – 24110061

**Mã nhiệm vụ:** T05

## 1. Mục tiêu

Kiểm tra tính chính xác của cấu hình Workflow, Trigger và khả năng tự động điều phối các thành phần ETL trên AWS Glue.

## 2. Môi trường kiểm thử

- AWS Academy Learner Lab.
- Region: us-east-1.
- Workflow: retail-etl-workflow.
- Workflow concurrency: 1.

## 3. Kiểm tra kiến trúc Workflow

![Workflow Architecture](../diagrams/week3-architecture.png)

Luồng thực thi:

Scheduled Trigger → Raw Crawler → ETL Trigger → Glue Job → Curated Trigger → Curated Crawler.

## 4. Kiểm tra Trigger

| Trigger | Loại | Điều kiện |
|---|---|---|
| retail-scheduled-trigger | SCHEDULED | Chạy theo lịch |
| retail-etl-trigger | CONDITIONAL | Raw Crawler SUCCEEDED |
| retail-curated-trigger | CONDITIONAL | Glue Job SUCCEEDED |

Các Trigger được kiểm tra và kích hoạt trước thời điểm chạy theo lịch.

Kết quả xác minh trước khi thực thi: ACTIVATED.

![Activated Triggers](../evidence/tien/029b-all-triggers-activated.png)

## 5. Kiểm thử Workflow thủ công

| Lần chạy | Bắt đầu UTC | Kết thúc UTC | Status |
|---|---|---|---|
| 1 | 20/12/2026 16:44:34 | 20/12/2026 16:48:21 | COMPLETED |
| 2 | 20/12/2026 18:38:46 | 20/12/2026 18:45:56 | COMPLETED |

Hai lần kiểm thử đều có 3/3 tác vụ thành công.

Run ID lần thứ nhất:

wr_6e277b52b876f22d3f45aca0c6174b5d630e72921a6779635289d2772aeae36d

Run ID lần thứ hai:

wr_1a3b1ef4af54ce0379a08936fd4d9d2e633f6e5f4cfab35ecc53a103fb3d4e60

## 6. Kiểm tra lịch chạy tự động

Scheduled Trigger:

retail-scheduled-trigger

Cron Expression:

cron(30 17 21 12 ? 2026)

Thời gian dự kiến:

- UTC: 17:30 ngày 21/12/2026.
- Việt Nam: 00:30 ngày 22/12/2026.

Lịch này được cấu hình cho một thời điểm kiểm thử cụ thể.

## 7. Kết quả Scheduled Workflow

| Thông số | Kết quả |
|---|---|
| Workflow | retail-etl-workflow |
| Bắt đầu UTC | 21/12/2026 17:30:09.137 |
| Kết thúc UTC | 21/12/2026 17:34:39.703 |
| Bắt đầu Việt Nam | 22/12/2026 00:30:09.137 |
| Kết thúc Việt Nam | 22/12/2026 00:34:39.703 |
| Runtime | 270,566 giây |
| Status | COMPLETED |
| TotalActions | 3 |
| SucceededActions | 3 |
| FailedActions | 0 |
| TimeoutActions | 0 |
| ErroredActions | 0 |
| StoppedActions | 0 |
| RunningActions | 0 |
| WaitingActions | 0 |
| Kết quả kiểm thử | PASS |

Run ID:

wr_08d780d6b7a8bb907275b08fe65cfb74dd695cb58d7967125db8b99fe105efe3

Workflow bắt đầu sau thời điểm dự kiến khoảng 9 giây.

## 8. Xác minh kết quả thực thi

Kiểm tra Workflow Run History và Run Details trên AWS Console.

Ba thành phần được xác minh:

| Thành phần | Kết quả |
|---|---|
| Raw Crawler | Thành công |
| Glue ETL Job | Thành công |
| Curated Crawler | Thành công |

Kết quả được đối chiếu với AWS CLI của trưởng nhóm.

Hai thành viên kiểm tra cùng một Scheduled Workflow Run ID bằng hai phương thức xác minh khác nhau.

Đây không phải hai lần chạy riêng biệt.

## 9. Tổng hợp kiểm thử

| Nội dung | Kết quả |
|---|---|
| Workflow configuration | PASS |
| Workflow graph | PASS |
| Scheduled Trigger | PASS |
| ETL Conditional Trigger | PASS |
| Curated Conditional Trigger | PASS |
| Manual Workflow | PASS |
| Scheduled Workflow | PASS |
| Workflow Run Details | PASS |

## 10. Minh chứng

- 025-workflow-graph-verification.png.
- 026-workflow-configuration.png.
- 027-trigger-configuration-verification.png.
- 028-workflow-run-history.png.
- 029-scheduled-trigger-verification.png.
- 029b-all-triggers-activated.png.
- 030-etl-conditional-trigger.png.
- 031-curated-conditional-trigger.png.
- 032-workflow-execution-validation.png.
- 033-workflow-execution-graph.png.
- 034-scheduled-workflow-execution.png.

![Workflow Execution Graph](../evidence/tien/033-workflow-execution-graph.png)

![Scheduled Workflow Execution](../evidence/tien/034-scheduled-workflow-execution.png)

## 11. Kết luận

Workflow và các Trigger hoạt động đúng trong các lần kiểm thử đã thực hiện.

Scheduled Workflow đã chạy thành công theo lịch, hoàn thành cả ba tác vụ và không ghi nhận tác vụ thất bại.

Kết quả kiểm thử T05: PASS.

## 12. Công cụ hỗ trợ

ChatGPT hỗ trợ hướng dẫn AWS CLI, kiểm tra Workflow, đối chiếu kết quả và trình bày tài liệu.