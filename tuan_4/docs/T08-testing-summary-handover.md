# TUẦN 4 – T08: TỔNG HỢP KẾT QUẢ KIỂM THỬ VÀ BÀN GIAO

## 1. Thông tin sinh viên

- **Họ và tên:** Trần Nguyễn Tân Tiến
- **MSSV:** 24110061
- **Trưởng nhóm:** Nguyễn Hữu Vinh – 24110066
- **Giảng viên hướng dẫn:** Huỳnh Xuân Phụng
- **Đề tài:** ETL Pipeline with an AWS Glue Job (PySpark) Converting CSV to Parquet
- **Nhóm đề tài:** Data & Analytics
- **Học kỳ:** Học kỳ 1, năm học 2026–2027
- **Thời gian thực hiện:** 27–28/12/2026
- **AWS Region:** us-east-1

---

## 2. Mục tiêu

Nhiệm vụ T08 nhằm tổng hợp toàn bộ kết quả thực hiện của thành viên Trần Nguyễn Tân Tiến trong Tuần 4, rà soát tài liệu, mã nguồn, kết quả kiểm thử và ảnh minh chứng trước khi bàn giao cho trưởng nhóm.

Các nội dung chính:

- Tổng hợp kết quả kiểm thử PySpark.
- Tổng hợp kết quả kiểm tra dữ liệu bằng Amazon Athena.
- Đánh giá hiệu quả tối ưu hóa ETL.
- Tổng hợp chi phí thực thi Glue Job ước tính.
- Kiểm tra kết quả triển khai CloudFormation.
- Tổng hợp kết quả kiểm tra bảo mật và tài nguyên AWS.
- Xác minh kết quả dọn dẹp CloudFormation.
- Kiểm tra lịch sử Git và SHA commit của từng nhiệm vụ.
- Bàn giao kết quả cho trưởng nhóm hoàn thiện báo cáo cuối kỳ.

## 3. Tổng hợp các nhiệm vụ đã thực hiện

| Mã | Nội dung | Kết quả |
|---|---|---|
| T01 | Kiểm tra Repository và môi trường thực hiện | Hoàn thành |
| T02 | Kiểm thử PySpark và chất lượng dữ liệu | 43/43 kiểm thử thành công |
| T03 | Kiểm tra dữ liệu bằng Athena | 7/7 truy vấn đạt yêu cầu |
| T04 | Kiểm tra tối ưu hóa và tính tương đương dữ liệu | Hoàn thành |
| T05 | Kiểm tra Workflow, Trigger và CloudFormation | Hoàn thành |
| T06 | Kiểm tra bảo mật, giám sát và thống kê tài nguyên | Hoàn thành |
| T07 | Dọn dẹp CloudFormation và bảo toàn dữ liệu | Hoàn thành |
| T08 | Tổng hợp kết quả và bàn giao | Hoàn thành nội dung báo cáo |

## 4. Tổng hợp kết quả kiểm thử PySpark

Quá trình kiểm thử được thực hiện trên môi trường Python 3.11.9, Java 17 và PySpark 3.5.4.

| Nhóm kiểm thử | Số lượng | Thành công | Thất bại |
|---|---:|---:|---:|
| Chất lượng dữ liệu nguồn | 9 | 9 | 0 |
| ETL Baseline | 11 | 11 | 0 |
| ETL Optimized | 11 | 11 | 0 |
| Tính tương đương dữ liệu | 12 | 12 | 0 |
| **Tổng cộng** | **43** | **43** | **0** |

Tỷ lệ kiểm thử thành công cuối cùng: **100%**.

Trong quá trình kiểm thử ban đầu, môi trường PySpark gặp lỗi kết nối Python Worker. Lỗi được khắc phục bằng cách cấu hình đường dẫn Python và địa chỉ kết nối Spark cục bộ.

Sau khi khắc phục, toàn bộ 43 bài kiểm thử đều thành công mà không cần thay đổi logic xử lý ETL.

Báo cáo chi tiết: [T02 – Kiểm thử PySpark](T02-pyspark-testing.md).

## 5. Tổng hợp kết quả kiểm tra dữ liệu Athena

