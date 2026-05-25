student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

# Áp dụng Method Chaining và gán lại giá trị để ghi đè vào bộ nhớ
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print(f"Họ tên: {student_name}")
print(f"Mã học viên: {student_code}")
print(f"Email: {email}")