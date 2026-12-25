# PHƯƠNG PHÁP ĐÁNH GIÁ RỦI RO QUYỀN RIÊNG TƯ

## 1. Mục đích

Tài liệu này quy định phương pháp đánh giá rủi ro quyền riêng tư trong môi trường làm việc từ xa giả lập, bao gồm ba tình huống: Video Meeting, BYOD và Cloud Storage.

Các đe dọa được xác định theo phương pháp LINDDUN và liên kết với các luồng dữ liệu trong sơ đồ DFD. Kết quả đánh giá được sử dụng để so sánh hai phương án Baseline và Improved.

## 2. Phương pháp tính điểm

Điểm rủi ro được xác định bằng công thức:

Risk Score = Likelihood × Impact

Trong đó:
- Likelihood là khả năng xảy ra đe dọa trong điều kiện giả định.
- Impact là mức độ ảnh hưởng đến quyền riêng tư nếu đe dọa xảy ra.

Cả hai yếu tố đều được đánh giá theo thang điểm từ 1 đến 5.

## 3. Tiêu chí Likelihood

| Điểm | Mức độ | Tiêu chí đánh giá |
|---|---|---|
| 1 | Rất thấp | Cần nhiều điều kiện đặc biệt, khó xảy ra trong môi trường giả lập. |
| 2 | Thấp | Có khả năng xảy ra nhưng cần điều kiện bổ sung hoặc quyền truy cập đặc biệt. |
| 3 | Trung bình | Có thể xảy ra khi cấu hình chưa phù hợp hoặc người dùng thao tác sai. |
| 4 | Cao | Dễ xảy ra khi thiếu biện pháp kiểm soát phù hợp. |
| 5 | Rất cao | Điều kiện dẫn đến đe dọa thường xuyên xuất hiện trong kịch bản giả định. |

## 4. Tiêu chí Impact

| Điểm | Mức độ | Tiêu chí đánh giá |
|---|---|---|
| 1 | Không đáng kể | Ảnh hưởng rất nhỏ, ít dữ liệu cá nhân bị tác động. |
| 2 | Nhỏ | Tiết lộ thông tin hạn chế, hậu quả dễ khắc phục. |
| 3 | Trung bình | Ảnh hưởng đến một số thông tin cá nhân hoặc lịch sử hoạt động. |
| 4 | Nghiêm trọng | Có thể tiết lộ dữ liệu nhạy cảm hoặc tạo hồ sơ theo dõi cá nhân. |
| 5 | Rất nghiêm trọng | Có thể dẫn đến giám sát kéo dài, mất kiểm soát dữ liệu hoặc hậu quả khó khắc phục. |


## 5. Phân loại mức rủi ro

| Risk Score | Mức rủi ro |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Very High |

Các ngưỡng phân loại trên được xây dựng theo quy ước của đề tài DT102 và thống nhất với tệp cấu hình configs/risk_scoring.json. Đây không phải là thang điểm đánh giá rủi ro chính thức của NIST hoặc LINDDUN.
  

## 6. Nguyên tắc đánh giá

Mỗi đe dọa phải có mã định danh, nhóm LINDDUN, luồng dữ liệu liên quan và mô tả tình huống phát sinh.

Điểm Likelihood phải được giải thích dựa trên điều kiện cấu hình, khả năng truy cập và cách xử lý dữ liệu trong môi trường giả lập.

Điểm Impact phải xét đến loại dữ liệu cá nhân, khả năng nhận diện hoặc liên kết thông tin, phạm vi người bị ảnh hưởng, thời gian lưu trữ và khả năng khắc phục hậu quả.

Các điểm số được ghi nhận là kết quả đánh giá dựa trên giả định, không được trình bày như xác suất xảy ra sự cố đã đo lường trong thực tế.


## 7. So sánh Baseline và Improved

Baseline thể hiện mức rủi ro được ước tính trong môi trường làm việc từ xa giả lập trước khi xem xét các biện pháp cải thiện.

Improved thể hiện mức rủi ro còn lại được ước tính theo giả định rằng các biện pháp kiểm soát đề xuất đã được triển khai và phát huy tác dụng.

Các biện pháp kiểm soát được đối chiếu với bộ dữ liệu NIST OSCAL. Việc tìm thấy mã kiểm soát trong catalog chỉ xác nhận sự tồn tại của tham chiếu, không chứng minh biện pháp đã được triển khai hoặc có hiệu quả thực tế.

Trong kịch bản Moderate, đề tài giả định Likelihood của mỗi đe dọa giảm 1 điểm, trong khi Impact được giữ nguyên. Đây là giả định phục vụ phân tích độ nhạy, chưa được xác minh bằng thực nghiệm.

Đề tài sử dụng ba kịch bản phân tích độ nhạy:
- Conservative: Likelihood không giảm.
- Moderate: Likelihood giảm 1 điểm.
- Optimistic: Likelihood giảm 2 điểm.

Likelihood sau điều chỉnh không được thấp hơn 1.

Kết quả so sánh Baseline và Improved chỉ phản ánh tác động của các giả định mô phỏng, không được sử dụng để khẳng định hiệu quả thực tế của biện pháp kiểm soát.

Các mã kiểm soát chưa xác minh được trong catalog phải được ghi nhận riêng và không được xem là biện pháp đã triển khai.

## 8. Giới hạn

Kết quả chỉ phản ánh các tình huống và giả định trong phạm vi đề tài. Không thể sử dụng kết quả để khẳng định mức độ an toàn hoặc tuân thủ pháp luật của một hệ thống làm việc từ xa thực tế.