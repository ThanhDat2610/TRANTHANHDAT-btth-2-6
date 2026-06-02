grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def print_student():
    print("""
--- BẢNG ĐIỂM HỌC SINH ---
Mã SV | Tên Học Sinh        | Điểm Toán | Điểm Anh | ĐTB
-----------------------------------------------------------------------
""")

    for student in grade_book:
        total_score = (student["info"][0] + student["info"][1]) / 2

        print(
            f'{student["id"]:<5} | '
            f'{student["name"]:<20} | '
            f'{student["info"][0]:<9} | '
            f'{student["info"][1]:<8} | '
            f'{total_score:.2f}'
        )

    print("-----------------------------------------------------------------------")


def add_student():
    while True:
        new_id = input("Nhap ma hoc sinh moi: ").strip().upper()

        if new_id == "":
            print("Khong duoc nhap khoang trang")
            continue

        is_exist = False

        for student in grade_book:
            if student["id"] == new_id:
                is_exist = True
                break

        if is_exist:
            print(f"Lỗi: Mã học sinh {new_id} đã tồn tại! Vui lòng nhập mã khác.")
            continue

        new_name = input("Nhap ten hoc sinh: ").strip()

        if new_name == "":
            print("Ten hoc sinh khong duoc de trong")
            continue

        new_math_score = float(input("Nhap diem Toan: "))
        new_english_score = float(input("Nhap diem Anh: "))

        new_student = {
            "id": new_id,
            "name": new_name,
            "info": (new_math_score, new_english_score)
        }

        grade_book.append(new_student)

        print(f"Da them hoc sinh {new_id} thanh cong!")
        break


def update_student():
    update_id = input("Nhap ma hoc sinh can cap nhat: ").strip().upper()

    found_student = None

    for student in grade_book:
        if student["id"] == update_id:
            found_student = student
            break

    if found_student is None:
        print("Khong tim thay hoc sinh")
        return

    new_math_score = float(input("Nhap diem Toan moi: "))
    new_english_score = float(input("Nhap diem Anh moi: "))

    # Tao tuple moi de thay the tuple cu
    found_student["info"] = (new_math_score, new_english_score)

    print("Cap nhat diem thanh cong!")


def delete_student():
    delete_id = input("Nhap ma hoc sinh can xoa: ").strip().upper()

    found_student = None

    for student in grade_book:
        if student["id"] == delete_id:
            found_student = student
            break

    if found_student is None:
        print("Khong tim thay hoc sinh")
        return

    grade_book.remove(found_student)

    print("Xoa hoc sinh thanh cong!")


while True:
    choice = input("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
Chọn chức năng (1-5):
""")

    match choice:
        case "1":
            print_student()

        case "2":
            add_student()

        case "3":
            update_student()

        case "4":
            delete_student()

        case "5":
            print("Da thoat chuong trinh")
            break

        case _:
            print("Moi nhap lai")