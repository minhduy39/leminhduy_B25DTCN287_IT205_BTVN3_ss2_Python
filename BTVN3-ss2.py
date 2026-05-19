# [PHÂN TÍCH VÀ XỬ LÝ EDGE CASES]:
# 1. Chặn dữ liệu trống/space bằng phương thức `.strip()`.
# 2. Giới hạn tuổi sinh học con người hợp lệ: từ 0 đến 150 tuổi.
# 3. Sử dụng cấu trúc rẽ nhánh để kiểm tra an toàn (Guard Clause) trước khi xử lý,
#    ngăn chặn triệt để việc in phiếu khám khi dữ liệu đầu vào không hợp lệ.

input_name = input("Nhập Họ và tên bệnh nhân: ")
input_age = input("Nhập Tuổi của bệnh nhân: ")

patient_age = int(input_age)
sanitized_name = input_name.strip()

if sanitized_name == "" or patient_age < 0 or patient_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
    exit()
else:
    if patient_age < 6:
        classification = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif patient_age >= 80:
        classification = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        classification = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."

print("             PHIẾU KHÁM BỆNH ĐIỆN TỬ              ")
print(f" Bệnh nhân   : {sanitized_name}")
print(f" Tuổi        : {patient_age} tuổi")
print(f" Phân luồng  : {classification}")
