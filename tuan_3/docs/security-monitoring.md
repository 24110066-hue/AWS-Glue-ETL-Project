# Tuần 3 – Bảo mật và giám sát

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

## 1. Bảo mật
| Hạng mục | Kết quả kiểm tra |
|---|---|
| S3 Block Public Access | Bật các thiết lập chặn truy cập công khai |
| Mã hóa S3 | SSE-S3 (AES256) |
| Object Ownership | Bucket owner enforced |
| IAM | Job và crawler sử dụng LabRole có sẵn của Learner Lab |
| Tags | Kiểm tra Project=aws-glue-etl, Owner=24110066-24110061 trên tài nguyên đã xác minh |

Không tạo IAM user hoặc role mới. Không đưa thông tin xác thực AWS vào repository. Chưa xác minh tag của job tối ưu riêng; cần bổ sung nếu thiếu. Việc sử dụng LabRole không đồng nghĩa đã chứng minh quyền tối thiểu.

## 2. Giám sát CloudWatch
Kiểm tra log crawler, Glue Job và lịch sử chạy. Script ghi các mốc FIXTURE_TEST, ETL_START, QUALITY_METRICS, PARQUET_VALIDATION và ETL_COMPLETE. Khi lỗi, kiểm tra log stream tương ứng run ID, trạng thái job và quyền đọc/ghi S3.

| Chỉ số kiểm thử | Kết quả |
|---|---:|
| Input | 10100 |
| Trùng loại bỏ | 100 |
| Không hợp lệ loại bỏ | 133 |
| Trường được trim | 40 |
| Output | 9867 |
| Tỷ lệ giữ lại | 97,69% |
| Đơn hàng duy nhất | 9867 |
| Sai thành tiền / partition | 0 / 0 |

FIXTURE_TEST và PARQUET_VALIDATION đều PASS trong lần chạy tối ưu. Không khẳng định đã tạo CloudWatch Alarm hoặc dashboard riêng.

## 3. Theo dõi tài nguyên và chi phí
Ba lần chạy gốc: 120, 123, 204 giây; 240, 246, 409 DPU-seconds. Lần tối ưu: 122 giây, 244 DPU-seconds. Tổng 1139 DPU-seconds ≈ 0,3164 DPU-hours, ước tính 0,1392 USD với giả định 0,44 USD/DPU-hour. Đây chỉ là ước tính Glue Job, không phải hóa đơn thực tế, chưa bao gồm crawler, S3, Athena hoặc CloudWatch.

## 4. Minh chứng
`../evidence/vinh/`: ảnh 27–28, 30–33, 55–60, 61–69 và kết quả tối ưu 70–71. Chưa cleanup vì còn công việc nhóm và kiểm thử lịch.
