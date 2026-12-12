
# RUNTIME VÀ DPU USAGE – TUẦN 2

## Thông tin triển khai

- Sinh viên: Nguyễn Hữu Vinh – 24110066
- Job: retail-csv-to-parquet
- Region: us-east-1
- Glue Version: 5.0
- Worker Type: G.1X
- Number of Workers: 2
- Allocated DPU: 2
- Execution Class: STANDARD
- Auto Scaling: Disabled

## Kết quả lần chạy thực tế

| Thuộc tính | Giá trị thực tế |
|---|---|
| Run ID | |
| Run Status | |
| Started On | |
| Completed On | |
| Execution Time (seconds) | |
| DPUSeconds (nếu có) | |
| Estimated DPU-hour | |

## Công thức ước tính

Estimated DPU-hour = 2 * ExecutionTime / 3600

Nếu DPUSeconds không được AWS trả về,
sử dụng mức cấp phát và runtime để ước tính.
Đây không phải số liệu thanh toán thực tế.

## Minh chứng

- [Glue Job Run](../evidence/04-glue-job-succeeded.png)
- [Runtime và DPU](../evidence/12-runtime-dpu.png)
- [Job Run JSON](../evidence/job-run.json)

## Nhận xét

Cập nhật sau khi có kết quả chạy thực tế.
