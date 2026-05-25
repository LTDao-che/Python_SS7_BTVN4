import sys

# Bước 1: Nhập và kiểm tra số lượng phiếu đăng ký cần xử lý
try:
    num_tickets = int(input("Nhập số lượng phiếu đăng ký cần xử lý: ").strip())
except ValueError:
    print("Số lượng phiếu đăng ký không hợp lệ")
    sys.exit()

# Xử lý Bẫy 1: Số lượng phiếu không hợp lệ (nhỏ hơn hoặc bằng 0)
if num_tickets <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
    sys.exit()

# Bước 2: Duyệt qua từng phiếu đăng ký bằng vòng lặp for
for i in range(1, num_tickets + 1):
    print(f"\n--- Nhập thông tin cho phiếu đăng ký thứ {i} ---")
    raw_registration = input("Nhập chuỗi thông tin đăng ký: ")
    
    # Tách chuỗi dữ liệu thô dựa trên dấu gạch đứng '|'
    parts = raw_registration.split("|")
    
    # Xử lý Bẫy 2: Chuỗi nhập vào không đủ hoặc thừa phần tử cấu trúc (Phải có đúng 4 phần)
    if len(parts) != 4:
        print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
        continue
        
    # Trích xuất, dọn dẹp khoảng trắng rìa và chuẩn hóa định dạng ban đầu
    student_name = parts[0].strip().title()
    course_name  = parts[1].strip().title()
    student_id   = parts[2].strip().upper()
    email        = parts[3].strip().lower()
    
    # Xử lý Bẫy 3: Kiểm tra tính hợp lệ của cấu trúc Email (phải chứa ký tự '@')
    if "@" not in email:
        print("Email không hợp lệ. Bỏ qua phiếu này")
        continue
        
    # Xử lý Bẫy 4: Kiểm tra độ dài tối thiểu của Mã học viên (phải từ 5 ký tự trở lên)
    if len(student_id) < 5:
        print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
        continue
        
    # Xử lý Nghiệp vụ: Sinh mã xác nhận tự động (Ví dụ: RK-001_PYTHON-BASIC)
    # Chuyển tên khóa học thành chữ hoa và thay thế khoảng trắng bằng dấu gạch ngang
    course_upper_dashed = course_name.upper().replace(" ", "-")
    confirmation_code = f"{student_id}_{course_upper_dashed}"
    
    # Bước 3: In kết quả báo cáo đã được chuẩn hóa ra màn hình
    print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
    print(f"Học viên: {student_name}")
    print(f"Khóa học: {course_name}")
    print(f"Mã học viên: {student_id}")
    print(f"Email: {email}")
    print(f"Mã xác nhận: {confirmation_code}")
    print("=======================================")