| Tiêu chí | Kết quả |
|---|---:|
| Số bản ghi dữ liệu nguồn | 10.100 |
| Số bản ghi Baseline | 9.867 |
| Số bản ghi Optimized | 9.867 |
| Số bản ghi bị loại bỏ | 233 |
| Số mã đơn hàng duy nhất sau xử lý | 9.867 |
| Số bản ghi trùng lặp sau xử lý | 0 |
| Số bản ghi không hợp lệ theo điều kiện kiểm tra | 0 |
| Tổng doanh thu Baseline | 58.537.400.000 |
| Tổng doanh thu Optimized | 58.537.400.000 |
| Số phân vùng theo năm và tháng | 12 |
| Tỷ lệ dữ liệu được giữ lại | 97,69% |
| Tỷ lệ dữ liệu bị loại bỏ | 2,31% |

Cả 7 truy vấn kiểm tra dữ liệu Athena đều đạt yêu cầu.

Hai bộ dữ liệu Baseline và Optimized có cùng số lượng bản ghi, cùng kết quả tính toán và không phát hiện sự khác biệt khi đối chiếu toàn bộ dữ liệu bằng EXCEPT ALL theo hai chiều.

Kết quả kiểm tra theo tháng cũng đạt yêu cầu ở cả 12 nhóm dữ liệu.

Điều này cho thấy quá trình tối ưu hóa không làm thay đổi kết quả xử lý dữ liệu của ETL Pipeline trong phạm vi kiểm thử.

Báo cáo chi tiết:

- [T03 – Kiểm tra dữ liệu Athena](T03-athena-validation.md).
- [T04 – Kiểm tra tối ưu hóa](T04-optimization-validation.md).

## 6. Đánh giá hiệu quả tối ưu hóa ETL

Phiên bản Optimized sử dụng `coalesce(1)` trước khi ghi dữ liệu Parquet nhằm giảm số lượng file nhỏ được tạo ra.

Cả hai Glue Job sử dụng cùng cấu hình Glue 5.0, Worker Type G.1X và 2 Workers.

| Tiêu chí | Baseline | Optimized | Mức giảm |
|---|---:|---:|---:|
| Thời gian thực thi | 99 giây | 88 giây | 11,11% |
| DPU Seconds | 199 | 177 | 11,06% |
| Số đối tượng đầu ra | 96 | 12 | 87,50% |
| Dung lượng đầu ra | 383.138 bytes | 136.181 bytes | 64,46% |
| Số bản ghi | 9.867 | 9.867 | Không thay đổi |

Kết quả cho thấy phiên bản Optimized giảm số lượng file nhỏ, dung lượng lưu trữ và mức sử dụng tài nguyên trong lần thực thi được kiểm tra.

Việc sử dụng định dạng Parquet kết hợp với phân vùng theo năm và tháng giúp tổ chức dữ liệu hiệu quả hơn, hỗ trợ quá trình truy vấn và phân tích dữ liệu bằng Amazon Athena.

Tuy nhiên, `coalesce(1)` không phải giải pháp tối ưu cho mọi bộ dữ liệu. Đối với dữ liệu lớn, việc giảm số phân vùng xử lý có thể ảnh hưởng đến khả năng thực thi song song của Spark.

## 7. Tổng hợp chi phí thực thi ETL

Chi phí được ước tính theo đơn giá tham chiếu 0,44 USD/DPU-hour.

Công thức:

Chi phí ước tính = DPU Seconds / 3600 × 0,44 USD.

| Tiêu chí | Baseline | Optimized |
|---|---:|---:|
| DPU Seconds | 199 | 177 |
| DPU Hours | 0,055278 | 0,049167 |
| Chi phí ước tính | 0,024322 USD | 0,021633 USD |

Kết quả:

- Chi phí tiết kiệm ước tính: 0,002689 USD.
- Tỷ lệ tiết kiệm ước tính: 11,06%.
- Tổng chi phí ước tính của hai lần chạy Glue Job: 0,045956 USD.

Các giá trị trên chỉ phản ánh chi phí tính toán ước tính của hai lần chạy Glue Job được đối chiếu, không phải tổng hóa đơn AWS.

Chi phí Crawler, Athena, S3 và CloudWatch không được tính trong bảng này.

Kết quả cho thấy việc tối ưu hóa ETL có thể giúp giảm chi phí thực thi trong điều kiện thử nghiệm của dự án.

