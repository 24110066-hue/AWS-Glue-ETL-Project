# PHÂN CÔNG CÔNG VIỆC – TUẦN 2

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – CLCO332779 – HK1 2026–2027  
**GVHD:** Huỳnh Xuân Phụng | **Nhóm:** Data & Analytics  
**Môi trường:** AWS Academy Learner Lab, `us-east-1`

## 1. Thành viên và mục tiêu

| MSSV | Họ và tên | Vai trò |
|---|---|---|
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – hạ tầng AWS, ETL, cleanup và tổng hợp |
| 24110061 | Trần Nguyễn Tân Tiến | Kiểm thử nguồn, PySpark, Athena và Data Quality |

Tuần 2: triển khai chức năng cốt lõi và kiểm thử từng thành phần; xử lý năm nhóm lỗi, ghi Parquet và minh chứng thực thi. Tiến có đóng góp kiểm thử dữ liệu nguồn kế thừa tuần 1 và hai commit riêng; không thay đổi tác giả commit cũ.

## 2. Nguyễn Hữu Vinh – 24110066

| Mã | Nhiệm vụ | Giờ dự kiến | Kết quả / sản phẩm |
|---|---|---:|---|
| V01 | Khôi phục S3, Glue Database, tags, bảo mật; upload CSV/script | 1 | Có minh chứng nền tảng và upload |
| V02 | Tạo/chạy Raw Crawler và kiểm tra bảng nguồn | 0.5 | raw_sales, schema 7 cột |
| V03 | Viết PySpark ETL, xử lý 5 nhóm lỗi, fixture và metrics | 2 | Mã nguồn đã commit; fixture PASS |
| V04 | Cấu hình G.1X, 2 workers, concurrency 1 và chạy thực tế | 1.5 | SUCCEEDED, runtime 119 giây |
| V05 | Kiểm tra log CloudWatch và Runtime/DPU | 1 | 239 DPUSeconds, 0.066389 DPU-hour |
| V06 | Kiểm tra Parquet, chạy Curated Crawler và bàn giao | 1 | 9867 dòng, 12 partition; bàn giao kiểm thử |
| V07 | Sao lưu, commit, cleanup, End Lab và tổng hợp tài liệu | 1 | S3/Glue cleanup và End Lab có ảnh; tổng hợp tài liệu cần xác nhận |
| | **Tổng dự kiến** | **8** | |

Sản phẩm: [ETL](../scripts/glue_etl.py), [cấu hình](../infra/), [triển khai](trien_khai_glue_etl.md), [Runtime/DPU](runtime_dpu.md), [báo cáo chung](bao_cao_tuan_2.md).

## 3. Trần Nguyễn Tân Tiến – 24110061

| Mã | Nhiệm vụ | Giờ dự kiến | Kết quả / sản phẩm |
|---|---|---:|---|
| T01 | Rà soát CSV, schema, generator và 5 nhóm lỗi | 1 | Đã kiểm chứng baseline dữ liệu nguồn; không sửa lịch sử tuần 1 |
| T02 | Viết và chạy test CSV nguồn, thống kê baseline | 1.5 | 9/9 test đạt, 0.051 giây |
| T03 | Setup môi trường và chạy test logic PySpark | 2 | 11/11 PASS, 14.028 giây |
| T04 | Đối chiếu test nguồn với CloudWatch, 3 quality metrics | 1 | 7/7 chỉ số khớp |
| T05 | Viết/chạy SQL đếm dòng, kiểm tra lỗi và ID duy nhất | 1 | 10100 → 9867; 0 ID trùng, các chỉ số lỗi 0 |
| T06 | Kiểm tra schema, year/month, thành tiền và phân tích nghiệp vụ | 1 | 12 partition, 0 dòng sai partition; truy vấn nghiệp vụ có kết quả |
| T07 | Lưu kết quả, viết báo cáo và commit riêng | 0.5 | Hai commit 1ff1241 và cfe4f05; báo cáo được biên tập |
| | **Tổng dự kiến** | **8** | |

Sản phẩm: [test CSV](../tests/test_source_quality.py), [test PySpark](../tests/test_glue_etl.py), [SQL](../sql/quality_checks.sql), [Data Quality](data_quality.md), [Test Report](test_report.md).

## 4. Phối hợp và nghiệm thu

| Giai đoạn | Chủ trì | Tiêu chí nghiệm thu |
|---|---|---|
| Triển khai | Vinh | Job SUCCEEDED, Parquet và log có Run ID |
| Kiểm thử độc lập | Tiến | Test nguồn 9/9, PySpark 11/11, Athena khớp ETL |
| Bàn giao | Cả hai | Lưu ảnh, JSON, CSV và commit riêng |
| Cleanup | Vinh | Xác nhận S3/Glue đã xóa, End Lab, ghi nhận ngân sách |
| Tổng hợp | Cả hai | Rà soát báo cáo, README và worklog theo giờ thực tế |

Kiểm thử Athena thực hiện chung trên môi trường AWS của Vinh; mỗi thành viên sử dụng GitHub cá nhân cho phần mình. Không chia sẻ credentials.

## 5. Đóng góp GitHub

| Commit | Thành viên | Nội dung |
|---|---|---|
| [3ab85d2](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/3ab85d2) | Nguyễn Hữu Vinh | Implement PySpark ETL job and implementation plan |
| [312f5e6](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/312f5e6) | Nguyễn Hữu Vinh | Deploy AWS Glue ETL and verify Parquet output |
| [1ff1241](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/1ff1241) | Trần Nguyễn Tân Tiến | Validate source data and implement PySpark quality tests |
| [cfe4f05](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/cfe4f05) | Trần Nguyễn Tân Tiến | Complete Athena validation and data quality report |

- [Minh chứng lịch sử commit](../evidence/11-git-commits.png)

## 6. Thời lượng

Kế hoạch 8 giờ/người, 16 giờ/nhóm, giữ phân bổ V01–V07 và T01–T07 như kế hoạch trước. Đây là giờ dự kiến, **không phải số giờ thực tế**. Mỗi thành viên điền `ngay`, `gio_thuc_te` và `xac_nhan_gio_thuc_te` tại [worklog.csv](worklog.csv); ngày đã có chỉ là ngày minh chứng được ghi nhận, có thể bổ sung các ngày làm việc khác. Nếu nhiệm vụ kéo dài nhiều ngày, tách thành các dòng riêng và không nhân đôi giờ dự kiến. Nhóm xác nhận tổng thực tế mỗi người tối thiểu 8 giờ trước khi nộp.

ChatGPT hỗ trợ đề xuất mã nguồn, test, SQL, lệnh CLI, xử lý lỗi và biên tập tài liệu. Thành viên trực tiếp thực thi, đối chiếu kết quả, lưu minh chứng, rà soát nội dung và chịu trách nhiệm giải thích. Giờ thực tế do từng thành viên xác nhận.
