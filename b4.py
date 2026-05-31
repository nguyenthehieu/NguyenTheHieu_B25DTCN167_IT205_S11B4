product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")

            for index, product in enumerate(product_list, start=1):
                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{index}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Trạng thái: {status}"
                )

    elif choice == "2":
        product_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()

        product = None

        for item in product_list:
            if item["product_id"] == product_id:
                product = item
                break

        if product is None:
            print("Không tìm thấy sản phẩm cần bán")
            continue

        buy_quantity = input("Nhập số lượng khách mua: ")

        if not buy_quantity.isdigit() or int(buy_quantity) <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue

        buy_quantity = int(buy_quantity)

        if buy_quantity > product["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue

        product["quantity"] -= buy_quantity
        product["sold"] += buy_quantity

        total_amount = buy_quantity * product["price"]

        print("Bán hàng thành công")
        print("Khách cần thanh toán:", total_amount)

    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

        product = None

        for item in product_list:
            if item["product_id"] == product_id:
                product = item
                break

        if product is None:
            print("Không tìm thấy sản phẩm cần nhập kho")
            continue

        import_quantity = input( "Nhập số lượng nhập thêm: ")

        if not import_quantity.isdigit() or int(import_quantity) <= 0:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue

        product["quantity"] += int(import_quantity)

        print("Nhập kho thành công")

    elif choice == "4":
        total_revenue = 0
        total_sold = 0
        max_sold = -1
        best_seller = ""

        print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")

        for index, product in enumerate(product_list, start=1):
            revenue = product["price"] * product["sold"]

            print(
                f"{index}. {product['product_name']} | "
                f"Đã bán: {product['sold']} | "
                f"Doanh thu: {revenue}"
            )

            total_revenue += revenue
            total_sold += product["sold"]

            if product["sold"] > max_sold:
                max_sold = product["sold"]
                best_seller = product["product_name"]

        if total_sold == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller}")

    elif choice == "5":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")