# Tuần 3 – Infrastructure as Code

**Người thực hiện:** Nguyễn Hữu Vinh – 24110066

## 1. Mục tiêu
Mô tả cấu hình tự động hóa Glue bằng CloudFormation YAML để có thể kiểm tra, quản lý phiên bản và tái sử dụng cấu hình.

## 2. Phạm vi template
File: [`glue-workflow.yaml`](../infra/glue-workflow.yaml).

Template mô tả workflow và ba trigger scheduled/conditional, tham chiếu crawler và job đã tồn tại. Workflow giới hạn concurrency 1; trigger được cấu hình StartOnCreation. Lịch mặc định là `cron(30 17 21 12 ? 2026)`. Workflow sử dụng tag dự án và chủ sở hữu. Template không phải bộ IaC dựng toàn bộ S3, IAM, crawler và job từ đầu.

## 3. Kiểm tra
- cfn-lint phiên bản 1.58.0: exit code 0.
- AWS CloudFormation validate-template: PASS.

Lệnh tham khảo để tái kiểm tra khi có phiên AWS CLI hợp lệ:

```bash
cfn-lint tuan_3/infra/glue-workflow.yaml
aws cloudformation validate-template --template-body file://tuan_3/infra/glue-workflow.yaml --region us-east-1
```

## 4. Giới hạn
Chưa triển khai CloudFormation stack thực tế. Workflow đang chạy được tạo trực tiếp trên AWS; kết quả validation không chứng minh stack có thể deploy thành công. Không triển khai chồng lên tài nguyên cùng tên đang tồn tại. Khi triển khai sau này cần kiểm tra quyền Learner Lab, tên tài nguyên, tham số lịch và kế hoạch cleanup.

## 5. Minh chứng
Nhóm ảnh 40–43 trong `../evidence/vinh/` ghi nhận quá trình kiểm tra cấu hình/IaC và trạng thái trigger trước khi chạy theo lịch.