## 8. Tổng hợp kết quả Workflow và CloudFormation

CloudFormation Stack đã được triển khai thành công với tên:

`retail-etl-week4-stack`

Stack quản lý bốn tài nguyên:

- Một AWS Glue Workflow.
- Một Scheduled Trigger.
- Hai Conditional Triggers.

Workflow thực hiện quy trình:

Scheduled Trigger → Raw Crawler → ETL Trigger → Glue Job → Curated Trigger → Curated Crawler.

Kết quả thực thi:

| Tiêu chí | Kết quả |
|---|---|
| CloudFormation Stack trước cleanup | CREATE_COMPLETE |
| Workflow Run | COMPLETED |
| Tổng số tác vụ | 3 |
| Tác vụ thành công | 3 |
| Tác vụ thất bại | 0 |
| Tác vụ hết thời gian | 0 |
| Tác vụ bị dừng | 0 |
| Glue Job | SUCCEEDED |
| Raw Crawler | SUCCEEDED |
| Curated Crawler | SUCCEEDED |

Ba Trigger có trạng thái DEACTIVATED tại thời điểm kiểm tra T05. Lịch chạy đã được thiết lập cho ngày 27/12/2026 và không được kích hoạt lại trong quá trình kiểm thử.

Kết quả xác nhận quy trình tự động hóa ETL đã được triển khai và thực thi thành công trên AWS Learner Lab.

Các mốc thời gian hoàn thành Workflow và thời điểm bắt đầu Curated Crawler trong dữ liệu xuất có sự chênh lệch. Vì vậy, báo cáo không sử dụng các mốc này để khẳng định tổng thời gian thực thi chính xác của toàn bộ Workflow.

Báo cáo chi tiết: [T05 – Kiểm tra Workflow và CloudFormation](T05-workflow-cloudformation-validation.md).

## 9. Tổng hợp kết quả kiểm tra bảo mật

| Nội dung | Kết quả |
|---|---|
| IAM Role thực thi | LabRole |
| Worker Type | G.1X |
| Số Workers mỗi Job | 2 |
| Số lần chạy đồng thời | 1 |
| S3 Block Public Access | Bật cả 4 thiết lập |
| Mã hóa mặc định S3 | SSE-S3, AES256 |
| Resource Tag Project | aws-glue-etl |
| Resource Tag Owner | 24110066-24110061 |
| Glue Database | retail_etl_db |
| Số bảng dữ liệu | 3 |
| Athena Workgroup | primary – ENABLED |
| CloudWatch Log Groups | Đã xác minh tồn tại |

Các Glue Jobs, Crawlers và CloudFormation Stack có thêm thẻ Environment với giá trị Week4. S3 Bucket được xác minh có hai thẻ Project và Owner.

Một số nội dung cần lưu ý:

- S3 không có Bucket Policy được cấu hình.
- Cả bốn thiết lập Block Public Access đều được bật.
- CloudWatch chưa thiết lập thời gian lưu trữ nhật ký cụ thể.
- Trường cấu hình vị trí lưu kết quả của Athena Workgroup trả về null.
- Việc kiểm tra IAM xác nhận Role đang được sử dụng, không phải đánh giá toàn bộ chính sách phân quyền của Role.

Báo cáo chi tiết: [T06 – Bảo mật và thống kê tài nguyên](T06-aws-security-resource-inventory.md).

## 10. Tổng hợp kết quả dọn dẹp CloudFormation

CloudFormation Stack đã được xóa thành công trong nhiệm vụ T07.

| Tài nguyên | Trạng thái sau cleanup |
|---|---|
| CloudFormation Stack | Đã xóa |
| Glue Workflow | Không còn trong danh sách |
| Ba Glue Triggers | Thuộc phạm vi tài nguyên được Stack quản lý |
| Glue Jobs | Còn 2 |
| Glue Crawlers | Còn 2 |
| Glue Database | Còn tồn tại |
| S3 Bucket | Còn tồn tại |

Các tài nguyên xử lý và lưu trữ dữ liệu được giữ lại để bàn giao cho trưởng nhóm.

Đây là quá trình cleanup một phần, chưa phải dọn dẹp toàn bộ tài nguyên AWS của dự án.

Cần kiểm tra trực tiếp danh sách Trigger để xác nhận không còn Trigger của dự án trước khi hoàn tất cleanup cuối kỳ.

