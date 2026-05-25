raw_input = "   nGuyen vaN aN  ;  2004   "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")
    print("=====================================")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    match choice:
        case "1":
            print("\nDữ liệu gốc:")
            print(raw_input)

        case "2":
            parts = raw_input.split(";")
            name = parts[0].strip().title()
            birth_year = int(parts[1].strip())
            age = 2026 - birth_year

            print("\n=== THÔNG TIN CHUẨN HÓA ===")
            print(f"Họ tên: {name}")
            print(f"Năm sinh: {birth_year}")
            print(f"Tuổi: {age}")

        case "3":
            parts = raw_input.split(";")

            name = parts[0].strip().title()
            birth_year = parts[1].strip()

            name_parts = name.split()

            last_name = name_parts[0]
            middle_name = name_parts[1]
            first_name = name_parts[-1]

            email = (last_name[0] + middle_name[0] + first_name).lower() + "@company.com"
            member_id = first_name.upper() + birth_year[-2:]

            print("\n===== THẺ THÀNH VIÊN =====")
            print(f"{'Họ tên:':<12} {name}")
            print(f"{'Email:':<12} {email}")
            print(f"{'Member ID:':<12} {member_id}")
            print("==========================")

        case "4":
            print("Tạm biệt! Chương trình kết thúc.")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")