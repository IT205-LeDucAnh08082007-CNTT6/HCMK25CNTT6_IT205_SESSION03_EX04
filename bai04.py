# 1. PHÂN TÍCH VÀ ĐỀ XUẤT GIẢI PHÁP

# Phân tích Input/Output
# - Input: Số lượng nhân sự mới từ bàn phím, nhận vào dạng chuỗi và cần ép kiểu sang số nguyên (int).
# - Output: 
#   + Nếu nhập số 0: In thông báo thoát phần mềm và bẻ gãy vòng lặp.
#   + Nếu nhập số âm: In thông báo lỗi và bắt nhập lại ngay lập tức.
#   + Nếu nhập số dương: In thông báo thành công và kết thúc chương trình.

# Đề xuất các giải pháp tạo vòng lặp kiểm tra dữ liệu
# +-----------------------------------+-----------------------------------+-----------------------------------+
# | Giải pháp                         | Độ ngắn gọn của code              | Mức độ dễ hiểu đối với người đọc  |
# +-----------------------------------+-----------------------------------+-----------------------------------+
# | Cách 1: Vòng lặp vô hạn kết hợp   | Ngắn gọn hơn vì chỉ cần gọi hàm   | Cần tư duy logic vì dùng cấu trúc |
# | lệnh break (While True)          | input() một lần duy nhất bên trong| break để thoát, nhưng là pattern  |
# |                                   | thân vòng lặp.                   | cực kỳ phổ biến.                 |
# +-----------------------------------+-----------------------------------+-----------------------------------+
# | Cách 2: Vòng lặp có điều kiện     | Dài dòng hơn vì phải viết lệnh    | Rất dễ hiểu và gần gũi với ngôn   |
# | kiểm tra từ đầu (While condition)| input() hai lần (trước vòng lặp và| ngữ tự nhiên theo kiểu "Trong khi |
# |                                   | bên trong thân vòng lặp).        | số lượng <= 0 thì...".          |
# +-----------------------------------+-----------------------------------+-----------------------------------+

# Chốt lựa chọn: Chọn Cách 1 (Vòng lặp vô hạn While True).
# Lý do: Tối ưu hơn về mặt viết code, tránh việc phải lặp lại đoạn lệnh input() tận hai lần như Cách 2. Code nhìn gọn gàng, sạch sẽ và đúng phong cách xử lý dữ liệu đầu vào của Python.


# 2. TRIỂN KHAI CODE PYTHON

print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")

# Áp dụng giải pháp vòng lặp vô hạn While True để bắt nhập lại đến khi đúng
while True:
    new_employees_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))

    if new_employees_count == 0:
        print("Đã thoát phần mềm nha bạn Minh")
        break
    elif new_employees_count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.\n")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {new_employees_count} nhân sự mới!")
        break

print("--- CHƯƠNG TRÌNH KẾT THÚC ---")