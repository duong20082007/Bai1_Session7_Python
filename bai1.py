student_name ="  nguYEn vAn a   "
student_code = "  rk-001-python  "
email = " Student01@GMAIL.COM  "

student_name.strip()
student_name.title()

student_code.strip()
student_code.upper()

email.strip()
email.lower()

print("Ho ten:", student_name)
print("Mã học vien:", student_code)
print("Email:", email)

# Phân tích: 
# Khi một chuỗi được tạo ra , nội dung bên trong vùng nhớ của nó không bị thay đổi
# Khi bạn gọi các lệnh student_name.strip() hay student_code.upper(), Py kh hề sửa trục tiếp lên chuỗi gốc. Thay vào đó nó xử lý và tạo ra 1 chuỗi hoàn 
# toàn mới mang kết quả đã chuẩn hóa 
# Tuy nhiên trong đoạn code trên các phương thức này được gọi là trơ trọi. Vì bạn kh gán chuỗi mới đó vào đâu cả nên kết quả vừa tạo ra lập tức vào hư không
# và bị hệ thống bỏ qua. Các biến student_name, student_code và emailkhi được lệnh print gọi đến vẫn chỉ trỏ về vùng nhớ của những chuỗi lộn xộn ban đầu

# Sửa code 
student_name = "   nguYEn vAn a   "
student_code = "   rk-001-python   "
email = "   Student01@GMAIL.COM   "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)