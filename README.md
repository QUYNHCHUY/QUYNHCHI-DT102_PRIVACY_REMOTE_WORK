# DT102 - ĐÁNH GIÁ QUYỀN RIÊNG TƯ TRONG LÀM VIỆC TỪ XA

## 1. Giới thiệu

Đề tài nghiên cứu các nguy cơ ảnh hưởng đến quyền riêng tư khi làm việc từ xa, thông qua ba tình huống:

- Video Meeting: Họp trực tuyến.
- BYOD: Sử dụng thiết bị cá nhân cho công việc.
- Cloud Storage: Lưu trữ và chia sẻ dữ liệu trên đám mây.

Dự án kết hợp Data Flow Diagram (DFD), phương pháp mô hình hóa đe dọa LINDDUN và danh mục kiểm soát NIST OSCAL để nhận diện, phân loại và đánh giá các nguy cơ quyền riêng tư.

## 2. Bài báo khoa học tham khảo

Alashwali, E., Peca, J., Lanyon, M., & Cranor, L. F. (2025).

Work from home and privacy challenges: what do workers face and what are they doing about it?

Journal of Cybersecurity.

DOI: https://doi.org/10.1093/cybsec/tyaf010

Dự án tái tính một số thống kê tổng hợp từ bài báo và xây dựng mô hình đánh giá đe dọa riêng.

Bài báo là nghiên cứu khảo sát người lao động, không phải thuật toán chấm điểm rủi ro. Vì vậy, các tỷ lệ khảo sát không được xem là kết quả đo hiệu quả của mô hình đề xuất.

## 3. Nguồn dữ liệu

- Bài báo khoa học về quyền riêng tư khi làm việc tại nhà.
- NIST OSCAL Content: https://github.com/usnistgov/oscal-content
- Bộ luồng dữ liệu DFD được xây dựng cho ba tình huống.
- Bộ giả thuyết đe dọa LINDDUN.
- Bảng ánh xạ giữa đe dọa và kiểm soát OSCAL.

Các dữ liệu tình huống và điểm rủi ro là dữ liệu mô hình hóa phục vụ nghiên cứu, không phải số liệu quan sát từ hệ thống doanh nghiệp thực tế.

## 4. Cấu trúc dự án

- data/: Dữ liệu đầu vào và bảng ánh xạ.
- src/: Mã nguồn Python.
- results/: Kết quả phân tích, thử nghiệm và biểu đồ.
- docs/: Tài liệu phương pháp và đối chiếu bài báo.
- oscal-content-main/: Nội dung OSCAL tham khảo.
- requirements.txt: Danh sách thư viện Python.

## 5. Môi trường

Môi trường đã sử dụng để kiểm thử:

- Windows.
- Python 3.12.7.
- Visual Studio Code.
- PowerShell.

Dự án sử dụng Python và các file CSV/JSON.

## 6. Cài đặt

Mở Terminal tại thư mục gốc dự án.

Tạo môi trường ảo nếu chưa có:

    python -m venv .venv

Kích hoạt trên PowerShell:

    .\.venv\Scripts\Activate.ps1

Cài đặt thư viện:

    python -m pip install -r requirements.txt

Lưu ý: Việc cài đặt thành công phụ thuộc vào môi trường và chính sách bảo mật của máy.

## 7. Chạy demo

Chạy chương trình demo tổng hợp:

    python .\src\40_demo_midterm.py

Chương trình hiển thị thống kê bài báo, số lượng đe dọa, kết quả đánh giá rủi ro, phân tích độ nhạy, kiểm tra lặp lại và Evidence-Gated Risk.

## 8. Chạy kiểm thử

Kiểm tra tính nhất quán của các kết quả:

    python .\src\54_final_integration_test.py

Kiểm tra chuỗi liên kết DFD - LINDDUN - OSCAL:

    python .\src\55_validate_full_traceability.py

Đối chiếu mã kiểm soát OSCAL:

    python .\src\56_validate_oscal_catalog.py

Kiểm tra công thức ba kịch bản:

    python .\src\53_validate_experiment_formulas.py

Kiểm tra tính toàn vẹn của các file thử nghiệm:

    python .\src\52_validate_experiment_manifest.py

Các lệnh trên kiểm tra những file kết quả đã có. Chúng không thay thế toàn bộ quy trình tạo dữ liệu từ đầu.

## 9. Tái tạo kết quả rủi ro và thử nghiệm

Tính lại kết quả rủi ro giả định:

    python .\src\23_calculate_improved_risk.py

Tạo lại ba kịch bản phân tích độ nhạy:

    python .\src\25_run_sensitivity_experiments.py

Kiểm tra tính lặp lại trên cùng môi trường:

    python .\src\29_check_reproducibility.py

Lưu ý: Các lệnh tái tạo sẽ ghi lại các file kết quả tương ứng. Nên sao lưu trước khi chạy.

## 10. Kết quả hiện tại

- 12 luồng dữ liệu DFD.
- 25 giả thuyết đe dọa LINDDUN.
- 79 dòng ánh xạ LINDDUN - OSCAL.
- 57 dòng ánh xạ được đánh giá phù hợp sơ bộ.
- 25/25 đe dọa có ít nhất một ánh xạ phù hợp sơ bộ.
- 13/13 kiểm thử tích hợp PASS.
- 13/13 kiểm thử truy vết PASS.
- 10/10 kiểm thử danh mục OSCAL PASS.
- 75/75 bản ghi phân tích độ nhạy đúng công thức.
- Ba lần chạy lặp lại có cùng SHA256 trên cùng môi trường.

Tổng điểm rủi ro:

| Phương án | Tổng điểm |
| --- | ---: |
| Baseline | 310 |
| Conservative | 310 |
| Moderate - giả định | 223 |
| Optimistic - giả định | 136 |
| Evidence-Gated hiện tại | 310 |

## 11. Giới hạn nghiên cứu

- Điểm rủi ro được tính theo thang Likelihood x Impact do mô hình đặt ra.
- Các mức giảm rủi ro trong ba kịch bản là giả định để phân tích độ nhạy.
- Chưa có bằng chứng triển khai và đo hiệu quả kiểm soát trên hệ thống thực tế.
- Các ánh xạ OSCAL được đánh giá phù hợp sơ bộ, chưa phải xác nhận hiệu quả.
- Vẫn còn 17 ánh xạ Needs Review.
- Kiểm tra Repeatability được thực hiện trên cùng một môi trường, chưa chứng minh khả năng tái lập trên nhiều nền tảng.
- Các thống kê bài báo được đối chiếu từ dữ liệu tổng hợp đã công bố, không tái lập toàn bộ khảo sát từ dữ liệu người tham gia.

## 12. Tài liệu bổ sung

- docs/dataset_information.md
- docs/risk_assessment_methodology.md
- docs/paper_review_vi.md
- docs/paper_chi_square_validation.md
- docs/paper_vs_project_comparison.md

## 13. Kết luận

Dự án xây dựng quy trình có thể truy vết từ luồng dữ liệu, đe dọa quyền riêng tư đến kiểm soát được đề xuất và điểm rủi ro. Mô hình Evidence-Gated được sử dụng để phân biệt kết quả cải thiện theo giả định với mức giảm có bằng chứng xác minh.

Kết quả hiện tại hỗ trợ phân tích và minh họa phương pháp, chưa chứng minh mức giảm rủi ro thực tế trong môi trường doanh nghiệp.
