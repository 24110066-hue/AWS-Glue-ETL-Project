# TUẦN 1 – PHÂN CÔNG CÔNG VIỆC

**Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet  
**Môn học:** Cloud Computing – HK1 2026–2027  
**Mã học phần:** CLCO332779  
**GVHD:** Huỳnh Xuân Phụng  
**Nhóm đề tài:** Data & Analytics

## 1. Thành viên

| MSSV | Họ và tên | Vai trò trong nhóm |
| --- | --- | --- |
| 24110061 | Trần Nguyễn Tân Tiến | Thành viên – nghiên cứu dịch vụ, thiết kế dữ liệu và kiểm thử nền tảng |
| 24110066 | Nguyễn Hữu Vinh | Trưởng nhóm – thiết kế kiến trúc, triển khai nền tảng và tổng hợp tài liệu |

## 2. Mục tiêu chung

- Nghiên cứu Amazon S3, AWS Glue, Amazon Athena, IAM, VPC và các công nghệ ETL liên quan.
- Thống nhất kiến trúc serverless và sơ đồ hệ thống CSV → Parquet.
- Chuẩn bị dữ liệu đơn hàng bán linh kiện máy tính dạng CSV và các quy tắc kiểm tra chất lượng dữ liệu.
- Triển khai nền tảng trên AWS Learner Lab: kiểm tra Region, LabRole, VPC; tạo S3 Bucket, Glue Database, gắn tags và chuẩn bị Athena.
- Thu thập minh chứng, ghi nhận chi phí, dọn tài nguyên và lưu tài liệu tuần 1 trên GitHub.

## 3. Phân công chi tiết

### 3.1. Trần Nguyễn Tân Tiến – 24110061

| Mã | Công việc | Sản phẩm / tiêu chí hoàn thành | Giờ dự kiến |
| --- | --- | --- | ---: |
| T01 | Nghiên cứu S3, Glue Data Catalog, Crawler, Athena, CSV và Parquet | Nội dung nghiên cứu dịch vụ và công nghệ, nguồn tham khảo | 2.0 |
| T02 | Thiết kế schema, quy tắc làm sạch và phân vùng | `docs/thiet_ke_du_lieu.md` | 1.5 |
| T03 | Viết và kiểm tra chương trình sinh dữ liệu CSV | `scripts/generate_data.py`, `data/sales.csv`; kiểm tra số dòng và dữ liệu lỗi | 2.0 |
| T04 | Upload CSV, kiểm tra Glue Database và Athena; kiểm tra tags, bảo mật cùng trưởng nhóm | Minh chứng dữ liệu, catalog và kết quả kiểm tra | 1.5 |
| T05 | Tổng hợp minh chứng, rà soát tài liệu và cập nhật worklog | Ảnh chụp thực tế, nhật ký cá nhân | 1.0 |
| | **Tổng cộng** | | **8.0** |

### 3.2. Nguyễn Hữu Vinh – 24110066 (trưởng nhóm)

| Mã | Công việc | Sản phẩm / tiêu chí hoàn thành | Giờ dự kiến |
| --- | --- | --- | ---: |
| V01 | Nghiên cứu Glue Job, Trigger, Workflow, IAM, VPC và CloudWatch | Nội dung nghiên cứu, phương án đáp ứng giới hạn Learner Lab | 1.5 |
| V02 | Thiết kế kiến trúc, thống nhất cấu hình và vẽ sơ đồ | `diagrams/architecture.drawio`, `diagrams/architecture.png` | 2.0 |
| V03 | Kiểm tra Learner Lab, Region, LabRole, VPC; tạo S3 Bucket và tags | Minh chứng cấu hình nền tảng và bảo mật | 1.5 |
| V04 | Tạo Glue Database, cấu hình Athena; kiểm tra tài nguyên và chi phí, thực hiện cleanup | `infra/foundation-config.json` và minh chứng kiểm tra, cleanup | 1.5 |
| V05 | Quản lý GitHub, tổng hợp báo cáo, rà soát worklog và kết quả nhóm | README, báo cáo tuần 1, repository cập nhật | 1.5 |
| | **Tổng cộng** | | **8.0** |

**Tổng khối lượng dự kiến của nhóm: 16 giờ (8 giờ/sinh viên).**

## 4. Phối hợp và nghiệm thu

