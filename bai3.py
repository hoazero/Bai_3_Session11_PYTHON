# (1) PHÂN TÍCH VÀ THIẾT KẾ GIẢI PHÁP

# 1. INPUT / OUTPUT:
#    - Input: choice (str), product_id (str), product_name (str), price/quantity (str -> int).
#    - Output: Danh sách sản phẩm định dạng trực quan hoặc thông báo lỗi/thành công.

# 2. ĐỀ XUẤT GIẢI PHÁP:
#    - Chuẩn hóa mã: Dùng .strip().upper() loại bỏ khoảng trắng và viết hoa (Bẫy 1).
#    - Kiểm tra trùng (Bẫy 2) & Tồn tại (Bẫy 3): Duyệt vòng lặp qua product_list bằng biến cờ found.
#    - Validate số (Bẫy 4): Dùng .isdigit() và ép kiểu int; kiểm tra điều kiện > 0 (chặn chữ, số âm, số 0).
#    - Sai menu (Bẫy 5): Dùng cấu trúc match-case với nhánh mặc định case _.

# 3. THIẾT KẾ THUẬT TOÁN (PSEUDOCODE):
#    - Menu 1 (Xem): Kiểm tra trống -> In danh sách dùng enumerate().
#    - Menu 2 (Thêm): Nhập id (chuẩn hóa, check trùng) -> Nhập tên -> Nhập giá/số lượng (check > 0) -> append().
#    - Menu 3 (Sửa): Nhập target_id -> Nếu thấy: Nhập + validate thông tin mới -> Gán đè -> break. Lỗi -> Báo tìm thấy.
#    - Menu 4 (Xóa): Nhập target_id -> Nếu thấy: pop(index) -> break. Lỗi -> Báo tìm thấy.
#    - Menu 5 (Thoát): break vòng lặp True.

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]


choice = 0

while choice != 5:
    choice = input('''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
____: ''')

    if choice.isdigit() != True:
        print('Nhập từ số nguyên 1-5')
    else:
        choice = int(choice)
        match choice:
            case 1:
                if not product_list:
                    print('Danh sách sản phẩm hiện đang trống.')
                    
                else:
                    for i, product in enumerate(product_list, 1):
                        print(f'{i}. Mã SP: {product['product_id']} | Tên: {product['product_name']}| Giá: {product['price']} | Số lượng: {product['quantity']}')

            case 2:
                product_id = input('Nhập mã sản phẩm: ').strip().upper()
                product_name = input('Nhập tên sản phẩm: ').strip()

                is_exist = False

                for product in product_list:
                    if product['product_id'] == product_id:
                        is_exist = True
                        break

                if is_exist:
                    print("Mã sản phẩm đã tồn tại")

                else:
                    while True:
                        price = input('Nhập giá sản phẩm: ')

                        if price.isdigit() and int(price) > 0:
                            price = int(price)
                            break
                        else:
                            print('Giá sản phẩm phải là số nguyên dương')

                    while True:
                        quantity = input("Nhập số lượng sản phẩm: ")

                        if quantity.isdigit() and int(quantity) > 0:
                            quantity = int(quantity)
                            break
                        else:
                            print("Số lượng phải là số nguyên dương")

                    new_product = {
                        'product_id': product_id,
                        'product_name': product_name,
                        'price': price,
                        'quantity': quantity
                    }

                    product_list.append(new_product)

                    print("Thêm sản phẩm thành công")

            case 3:
                target_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
            
                found = False
                for item in product_list:
                    if item['product_id'] == target_id:
                        found = True
                        
                        new_name = input("Nhập tên sản phẩm mới: ").strip()
                        if not new_name:
                            print("Lỗi: Tên sản phẩm không được để trống!")
                            break 
                            
                        new_price_str = input("Nhập giá sản phẩm mới: ").strip()
                        if not new_price_str.isdigit() or int(new_price_str) <= 0:
                            print("Lỗi: Giá/Số lượng không hợp lệ")
                            break
                            
                        new_qty_str = input("Nhập số lượng sản phẩm mới: ").strip()
                        if not new_qty_str.isdigit() or int(new_qty_str) <= 0:
                            print("Lỗi: Giá/Số lượng không hợp lệ")
                            break
                        
                        item['product_name'] = new_name
                        item['price'] = int(new_price_str)
                        item['quantity'] = int(new_qty_str)
                        print("-> Cập nhật thông tin sản phẩm thành công!")
                        break
                if not found:
                    print("Không tìm thấy mã sản phẩm cần cập nhật!")

            case 4:
                target_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
            
                found = False
                for index, item in enumerate(product_list):
                    if item['product_id'] == target_id:
                        found = True
                        product_list.pop(index) 
                        print(f"-> Đã xóa sản phẩm {target_id} thành công!")
                        break
                
                if not found:
                    print("Không tìm thấy mã sản phẩm cần xoá!")

            case 5:
                print('Thoát chương trình')

            case _:
                print('Lỗi! nhập lại')