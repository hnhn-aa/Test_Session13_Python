array = []
choice = ""
index = 0

while True:
    choice = input('''
        QUẢN LÝ BÃI XE - SMART PARKING
    
    1. Thêm xe mới vào bãi
    2. Hiển thị danh sách xe trong bãi
    3. Tìm kiếm xe theo mã (id)
    4. Xóa xe khỏi bãi (khi xe ra)
    5. Thoát chương trình
    
    Nhập lựa chọn của bạn: 
''')
    match choice:
        case "1":
            input_id = index + 1
            input_type = input("Nhập loại xe: ").strip()

            if input_type == "":
                print("Loại xe không được để trống")
                continue
            
            input_owner = input("Nhập chủ xe: ").strip()

            if input_owner == "":
                print("Chủ xe không được để trống")
                continue

            new_user = {
                "id": input_id,
                "type": input_type,
                "owner": input_owner
            }

            array.append(new_user)
            print("Thêm người dùng thành công")
            index += 1
        case "2":
            if len(array) == 0:
                print("Bãi xe hiện đang trống!")
                continue
            
            print(f"{"ID":<5} | {"Loại xe":<20} | {"Chủ xe"}")
            print("-" * 40)
            for user in array:
                print(f"{user["id"]:<5} | {user["type"]:<20} | {user["owner"]}")
        case "3":
            if len(array) == 0:
                print("Bãi xe hiện đang trống!")
                continue

            input_id = input("Nhập ID cần tìm kiếm: ").strip()
            
            if input_id == "":
                print("ID không được để trống!")
                continue

            if not input_id.isdigit():
                print("Sai định dạng! ID phải là 1 số nguyên")
                continue

            check = False
            for user in array:
                if user["id"] == int(input_id):
                    check = True
                    print(user)
                    break
            if not check:
                print(f"Không tìm thấy xe có ID: {input_id}")    
        case "4":
            if len(array) == 0:
                print("Bãi xe hiện đang trống!")
                continue
            
            input_id = input("Nhập ID cần xóa: ")

            if input_id == "":
                print("ID không được để trống!")
                continue

            if not input_id.isdigit():
                print("Sai định dạng! ID phải là 1 số nguyên")
                continue

            check = False
            for user in array:
                if user["id"] == int(input_id):
                    check = True
                    array.remove(user)
                    print(f"Đã xóa xe {input_id} thành công!")
                    break
            if not check:
                print(f"Không tìm thấy xe để xóa")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập lại")