| Giai đoạn | Chủ trì | Phối hợp | Điều kiện nghiệm thu |
| --- | --- | --- | --- |
| Nghiên cứu và thiết kế | Cả hai | Cả hai | Thống nhất kiến trúc, schema, quy tắc xử lý và giới hạn tài nguyên. |
| Chuẩn bị dữ liệu | Tân Tiến | Hữu Vinh | CSV có header, đúng schema nguồn, có dữ liệu lỗi có chủ đích; có script tái tạo. |
| Dựng nền tảng AWS | Hữu Vinh | Tân Tiến | Tài nguyên tạo thực tế đúng Region, đúng tags; không tạo IAM Role/User mới. |
| Kiểm tra và tài liệu | Cả hai | Cả hai | Có minh chứng thật, nhật ký giờ làm cá nhân, cấu hình và README cập nhật. |

Nhóm thống nhất sử dụng `us-east-1`, `LabRole`, tags `Project=aws-glue-etl` và `Owner=24110066-24110061` (MSSV của cả hai thành viên theo file cấu hình). Tên bucket thực tế: `aws-glue-etl-24110066-24110061`. Ảnh [S3 tags](../evidence/8-s3-tags.png) xác nhận hai tag; [Glue tags](../evidence/15-glue-tags.png) xác nhận hai tag trên database. Nếu giảng viên yêu cầu giá trị Owner khác, cập nhật đồng bộ trên tài nguyên và tài liệu. Không thực hiện đồng thời các thao tác tạo/xóa trên cùng tài nguyên khi chưa phối hợp.

## 5. Đối chiếu phân công với sản phẩm tuần 1

Bảng ghi nhận sản phẩm chung đã chuẩn bị hoặc triển khai, không khẳng định từng người đã hoàn tất toàn bộ nhiệm vụ được giao. Hai thành viên xác nhận phần đóng góp cá nhân trong worklog.

| Mã nhiệm vụ | Sản phẩm / kết quả chung của nhóm |
| --- | --- |
| T01, V01 | [Tài liệu nghiên cứu dịch vụ](nghien_cuu_dich_vu.md) |
| T02 | [Thiết kế dữ liệu](thiet_ke_du_lieu.md), quy tắc làm sạch và partition dự kiến |
| T03 | [Generator](../scripts/generate_data.py), [CSV](../data/sales.csv); Terminal báo 10.100 bản ghi |
| V02 | [Draw.io](../diagrams/architecture.drawio), [PNG đen trắng](../diagrams/architecture.png) |
| V03, T04 | Bucket đã tạo ở `us-east-1`; có ảnh IAM, VPC, tags, S3, upload CSV; [SSE-S3](../evidence/17-s3-encryption.png) và [Versioning](../evidence/18-s3-versioning.png) đã xác nhận |
| V04, T04 | Glue Database `retail_etl_db` đã tạo, gắn tags; Athena `SHOW DATABASES;` Completed, 438 ms; [kiểm kê](../evidence/16-resource-check.png) và [cleanup](../evidence/19-cleanup-check.png) đã xác nhận; ngân sách $0/$50 ghi nhận trước cleanup cuối |
| T05, V05 | [Minh chứng](../evidence/), [cấu hình](../infra/foundation-config.json), [README](../README.md), [báo cáo](bao_cao_tuan_1.md); Git log xác nhận đã push cấu hình và ảnh |

Số giờ trong mục 3 vẫn là kế hoạch 8 giờ/người. Nhóm bổ sung ngày thực hiện, người thực hiện, số giờ và kết quả thật vào [worklog.csv](worklog.csv); không suy ra số giờ từ số file hay số commit.

Cleanup được phân công trong V04, phối hợp rà soát minh chứng ở T04/T05 và V05. Kết quả nhóm xác nhận lúc 14:20:51 ngày 05/12/2026 (UTC+7); giờ và đóng góp cá nhân do từng thành viên điền. Không tăng hoặc tự xác nhận số giờ dựa trên kết quả nhóm.

## 6. Phạm vi và nguyên tắc thực hiện

- Tuần 1 chỉ nghiên cứu, thiết kế và dựng nền tảng; chưa chạy Glue Job, Crawler hay Workflow.
- Các công việc được phân công ở trên là **kế hoạch đề xuất**, không phải xác nhận đã hoàn thành. Hai thành viên cập nhật kết quả và giờ làm thực tế trong `worklog.csv`.
- Mỗi sinh viên phải trực tiếp tham gia, hiểu cấu hình và giải thích phần công việc của mình.
- Không đưa AWS Access Key, Secret Key, Session Token hoặc thông tin xác thực khác lên GitHub.
- Dừng/xóa tài nguyên dự án sau mỗi buổi theo quy định giảng viên; không xóa tài nguyên mặc định của Lab.
- ChatGPT hỗ trợ xây dựng kế hoạch và bản nháp tài liệu. Nhóm rà soát, thống nhất phân công, triển khai và nghiệm thu thực tế.
