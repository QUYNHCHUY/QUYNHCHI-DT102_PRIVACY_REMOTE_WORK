# ĐỐI CHIẾU BÀI BÁO GỐC VỚI DỰ ÁN DT102

## 1. Phương pháp nghiên cứu của bài báo gốc

Bài báo *Work from home and privacy challenges: what do workers face and what are they doing about it?* nghiên cứu những vấn đề quyền riêng tư mà người lao động gặp phải khi làm việc tại nhà.

Nhóm tác giả thực hiện khảo sát 214 người lao động tại Hoa Kỳ, sử dụng 14 tình huống thuộc bốn nhóm: âm thanh, hình ảnh, dữ liệu và quyền tự chủ.

Dữ liệu được phân tích bằng thống kê mô tả, kiểm định Chi-square và phân tích định tính nhằm tìm hiểu mức độ phổ biến của các tình huống xâm phạm quyền riêng tư, cảm giác khó chịu và những biện pháp tự bảo vệ của người lao động.

## 2. Phương pháp thực hiện của dự án DT102

Dự án DT102 xây dựng một khung phân tích rủi ro quyền riêng tư cho ba tình huống làm việc từ xa:

- Video Meeting.
- BYOD.
- Cloud Storage.

Dự án sử dụng phương pháp LINDDUN để nhận diện các giả thuyết đe dọa quyền riêng tư, kết hợp dữ liệu NIST OSCAL để tìm kiếm và ánh xạ các biện pháp kiểm soát có liên quan.

Hệ thống được triển khai bằng Python, sử dụng dữ liệu CSV và các chương trình tự xây dựng để xử lý, phân tích và trực quan hóa kết quả.

## 3. Bảng so sánh

| Tiêu chí | Bài báo gốc | Dự án DT102 |
|---|---|---|
| Mục tiêu | Khảo sát trải nghiệm và hành vi bảo vệ quyền riêng tư | Xây dựng khung phân tích đe dọa và rủi ro quyền riêng tư |
| Dữ liệu | Khảo sát 214 người lao động | NIST OSCAL Content và các kịch bản mô hình hóa |
| Phương pháp | Khảo sát, thống kê, Chi-square, phân tích định tính | DFD, LINDDUN, ánh xạ OSCAL, chấm điểm rủi ro |
| Phạm vi | 14 tình huống thuộc bốn nhóm | Ba kịch bản Video Meeting, BYOD, Cloud Storage |
| Kết quả | Tỷ lệ trải nghiệm, khó chịu và áp dụng biện pháp bảo vệ | Danh sách đe dọa, ánh xạ kiểm soát, điểm rủi ro và hướng dẫn |
| Kiểm chứng | Dữ liệu khảo sát thực tế | Kiểm tra dữ liệu, tính nhất quán, độ nhạy và tính lặp lại |

## 4. Kết quả đối chiếu đã thực hiện

Dự án đã xây dựng chương trình Python tính lại bảy tỷ lệ thống kê từ các số đếm được công bố trong bài báo.

Kết quả cho thấy cả bảy tỷ lệ tính lại đều khớp với tỷ lệ công bố sau khi làm tròn đến một chữ số thập phân.

Đây là hoạt động kiểm tra số liệu tổng hợp, chưa phải tái lập toàn bộ quy trình khảo sát, kiểm định thống kê hoặc phân tích định tính của bài báo.

## 5. Phần tự xây dựng trong dự án

Dự án đã tự xây dựng các thành phần:

1. Ba mô hình luồng dữ liệu DFD cho môi trường làm việc từ xa.
2. Danh sách 25 giả thuyết đe dọa quyền riêng tư theo LINDDUN.
3. Quy trình ánh xạ đe dọa với các kiểm soát được mô tả trong NIST OSCAL.
4. Phương pháp chấm điểm rủi ro Baseline và mô phỏng Residual Risk.
5. Ba kịch bản phân tích độ nhạy Conservative, Moderate và Optimistic.
6. Kiểm tra coverage, traceability, tính lặp lại và đánh giá hướng dẫn người dùng ở mức nội bộ.

## 6. Hạn chế

Bài báo gốc dựa trên dữ liệu khảo sát người lao động, trong khi dự án DT102 chủ yếu dựa trên mô hình hóa và dữ liệu kiểm soát NIST OSCAL.

Vì vậy, điểm rủi ro của dự án không thể so sánh trực tiếp với các tỷ lệ khảo sát của bài báo.

Mức giảm rủi ro trong kịch bản Improved là kết quả mô phỏng theo giả định, chưa được chứng minh bằng việc triển khai kiểm soát thực tế.

Dự án cũng chưa thực hiện khảo sát người dùng hoặc kiểm thử usability với người tham gia độc lập.

## 7. Kết luận

Dự án DT102 kế thừa bối cảnh và các vấn đề quyền riêng tư được bài báo gốc xác định, sau đó mở rộng theo hướng xây dựng khung đánh giá rủi ro dựa trên LINDDUN và NIST OSCAL.

Đóng góp của dự án nằm ở việc mô hình hóa luồng dữ liệu, nhận diện đe dọa, liên kết kiểm soát và hỗ trợ đánh giá rủi ro có khả năng truy vết.

Chưa có bằng chứng để kết luận mô hình của dự án đạt kết quả tốt hơn bài báo gốc. Để đưa ra kết luận đó, cần thiết kế phép đánh giá có tiêu chí chung và dữ liệu kiểm chứng phù hợp.