Báo cáo chi tiết: [T07 – Dọn dẹp CloudFormation](T07-cloudformation-cleanup.md).

## 11. Kiểm tra tài liệu và minh chứng

Tại thời điểm kiểm tra ngày 28/12/2026 lúc 01:40:10 (UTC+7), kết quả thống kê như sau:

| Nội dung | Số lượng |
|---|---:|
| Báo cáo từ T01 đến T07 | 7 |
| Ảnh minh chứng | 41 |
| File kết quả kiểm thử T02 | 4 |
| File kết quả xuất từ AWS của T05 | 6 |
| File kết quả xuất từ AWS của T06 | 6 |
| Tổng số file kết quả | 16 |

Sau khi bổ sung báo cáo T08, bộ tài liệu của thành viên Trần Nguyễn Tân Tiến gồm:

- 8 file báo cáo.
- 41 ảnh minh chứng.
- 16 file kết quả kiểm thử và thống kê tài nguyên.

Đường dẫn lưu trữ:

- Báo cáo: `tuan_4/docs/`
- Ảnh minh chứng: `tuan_4/evidence/tien/`
- Kết quả kiểm thử: `tuan_4/results/tien/`
- Truy vấn SQL: `tuan_4/sql/`

Nhiệm vụ T08 tập trung tổng hợp kết quả và bàn giao tài liệu, sử dụng các minh chứng đã thu thập từ T01 đến T07 mà không phát sinh thêm tài nguyên AWS hoặc ảnh minh chứng mới.

## 12. Lịch sử Git và SHA commit

Repository:

https://github.com/24110066-hue/AWS-Glue-ETL-Project

Nhánh thực hiện: `main`.

### T01 – Kiểm tra Repository và môi trường

Commit SHA:

`c76dd41d526813ae4c6acb94af406235ad80d71e`

[Chi tiết commit T01](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/c76dd41d526813ae4c6acb94af406235ad80d71e)

### T02 – Kiểm thử PySpark

Commit SHA:

`ff65895eb8f87d5b1c919b1c1f5acb70af2e3378`

[Chi tiết commit T02](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/ff65895eb8f87d5b1c919b1c1f5acb70af2e3378)

### T03 – Kiểm tra dữ liệu Athena

Commit SHA:

`352730aacd61c3eb8819a749c674047cf9855bc8`

[Chi tiết commit T03](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/352730aacd61c3eb8819a749c674047cf9855bc8)

### T04 – Kiểm tra tối ưu hóa ETL

Commit SHA:

`1cffba10295e8b37285b4ce18605668dc6da005c`

[Chi tiết commit T04](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/1cffba10295e8b37285b4ce18605668dc6da005c)

### T05 – Kiểm tra Workflow và CloudFormation

Commit SHA:

`6f2af9b3af6e9d5684ea89b37da6e593c0dbfddf`

[Chi tiết commit T05](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/6f2af9b3af6e9d5684ea89b37da6e593c0dbfddf)

### T06 – Kiểm tra bảo mật và thống kê tài nguyên

Commit SHA:

`c4c7e7807da860e7365a7a95a4a91e9c5d2d927a`

[Chi tiết commit T06](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/c4c7e7807da860e7365a7a95a4a91e9c5d2d927a)

### T07 – Báo cáo và minh chứng cleanup

Commit cập nhật báo cáo tiếng Việt T06 và T07:

`098cbcb7c85301efe563fdab81937fd7607c0bf6`

[Chi tiết commit báo cáo](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/098cbcb7c85301efe563fdab81937fd7607c0bf6)

Commit bổ sung ảnh minh chứng cleanup:

`79948e784d9bf7b2477adf08cae0895746f373be`

