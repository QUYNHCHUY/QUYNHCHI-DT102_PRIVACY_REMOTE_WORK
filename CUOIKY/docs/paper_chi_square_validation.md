
# DOI 10.1093/cybsec/tyaf010
# Kiểm tra tái lập Chi-square

## 1. Nguồn dữ liệu

Bài báo: Work from home and privacy challenges:
what do workers face and what are they doing about it?

Nguồn: Table 2, trang 8.
Số người tham gia khảo sát: 214.

Dữ liệu sử dụng là số đếm tổng hợp được công bố
trong bài báo, không phải dữ liệu khảo sát cá nhân.

## 2. Phương pháp

Sử dụng Python và SciPy 1.18.1.

Kiểm định Pearson Chi-square trên bảng 2x2,
không áp dụng hiệu chỉnh Yates.

Mức ý nghĩa: alpha = 0.05.

Cramer's V được tính theo công thức:
V = sqrt(chi2 / N), với N = 214.

## 3. Kết quả đối chiếu

| Nhóm | Chi-square bài báo | Chi-square tái tính | p-value |
|---|---:|---:|---:|
| Audio | 0.9890 | 0.9899 | 0.319762 |
| Video | 5.1425 | 5.1425 | 0.023348 |
| Data | 7.1420 | 7.1420 | 0.007530 |
| Autonomy | 19.8660 | 19.8659 | 0.000008 |

Kết quả cho thấy ba nhóm Video, Data và
Autonomy có p-value nhỏ hơn 0.05.
Nhóm Audio không có ý nghĩa thống kê.

## 4. Kiểm tra Cramer's V

| Nhóm | Bài báo | Tái tính |
|---|---:|---:|
| Audio | 0.0537 | 0.0680 |
| Video | 0.1450 | 0.1550 |
| Data | 0.1730 | 0.1827 |
| Autonomy | 0.2920 | 0.3047 |

Các giá trị Cramer's V chưa trùng khớp.

Với N = 214 và Pearson Chi-square không
hiệu chỉnh Yates, kết quả tái tính là các
giá trị ở cột cuối.

Cần tiếp tục xác minh công thức hoặc cách
tính được tác giả sử dụng trước khi kết luận
nguyên nhân khác biệt.

## 5. Giới hạn tái lập

Đây là tái tính kiểm định từ các bảng tần số
được công bố, không phải tái phân tích
dữ liệu khảo sát cá nhân gốc.

Kết quả không chứng minh hiệu quả thực tế
của các biện pháp kiểm soát trong dự án DT102.

## 6. Tệp minh chứng

- src/41_reproduce_chi_square.py
- results/paper_reproduction/chi_square_reproduction.csv
- requirements.txt
## 7. Sai khác trong đối chiếu Cramér's V

Trong quá trình tái tính các kiểm định Chi-square từ số liệu tổng hợp được công bố tại Table 2 của bài báo, các giá trị Pearson Chi-square thu được gần như trùng khớp với số liệu gốc. Tuy nhiên, các giá trị Cramér's V tính lại chưa trùng khớp với các giá trị được công bố.

| Nhóm | Chi-square công bố | Cramér's V công bố | Cramér's V tính lại |
|---|---:|---:|---:|
| Audio | 0.9890 | 0.0537 | 0.0680 |
| Video | 5.1425 | 0.1450 | 0.1550 |
| Data | 7.1420 | 0.1730 | 0.1827 |
| Autonomy | 19.8660 | 0.2920 | 0.3047 |

Với bảng tần số 2 × 2 có tổng số quan sát N = 214, nghiên cứu sử dụng công thức:

Cramér's V = √(χ²/N)

Kết quả tính lại cho thấy các giá trị Cramér's V không khớp với số liệu công bố trong bài báo. Nguyên nhân của sự khác biệt chưa được xác minh. Do đó, dự án giữ nguyên cả số liệu công bố và số liệu tính lại, đồng thời ghi nhận đây là một hạn chế trong quá trình tái lập.

Các phép tính hiện tại sử dụng số đếm tổng hợp từ bài báo, không sử dụng dữ liệu khảo sát cấp cá nhân. Vì vậy, kết quả chỉ xác nhận việc tái tính các thống kê có thể kiểm tra từ dữ liệu đã công bố, không chứng minh đã tái lập toàn bộ quy trình phân tích ban đầu.