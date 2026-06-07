import json
import os

FILE_NAME = "data.json"

def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            return json.load(f)
    return []


def save_data(students):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(students, f, ensure_ascii=False, indent=4)


def tinh_diem_tb(toan, ly, hoa):
    return round((toan + ly + hoa) / 3, 2)


def xep_loai(diem_tb):
    if diem_tb < 5:
        return "Yếu"
    elif diem_tb < 7:
        return "Trung Bình"
    elif diem_tb < 8:
        return "Khá"
    else:
        return "Giỏi"


def nhap_diem(mon):
    while True:
        try:
            diem = float(input(f"Nhập điểm {mon}: "))
            if 0 <= diem <= 10:
                return diem
            print("Điểm phải từ 0 đến 10!")
        except:
            print("Dữ liệu không hợp lệ!")

def hien_thi_ds(students):
    if not students:
        print("Danh sách sinh viên trống!")
        return

    print("\n{:<10}{:<25}{:<10}{:<10}{:<10}{:<10}{:<15}".format(
        "Mã SV", "Tên", "Toán", "Lý", "Hóa", "TB", "Xếp loại"))

    print("-" * 90)

    for sv in students:
        print("{:<10}{:<25}{:<10}{:<10}{:<10}{:<10}{:<15}".format(
            sv["id"],
            sv["ten"],
            sv["diem_toan"],
            sv["diem_ly"],
            sv["diem_hoa"],
            sv["diem_tb"],
            sv["xep_loai"]
        ))
def them_sv(students):
    while True:
        ma_sv = input("Nhập mã SV: ").strip()

        if any(sv["id"] == ma_sv for sv in students):
            print("Mã sinh viên đã tồn tại!")
        else:
            break

    ten = input("Nhập tên sinh viên: ")

    toan = nhap_diem("Toán")
    ly = nhap_diem("Lý")
    hoa = nhap_diem("Hóa")

    diem_tb = tinh_diem_tb(toan, ly, hoa)

    sv = {
        "id": ma_sv,
        "ten": ten,
        "diem_toan": toan,
        "diem_ly": ly,
        "diem_hoa": hoa,
        "diem_tb": diem_tb,
        "xep_loai": xep_loai(diem_tb)
    }

    students.append(sv)
    save_data(students)

    print("Thêm sinh viên thành công!")


def cap_nhat_sv(students):
    ma_sv = input("Nhập mã SV cần cập nhật: ")

    for sv in students:
        if sv["id"] == ma_sv:

            print("Nhập điểm mới:")

            sv["diem_toan"] = nhap_diem("Toán")
            sv["diem_ly"] = nhap_diem("Lý")
            sv["diem_hoa"] = nhap_diem("Hóa")

            sv["diem_tb"] = tinh_diem_tb(
                sv["diem_toan"],
                sv["diem_ly"],
                sv["diem_hoa"]
            )

            sv["xep_loai"] = xep_loai(sv["diem_tb"])

            save_data(students)

            print("Cập nhật thành công!")
            return

    print("Không tìm thấy sinh viên!")

def xoa_sv(students):
    ma_sv = input("Nhập mã SV cần xóa: ")

    for sv in students:
        if sv["id"] == ma_sv:
            confirm = input(
                f"Bạn có chắc muốn xóa {sv['ten']}? (y/n): ")

            if confirm.lower() == "y":
                students.remove(sv)
                save_data(students)
                print("Xóa thành công!")
            else:
                print("Đã hủy xóa.")
            return

    print("Không tìm thấy sinh viên!")

def tim_kiem_sv(students):
    keyword = input("Nhập mã SV hoặc tên cần tìm: ").lower()

    ket_qua = []

    for sv in students:
        if (keyword in sv["id"].lower() or
                keyword in sv["ten"].lower()):
            ket_qua.append(sv)

    if ket_qua:
        hien_thi_ds(ket_qua)
    else:
        print("Không tìm thấy sinh viên!")
def sap_xep_sv(students):
    print("\n1. Điểm TB giảm dần")
    print("2. Tên tăng dần (A-Z)")

    choice = input("Chọn: ")

    if choice == "1":
        students.sort(key=lambda x: x["diem_tb"], reverse=True)

    elif choice == "2":
        students.sort(key=lambda x: x["ten"].lower())

    else:
        print("Lựa chọn không hợp lệ!")
        return

    save_data(students)

    print("Sắp xếp thành công!")
    hien_thi_ds(students)

def thong_ke(students):
    thongke = {
        "Giỏi": 0,
        "Khá": 0,
        "Trung Bình": 0,
        "Yếu": 0
    }

    for sv in students:
        thongke[sv["xep_loai"]] += 1

    print("\n===== THỐNG KÊ HỌC LỰC =====")

    for loai, so_luong in thongke.items():
        print(f"{loai}: {so_luong}")

def max_min_sv(students):
    if not students:
        print("Danh sách rỗng!")
        return

    max_tb = max(sv["diem_tb"] for sv in students)
    min_tb = min(sv["diem_tb"] for sv in students)

    ds_max = [sv for sv in students if sv["diem_tb"] == max_tb]
    ds_min = [sv for sv in students if sv["diem_tb"] == min_tb]

    print("\n===== SINH VIÊN ĐIỂM CAO NHẤT =====")
    hien_thi_ds(ds_max)

    print("\n===== SINH VIÊN ĐIỂM THẤP NHẤT =====")
    hien_thi_ds(ds_min)

def phan_loai(students):
    if not students:
        print("Danh sách trống!")
        return

    print("\n===== PHÂN LOẠI HỌC LỰC =====")

    for sv in students:
        print(
            f"{sv['id']} - {sv['ten']} --> {sv['xep_loai']}"
        )

def menu():
    students = load_data()

    while True:
        print("\n========== QUẢN LÝ SINH VIÊN ==========")
        print("1. Hiển thị danh sách sinh viên")
        print("2. Thêm mới sinh viên")
        print("3. Cập nhật sinh viên")
        print("4. Xóa sinh viên")
        print("5. Tìm kiếm sinh viên")
        print("6. Sắp xếp danh sách sinh viên")
        print("7. Thống kê điểm TB")
        print("8. Liệt kê SV điểm TB cao nhất/thấp nhất")
        print("9. Phân loại học lực")
        print("10. Thoát")

        choice = input("Nhập lựa chọn: ")

        if choice == "1":
            hien_thi_ds(students)

        elif choice == "2":
            them_sv(students)

        elif choice == "3":
            cap_nhat_sv(students)

        elif choice == "4":
            xoa_sv(students)

        elif choice == "5":
            tim_kiem_sv(students)

        elif choice == "6":
            sap_xep_sv(students)

        elif choice == "7":
            thong_ke(students)

        elif choice == "8":
            max_min_sv(students)

        elif choice == "9":
            phan_loai(students)

        elif choice == "10":
            print("Thoát chương trình!")
            break

        else:
            print("Lựa chọn không hợp lệ!")


menu()