# (1) Phân tích và thiết kế giải pháp
# Input:
    # raw_data: Chuỗi (String) chứa thông tin nhân viên (phân tách bằng | và ;), có khoảng trắng thừa và sai định dạng.
    # choice: Lựa chọn menu (String), giúp tránh lỗi crash khi nhập chữ.
    # find_id: Mã ID cần tìm (String).
# Output:
    # Case 1: Chuỗi dữ liệu thô nguyên bản.
    # Case 2: Bảng báo cáo căn lề chuẩn, thông tin đã được làm sạch và ẩn số điện thoại.
    # Case 3: Bảng thông tin chi tiết của nhân viên tìm thấy (hoặc báo lỗi nếu sai ID).
    # Case 4: Thông báo thoát chương trình hoặc cảnh báo nhập sai.

# Đề xuất giải pháp:
    # Tách dữ liệu: Dùng .split('|') và .split(';') kết hợp gán bung (Unpacking) trực tiếp vào biến đơn để không tạo biến List.
    # Làm sạch & Chuẩn hóa: Dùng .strip() xóa khoảng trắng, .upper() viết hoa ID/Phòng ban, và .title() viết hoa chữ cái đầu Họ tên.

# BẮT ĐẦU
#     VÒNG LẶP:
#         Hiển thị Menu và nhận 'choice' từ người dùng
#         XÉT 'choice':
#             Nếu '1': In chuỗi gốc 'raw_data'
#             Nếu '2': 
#                 In tiêu đề bảng (Mã NV, Tên, Phòng, SĐT) căn lề trái bằng F-string
#                 Duyệt qua từng nhân viên trong 'raw_data.split('|')':
#                     Tách thành id_nv, name, phone, dept bằng '.split(';')'
#                     Chuẩn hóa (.strip(), .upper(), .title())
#                     Xóa dấu '-' trong phone, kiểm tra bằng .isdigit()
#                     Nếu hợp lệ -> phone_display = "******" + phone[6:]
#                     Nếu không -> phone_display = "Invalid Format"
#                     In dòng dữ liệu dùng F-string căn lề trái
#             Nếu '3':
#                 Nhập 'find_id', chuẩn hóa (.strip().upper())
#                 Đặt cờ hiệu 'find = False'
#                 Duyệt qua từng nhân viên để đối chiếu 'id_nv' đã chuẩn hóa
#                 Nếu trùng khớp:
#                     Đặt 'find = True', chuẩn hóa thông tin và in bảng dữ liệu nhân viên đó
#                     Dừng vòng lặp (break)
#                 Nếu 'find' vẫn bằng False: In báo lỗi "Không tìm thấy"
#             Nếu '4': In lời chào và THOÁT vòng lặp
#             Trường hợp khác (case _): In "Lựa chọn không hợp lệ!"
# KẾT THÚC



raw_data = " eMP-001; nguyen van a ;0987654321; sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu và in báo cáo")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn (1-4):")

    match choice:
        case '1':
            print("\nChuỗi gốc ban đầu:")
            print(f"'{raw_data}")
        case '2':
            print(f"\n{'MÃ NV':<10} | {'HỌ VÀ TÊN':<20} | {'PHÒNG BAN':<10} | {'SỐ ĐIỆN THOẠI':<15}")
            print("-" * 65)
        
            for staff in raw_data.split('|'):
                id_nv, name, phone, dept = staff.split(';')

                id_nv = id_nv.strip().upper()
                name = name.strip().title()
                dept = dept.strip().upper()

                phone_clean = phone.strip().replace('-', '')
                # isdigit(): Kiểm tra chuỗi có hoàn toàn là chữ số hay không.

                if phone_clean.isdigit():
                    phone_display = "******" + phone_clean[6:]
                else:
                    phone_display = "Invalid Format"

                print(f"{id_nv:<10} | {name:<20} | {dept:<10} | {phone_display:<15}")
        case '3':
            find_id = input('Nhập ID cần tìm:').strip().upper()
            find=False

            for staff in raw_data.split('|'):
                id_nv, name, phone, dept = staff.split(';')

                id_nv = id_nv.strip().upper()

                if id_nv == find_id:
                    find = True
                    name = name.strip().title()
                    dept = dept.strip().upper()
                    print('\n===== THÔNG TIN NHÂN VIÊN =====')
                    print(f"\n{'MÃ NV':<10} | {'HỌ VÀ TÊN':<20} | {'PHÒNG BAN':<10} |")
                    print(f"{id_nv:<10} | {name:<20} | {dept:<10} |")
                    break
                
            if not find:
                print(f"\nKhông tìm thấy nhân viên có ID {find_id}")
        case '4':
            print("KẾT THÚC CHƯƠNG TRÌNH  （づ￣3￣）づ╭❤️～")
            break
        case _:
            print("Lựa chọn không hợp lệ,vui lòng nhập lại (┬┬﹏┬┬)")