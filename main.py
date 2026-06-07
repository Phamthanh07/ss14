students_list = []
def menu():
        print("\n===== MENU =====")
        print("1. Nhập sinh viên")
        print("2. Hiển thị danh sách")
        print("3. Tìm kiếm theo tên")
        print("0. Thoát")
def input_student():
    global students_list
    number = int(input("Nhap so luong sinhh viên : "))
    for i in range(number):
        print(f"Nhap thong tin sinh vien thứ {i+1}")
        id_std = int(input("Nhap vao ma sinh vien : "))
        name_std = (input("Nhap vao ten sinh vien : "))
        age_std = int(input("Nhap vao tuoi sinh vien : "))
        sv = {
        "id" : id_std,
        "name" : name_std,
        "age" : age_std,

        }
        students_list.append(sv)
    print("Them thanh cong")
def show_student():
    global students_list
    if students_list == []:
        print("Không có sinh viên")
    for std in students_list:
        print(f"id : {std["id"]} name : {std["name"]} age : {std["age"]}")
def find_student():
    global students_list
    find_std = input("Nhap ten sinh vien ban muon tim : ")
    found = False
    for std in students_list:
        if (find_std.lower() in std["name"].lower()):
            print(f"TIM THAY SINH VIEN CO : id : {std["id"]} name : {std["name"]} age : {std["age"]}")
            found = True
    if not found:
        print("Khong co sinh vien")
def main():
    while True:
        menu()
        choice = input("Nhap chuc nang ban chon : ")
        match choice:
            case "1":
                input_student()
            case "2":
                show_student()
            case "3":
                find_student()
            case "0":
                print("Thoat chuong trinh")
                break
            case _:
                print("Khong hop le")
main()