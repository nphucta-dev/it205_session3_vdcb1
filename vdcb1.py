"""
lỗi nằm ở total_buget = 0 nằm trong vòng lặp nên mỗi lần vòng lặp chạy vòng lặp mới sẽ
gán total_budget = 0
"""

print("---- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ----")

total_budget = 0              # khởi tạo 1 lần, ngoài vòng lặp


for employee_number in range(1, 4):
    print("Đang xử lý nhân viên số", employee_number)
    salary = int(input("  Nhập mức lương (VND): "))
    total_budget += salary         # cộng dồn vào biến tích lũy


print(f"→ KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ: {total_budget} VND")