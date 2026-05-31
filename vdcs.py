
number_of_forms = int(input("Nhập số lượng phiếu đăng ký: "))
if number_of_forms <= 0:
    print("Số lượng phiếu đăng ký không hợp lệ")
else:

    for form_index in range(1, number_of_forms + 1):

        print(f"\n--- Phiếu đăng ký {form_index} ---")

        registration = input(
            "Nhập thông tin (Họ tên | Khóa học | Mã HV | Email): "
        )

        parts = registration.strip().split("|")

        if len(parts) != 4:
            print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
            continue

   
        parts = [item.strip() for item in parts]

        student_name = parts[0].title()
        course_name = parts[1].title()
        student_code = parts[2].upper()
        email = parts[3].lower()

        if "@" not in email:
            print("Email không hợp lệ. Bỏ qua phiếu này")
            continue

        if len(student_code) < 5:
            print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
            continue

        course_code = course_name.upper().replace(" ", "-")
        confirm_code = f"{student_code}_{course_code}"
        
        
        
        
        
        
        print("\n===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
        print("Học viên:", student_name)
        print("Khóa học:", course_name)
        print("Mã học viên:", student_code)
        print("Email:", email)
        print("Mã xác nhận:", confirm_code)