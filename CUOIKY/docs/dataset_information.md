
# THÔNG TIN DATASET NIST OSCAL

## 1. Nguồn dữ liệu

- Tên dataset: NIST OSCAL Content
- Đơn vị phát hành: National Institute of Standards and Technology (NIST)
- Repository: https://github.com/usnistgov/oscal-content
- Nhánh tải: main
- Ngày tải: 10/10/2026
- Chuẩn sử dụng: NIST SP 800-53 Revision 5
- Định dạng dữ liệu: JSON

## 2. Các file sử dụng

1. NIST_SP-800-53_rev5_catalog.json
2. NIST_SP-800-53_rev5_PRIVACY-baseline_profile.json
3. NIST_SP-800-53_rev5_PRIVACY-baseline-resolved-profile_catalog.json


## 3. Kết quả kiểm tra và xử lý dữ liệu

Bộ dữ liệu được sử dụng là NIST OSCAL Content, bao gồm nội dung NIST SP 800-53 Revision 5.2.0 ở định dạng JSON.

Kết quả kiểm tra ban đầu:
- Full Catalog: 324 control cấp chính.
- Privacy Resolved Catalog: 81 control cấp chính.
- Không phát hiện ID trùng lặp trong 324 control cấp chính của Full Catalog.

Kết quả xử lý có tính cả control enhancement:
- Full Catalog: 324 control cấp chính và 872 control enhancement, tổng cộng 1.196 bản ghi.
- Privacy Resolved Catalog: 81 control cấp chính và 15 control enhancement, tổng cộng 96 bản ghi.

Các số liệu trên phản ánh cách trích xuất và thống kê dữ liệu trong phạm vi đề tài. Control enhancement được tính riêng, không được xem là control cấp chính độc lập.

Privacy Baseline Profile là tệp mô tả lựa chọn và cấu hình kiểm soát, không phải một catalog đã được phân giải.


## 4. Kiểm tra tính toàn vẹn

Sử dụng thuật toán SHA-256 để kiểm tra dữ liệu.

File kết quả:
results/dataset_manifest.csv

## 5. Giấy phép sử dụng

- Giấy phép: CC0 1.0 Universal (Public Domain Dedication).
- Nguồn xác minh: oscal-content-main/LICENSE.md.
- Dữ liệu thuộc phạm vi công cộng tại Hoa Kỳ vì là sản phẩm của Chính phủ Hoa Kỳ. Repository áp dụng CC0 1.0 trên phạm vi toàn cầu trong giới hạn pháp luật cho phép.
- Cho phép sao chép, chỉnh sửa và phân phối, kể cả cho mục đích thương mại, mà không cần xin phép.
- CC0 không ảnh hưởng đến quyền sáng chế, nhãn hiệu hoặc quyền riêng tư của bên thứ ba.
- Dữ liệu không kèm bảo đảm. Không được ngụ ý NIST chứng thực hoặc tài trợ cho đề tài.
- Tham khảo: https://creativecommons.org/publicdomain/zero/1.0/
## 6. Khả năng tái lập

Môi trường thực hiện:
- Hệ điều hành: Windows 11.
- Python: 3.12.7.
- Thư viện Python: requirements.txt.

Thông tin kiểm tra tính toàn vẹn dữ liệu được lưu trong:
results/dataset_manifest.csv

Manifest ghi nhận tên tệp, SHA256, kích thước, loại tài liệu OSCAL, phiên bản và thời điểm kiểm tra.

Việc chạy lại chương trình trong cùng môi trường đã cho kết quả đánh giá Baseline giống nhau ở 25/25 bản ghi đối với bốn trường Likelihood, Impact, Risk và Rationale.

Tuy nhiên, SHA256 của toàn bộ tệp CSV trước và sau khi chạy lại không giống nhau. Do đó, chỉ xác nhận tính nhất quán của các trường đánh giá đã kiểm tra, chưa khẳng định hai tệp giống nhau hoàn toàn ở mức byte.

## 7. Thông tin phiên bản GitHub

- Repository: https://github.com/usnistgov/oscal-content
- Repository release: v1.5.0
- Commit ngắn: 78650f0
- Commit SHA đầy đủ:78650f02ad9321bb7b817846f8fbd4f2bcd620de
- Ghi chú: Đã ghi nhận mã commit của repository, nhưng chưa xác minh bản ZIP tải về tương ứng chính xác với commit này.
- Phiên bản nội dung OSCAL ghi nhận trong manifest: 5.2.0.
