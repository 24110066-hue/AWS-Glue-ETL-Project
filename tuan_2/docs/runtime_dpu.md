# RUNTIME VÀ DPU USAGE – TUẦN 2

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – CLCO332779 – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng | **Nhóm:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab, `us-east-1`

## 1. Thông tin triển khai

- Sinh viên: Nguyễn Hữu Vinh – 24110066.
- Job: `retail-csv-to-parquet`; Glue 5.0; G.1X; 2 workers; concurrency 1; Auto Scaling Disabled.

## 2. Kết quả lần chạy thực tế

| Thuộc tính | Kết quả |
|---|---|
| Run ID | `jr_c27e6b100fc550e61e04188b138973ef35b669dc0dfcd29c15b137ae090bad22` |
| Job status | SUCCEEDED |
| Started On (UTC) | 2026-12-12 15:39:35.999 |
| Completed On (UTC) | 2026-12-12 15:41:47.972 |
| Started On (UTC+7) | 12/12/2026 22:39:35.999 |
| Completed On (UTC+7) | 12/12/2026 22:41:47.972 |
| Execution Time | 119 giây |
| DPUSeconds | 239.0 |
| DPU Hours | 0.066389 |
| Worker type | G.1X |
| Allocated Capacity | 2 DPU |
| Execution class | STANDARD |

## 3. Phương pháp tính và phân biệt số đo

- AWS trả về `DPUSeconds = 239.0` trong Job Run JSON.
- DPU-hour = 239 / 3600 = 0.0663888889, làm tròn thành **0.066389 DPU-hour**, khớp Console.
- Ước tính đơn giản từ runtime: 2 × 119 / 3600 = 0.066111 DPU-hour. Đây chỉ là giá trị tham khảo; ưu tiên DPUSeconds thực tế của AWS.
- Khoảng thời gian giữa StartedOn và CompletedOn là 131.973 giây; không đồng nhất với ExecutionTime 119 giây.
- DPU-hour là mức sử dụng tài nguyên, không phải chi phí USD. Không suy ra hóa đơn từ chỉ số này.

## 4. Minh chứng

- [Glue Job SUCCEEDED](../evidence/04-glue-job-succeeded.png)
- [Runtime và DPU](../evidence/12-runtime-dpu.png)
- [Job Run JSON](../evidence/job-run.json)
- [CloudWatch output](../evidence/cloudwatch-output.json)
- [End Lab và Budget](../evidence/14-end-lab-budget.png)

Đã xác minh cleanup toàn bộ 5 CloudWatch Log Stream
thuộc dự án.

Minh chứng: [CloudWatch Cleanup](../evidence/21-cloudwatch-cleanup.png).

## 5. Nhận xét

Job chạy một lần thành công với 2 worker G.1X và cấu hình concurrency 1, dưới giới hạn 10 workers. Thời gian xử lý 119 giây, đầu ra 9867 dòng. Ngân sách Lab hiển thị $0/$50 sau End Lab; chi phí cuối cùng chưa được xác minh. Tuần 3 sẽ sử dụng lần chạy này làm baseline khi đánh giá tối ưu hiệu năng và DPU, không coi một lần chạy là benchmark tổng quát.
