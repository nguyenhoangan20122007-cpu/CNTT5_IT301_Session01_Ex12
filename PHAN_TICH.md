Phân tích và thiết kế công cụ ước lượng thời gian chạy báo cáo đêm

Câu 1. Đầu vào và đầu ra

normalize(complexity) nhận một chuỗi str. Dạng chuẩn hoặc cách viết tương đương trả về chuỗi chuẩn trong SUPPORTED. Dạng chưa hỗ trợ như "O(n^3)" hoặc "O(2^n)" trả về None.

estimate_steps(complexity, n) nhận chuỗi str và số lượng dữ liệu n kiểu int. Hàm chuẩn hóa chuỗi rồi trả về số bước kiểu int. Nếu n không dương hoặc lớp độ phức tạp không được hỗ trợ thì trả về None. Với n = 1, cả hai lớp có log vẫn trả về 1 bước. Với số lớn, phép tính số nguyên giữ kết quả chính xác. Chẳng hạn O(n²) với n = 2.000.000 cho 4.000.000.000.000 bước.

growth_ratio(complexity, n1, n2) nhận một chuỗi str và hai số nguyên int. Hàm dùng hai ước lượng đã chuẩn hóa và trả về tỉ lệ kiểu float, làm tròn một chữ số thập phân. Nếu một trong hai ước lượng là None thì trả về None. Nhờ quy ước ít nhất 1 bước, phép chia vẫn hợp lệ khi n1 = 1. Ước lượng số bước giữ kiểu int, kể cả với n lớn, trước khi tính tỉ lệ.

fits_window(complexity, n, steps_per_second, seconds) nhận chuỗi str và ba số nguyên int. Hàm trả về thông báo kiểu str. Nếu số bước cần nhỏ hơn hoặc bằng ngân sách thì thông báo “Kịp”, kèm số bước cần và số bước cho phép. Nếu vượt ngân sách thì thông báo “Không kịp”, kèm số bước cần và phần vượt. Với cách viết tương đương, hàm dùng ước lượng của dạng chuẩn. Với n = 1, hàm so sánh 1 bước. Kết quả lớn vẫn được so sánh bằng số nguyên. Nếu n không dương, hàm báo “Số lượng dữ liệu phải lớn hơn 0.” Nếu n hợp lệ nhưng lớp không được hỗ trợ, hàm báo “Không hỗ trợ độ phức tạp ….” và giữ nguyên chuỗi đầu vào sau khi bỏ khoảng trắng hai đầu.

Câu 2. Các bước chuẩn hóa

Bước 1. Bỏ mọi khoảng trắng, kể cả khoảng trắng giữa các ký tự.
Bước 2. Đổi chữ o ở đầu thành O.
Bước 3. Đổi N thành n.
Bước 4. Đổi ² thành ^2.
Bước 5. So sánh với từng dạng trong SUPPORTED sau khi bỏ khoảng trắng ở dạng đó. Nếu khớp, trả về dạng chuẩn ban đầu trong SUPPORTED để giữ đúng khoảng trắng. Nếu không khớp dạng nào, trả về None.

Cách viết | Sau bước 1 | Sau bước 2 | Sau bước 3 | Sau bước 4 | Kết quả bước 5
" o(log N) " | "o(logN)" | "O(logN)" | "O(logn)" | "O(logn)" | "O(log n)"
"O( n log n )" | "O(nlogn)" | "O(nlogn)" | "O(nlogn)" | "O(nlogn)" | "O(n log n)"
"O(n²)" | "O(n²)" | "O(n²)" | "O(n²)" | "O(n^2)" | "O(n^2)"

Câu 3. Mã giả cho estimate_steps

dạng chuẩn ← normalize(complexity)
Nếu dạng chuẩn là None hoặc n <= 0 thì trả về None
Nếu dạng chuẩn là O(1) thì trả về 1
Nếu dạng chuẩn là O(n) thì trả về n
Nếu dạng chuẩn là O(n^2) thì trả về n × n
số bước ← halvings(n)
Nếu dạng chuẩn là O(n log n) thì số bước ← n × số bước
Trả về max(1, số bước)

halvings đã thực hiện đúng phép chia nguyên n // 2 cho đến khi còn 1. Dùng lại hàm này giữ đúng cách đếm của Lesson 02 và tránh sai số làm tròn của log số thực. Với n = 1, hàm trả về 0 lần chia, nên estimate_steps cần áp dụng ngưỡng tối thiểu 1 bước.

Câu 4. Tỉ lệ tăng của O(n) và O(log n)

Với O(n), số bước bằng đúng n, nên tỉ lệ trước khi làm tròn luôn là n2 / n1. Hàm trả về giá trị này làm tròn một chữ số thập phân.

Với O(log n), tăng n lên một hệ số cố định chỉ làm tăng thêm một số nhỏ lượt chia. Khi n1 đã lớn, phần tăng này nhỏ so với số lượt chia ban đầu nên tỉ lệ gần 1. Chẳng hạn từ 1.000 lên 10.000, O(n) cho tỉ lệ 10.0, còn O(log n) tăng từ 9 lên 13 lượt. Tỉ lệ 13 / 9 làm tròn thành 1.4.

Câu 5. Độ phức tạp theo số lượng dữ liệu n

halvings chạy O(log n) lượt vì mỗi bước chia đôi n và lấy phần nguyên.

estimate_steps chạy O(log n) đối với O(log n) và O(n log n) vì gọi halvings đúng một lần. Với O(1), O(n) và O(n^2), hàm chỉ dùng một số cố định phép toán nên thời gian theo n là O(1) theo cách đếm phép toán của bài. Việc chuẩn hóa phụ thuộc vào độ dài chuỗi ghi độ phức tạp, độc lập với n.

Ước lượng O(n²) với n = 2.000.000 chỉ cần một phép nhân số nguyên, cho kết quả 4.000.000.000.000. Con số này là số bước ước lượng của báo cáo. Công cụ chỉ tính công thức nên vẫn trả kết quả ngay.