[Chi tiết commit minh chứng T07](https://github.com/24110066-hue/AWS-Glue-ETL-Project/commit/79948e784d9bf7b2477adf08cae0895746f373be)

### T08 – Tổng hợp và bàn giao

SHA commit của nhiệm vụ T08 sẽ được bổ sung vào báo cáo tổng hợp cuối kỳ sau khi hoàn thành commit và push.

## 13. Bàn giao công việc cho trưởng nhóm

Thành viên Trần Nguyễn Tân Tiến bàn giao các nội dung:

- Kết quả 43 bài kiểm thử PySpark.
- Kết quả 7 truy vấn kiểm tra dữ liệu Athena.
- Kết quả đối chiếu dữ liệu Baseline và Optimized.
- Báo cáo đánh giá hiệu năng và chi phí ước tính.
- Kết quả kiểm tra Workflow, Trigger và CloudFormation.
- Kết quả kiểm tra bảo mật và thống kê tài nguyên.
- Kết quả dọn dẹp CloudFormation.
- Báo cáo, ảnh minh chứng và lịch sử Git của từng nhiệm vụ.

Các công việc còn lại của trưởng nhóm Nguyễn Hữu Vinh:

- Kiểm tra và lưu trữ dữ liệu cần thiết phục vụ báo cáo và demo.
- Hoàn thành cleanup các tài nguyên AWS còn lại.
- Tổng hợp báo cáo Tuần 4 và báo cáo cuối kỳ.
- Tổng hợp Worklog thực tế của hai thành viên.
- Tổng hợp SHA commit của từng nhiệm vụ.
- Hoàn thiện sơ đồ kiến trúc và video demo.

Do CloudFormation Stack đã được xóa trong T07, phần trình diễn Workflow có thể sử dụng các minh chứng đã thu thập. Nếu cần trình diễn trực tiếp, nhóm phải triển khai lại tài nguyên cần thiết và thực hiện cleanup sau khi hoàn thành.

## 14. Ghi nhận thời gian thực hiện

Thời gian thực hiện được ghi nhận thông qua nhật ký START và END của từng nhiệm vụ trên PowerShell.

Thời gian thực tế của thành viên Tiến sẽ được tổng hợp cùng với thời gian thực tế của trưởng nhóm sau khi toàn bộ công việc Tuần 4 hoàn thành.

Không sử dụng thời gian dự kiến để thay thế thời gian thực tế.

## 15. Công cụ AI hỗ trợ

ChatGPT được sử dụng để hỗ trợ:

- Hướng dẫn xây dựng các bước kiểm thử.
- Phân tích lỗi môi trường PySpark.
- Hỗ trợ xây dựng truy vấn SQL và lệnh AWS CLI.
- Giải thích kết quả kiểm thử và thông số hiệu năng.
- Hỗ trợ tính toán chi phí ước tính.
- Hỗ trợ trình bày và rà soát báo cáo.

Các thao tác thực thi, kiểm thử, thu thập minh chứng và cập nhật GitHub được thực hiện trên môi trường thực tế của dự án.

## 16. Kết luận

Thành viên Trần Nguyễn Tân Tiến đã thực hiện các nhiệm vụ kiểm thử, đánh giá tối ưu hóa, kiểm tra bảo mật, thống kê tài nguyên và dọn dẹp CloudFormation trong Tuần 4.

Các kết quả nổi bật:

- 43/43 bài kiểm thử PySpark thành công.
- 7/7 truy vấn kiểm tra dữ liệu Athena đạt yêu cầu.
- Xử lý 10.100 bản ghi nguồn và thu được 9.867 bản ghi hợp lệ theo tiêu chí kiểm tra.
- Không phát hiện bản ghi trùng lặp sau xử lý.
- Giảm 11,11% thời gian thực thi ETL.
- Giảm 11,06% mức tiêu thụ DPU.
- Giảm 87,50% số đối tượng đầu ra.
- Giảm 64,46% dung lượng lưu trữ đầu ra.
- Triển khai và kiểm tra thành công CloudFormation Workflow.
- Hoàn thành dọn dẹp CloudFormation.
- Tổng hợp 8 báo cáo, 41 ảnh minh chứng và 16 file kết quả.

Kết quả kiểm thử xác nhận quy trình ETL hoạt động thành công, dữ liệu đầu ra đáp ứng các tiêu chí chất lượng được kiểm tra và phiên bản Optimized đạt hiệu quả tốt hơn trong lần thực thi đối chiếu.

Các tài liệu, kết quả kiểm thử và ảnh minh chứng được tổng hợp để bàn giao cho trưởng nhóm hoàn thiện báo cáo cuối kỳ.

**Kết quả: Hoàn thành nội dung kiểm thử, đánh giá và bàn giao phần công việc của thành viên Trần Nguyễn Tân Tiến trong Tuần 4.**