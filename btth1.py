cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print('='*50)
    print('             SHOP CART MANAGER SYSTEM              ')
    print('='*50)
    print('1. Xem chi tiết giỏ hàng & tính tiền tổng')
    print('2. Thêm mới sản phẩm / Cộng dồn số lượng')
    print('3. Câp nhật số lượng sản phẩm')
    print('4. Xoá sản phẩm khỏi giỏ hàng')
    print('5. Thoát chương trình')
    print('='*50)
    choice = input('Mời bạn chọn chức năng (1-5): ')
    match choice: 
        case '1':
            if len(cart_items) == 0:
                print("\nGiỏ hàng hiện đang trống")
            else:
                print("\n" + "-"*23 + " CHI TIẾT GIỎ HÀNG " + "-"*23)
                print(f'{'STT':<3} | {'Mã SP':<3} | {'Tên Sản phẩm':^20} | {'SL':<2} | {'Đơn giá':^10} | {'Thành tiền':<10}')
                print('-'*65)
                stt = 1
                total_cost = 0
                total_amount = 0
                for item in cart_items:
                    cost = 0
                    cost = item['number'] * item['price']
                    print(
                        f"{stt:<3} | "
                        f"{item['id']:<5} | "
                        f"{item['name']:<20} | "
                        f"{item['number']:<2} | "
                        f"{item['price']:<10} | "
                        f"{cost:<10}"
                    )
                    total_amount += item['number']
                    total_cost += cost
                    stt += 1
                print('-'*65)
                print(f'\n=> Tổng số lượng sản phẩm trong giỏ: {total_amount}')
                print(f'=> TỔNG TIỀN THANH TOÁN {total_cost}')
        case '2':
            add_id = input("\nNhập mã sản phẩm: ")
            found = False
            for item in cart_items:
                if add_id == item['id']:
                    while True:
                        try:
                            add_amount = int(input("Nhập số lượng cần thêm: "))
                            if add_amount < 0:
                                print("\nSố lượng không hợp lệ")
                                continue
                            else:
                                item['number'] += add_amount
                                print('=> Đã tăng lên số lượng')
                                break
                        except ValueError:
                            print("\nSố lượng không hợp lệ")
                            continue
                    found = True
                    break
            if not found: 
                item_name = input("Nhập tên sản phẩm: ")
                while True:
                    try:
                        add_amount = int(input("Nhập số lượng cần thêm: "))
                        add_cost = int(input("Nhập đơn giá sản phẩm: "))
                        if add_amount < 0 or add_cost < 0:
                            print("\nSố lượng hoặc đơn giá không hợp lệ")
                            continue
                        else:
                            cart_items.append([add_id, item_name, add_amount, add_cost])
                            print('=> Thêm sản phẩm mới thành công')
                            break
                    except ValueError:
                        print("\nSố lượng hoặc đơn giá không hợp lệ")
                        continue
        case '3':
            found = False
            search_id = input("\nNhập mã sản phẩm: ")
            for item in cart_items:
                if search_id == item['id']:
                    found = True
                    while True:
                        try:
                            quantity_update = int(input("Nhập số lượng cần cập nhật: "))
                            if quantity_update < 0:
                                print("\nSố lượng không hợp lệ")
                                continue
                            else:
                                item['number'] = quantity_update
                                print("=> Cập nhập số lượng thành công")
                                break
                        except ValueError:
                            print("\nSố lượng không hợp lệ")
                            continue
            if not found:
                print("\nMã sản phẩm không tồn tại")
        case '4':
            delete_item = input("Nhập mã sản phẩm muốn xoá: ")
            found = False
            for item in cart_items: 
                if delete_item == item['id']:
                    found = True
                    cart_items.remove(item)
                    print("=> Xoá sản phẩm thành công")
            if not found:
                print("\nMã sản phẩm không tồn tại")
        case '5':
            print('=> Thoát chương trình <=')
            break
        case _:
            print('\nLựa chọn không hợp lệ')