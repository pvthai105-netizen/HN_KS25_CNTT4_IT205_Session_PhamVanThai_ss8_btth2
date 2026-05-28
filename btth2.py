# logic chương trình đầu tiên triển khai vòng lặp while True để liên tục hiển thị menu chính cho người dùng nhập lựa chọn
# chức năng 1 dùng để nhập dữ liệu sản phẩm và hiển thị báo cáo thống kê
# cho người dùng nhập tên shop tên sản phẩm mô tả sản phẩm danh mục sản phẩm và danh sách từ khóa
# sử dụng strip để loại bỏ khoảng trắng đầu cuối dữ liệu
# tên sản phẩm được chuẩn hóa bằng title để viết hoa chữ cái đầu mỗi từ
# danh mục sản phẩm được chuyển sang chữ thường bằng lower
# danh sách từ khóa được tách bằng split(",") sau đó dùng strip để chuẩn hóa từng từ khóa
# sử dụng len để đếm độ dài mô tả và số lượng từ khóa
# sử dụng lower và upper để chuyển đổi mô tả sản phẩm sang chữ thường và chữ hoa
# chức năng 2 dùng để chuẩn hóa tên shop
# loại bỏ khoảng trắng đầu cuối sau đó chuyển toàn bộ sang chữ thường bằng lower
# thay toàn bộ khoảng trắng giữa các từ bằng dấu gạch ngang
# nếu tên shop chưa có tiền tố shop- thì thêm vào đầu chuỗi
# chức năng 3 dùng để kiểm tra mã giảm giá hợp lệ
# kiểm tra mã giảm giá không được rỗng
# không được chứa khoảng trắng
# độ dài phải từ 6 đến 12 ký tự
# mã giảm giá phải viết hoa toàn bộ
# mã giảm giá chỉ được chứa chữ cái và chữ số
# mã giảm giá phải bắt đầu bằng SALE
# nếu mã giảm giá hợp lệ thì append vào danh sách mã giảm giá
# chức năng 4 dùng để tìm kiếm và thay thế từ khóa trong mô tả sản phẩm
# sử dụng in để kiểm tra từ khóa có tồn tại trong mô tả hay không
# dùng count để đếm số lần xuất hiện
# dùng replace để thay thế từ khóa
# chức năng 5 dùng để thoát chương trình bằng break

product_data = {}
discount_codes = []

while True:

    choice = input("""+===========================================================+
|           HỆ THỐNG QUẢN LÝ NỘI DUNG SHOPEE                |
+===========================================================+
| 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê          |
| 2. Chuẩn hóa tên shop                                    |
| 3. Kiểm tra mã giảm giá hợp lệ                           |
| 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm     |
| 5. Thoát chương trình                                    |
+===========================================================+
> Mời bạn chọn chức năng (1-5): """).strip()

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
        continue

    match choice:

        case "1":

            shop_name = input("Nhập tên shop: ").strip()

            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue

            product_name = input("Nhập tên sản phẩm: ").strip().title()

            description = input("Nhập mô tả sản phẩm: ").strip()

            if description == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            category = input("Nhập danh mục sản phẩm: ").strip().lower()

            keyword_input = input(
                "Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): "
            ).strip()

            keyword_list = []

            if keyword_input != "":

                split_keywords = keyword_input.split(",")

                for keyword in split_keywords:
                    keyword_list.append(keyword.strip())

            product_data = {
                "shop_name": shop_name,
                "product_name": product_name,
                "description": description,
                "category": category
            }

            print("\n===== BÁO CÁO THỐNG KÊ SẢN PHẨM =====")

            print(f"Tên shop: {shop_name}")

            print(f"Tên sản phẩm: {product_name}")

            print(f"Mô tả sản phẩm: {description}")

            print(f"Độ dài mô tả sản phẩm: {len(description)} ký tự")

            print(f"Danh mục sản phẩm: {category}")

            print(f"Danh sách từ khóa: {keyword_list}")

            print(f"Số lượng từ khóa: {len(keyword_list)}")

            print(f"Mô tả chữ thường: {description.lower()}")

            print(f"Mô tả chữ hoa: {description.upper()}")

        case "2":

            shop_name = input("Nhập tên shop cần chuẩn hóa: ").strip()

            if shop_name == "":
                print("Tên shop không được bỏ trống")
                continue

            normalized_shop = shop_name.lower()

            normalized_shop = normalized_shop.replace(" ", "-")

            if not normalized_shop.startswith("shop-"):
                normalized_shop = "shop-" + normalized_shop

            print(f"Tên shop ban đầu: {shop_name}")

            print(f"Tên shop sau chuẩn hóa: {normalized_shop}")

        case "3":

            discount_code = input(
                "Nhập mã giảm giá cần kiểm tra: "
            ).strip()

            if discount_code == "":
                print("Mã giảm giá không được rỗng")
                continue

            if " " in discount_code:
                print("Mã giảm giá không được chứa khoảng trắng")
                continue

            if len(discount_code) < 6 or len(discount_code) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")
                continue

            if discount_code != discount_code.upper():
                print("Mã giảm giá phải viết hoa toàn bộ")
                continue

            if not discount_code.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
                continue

            if not discount_code.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")
                continue

            discount_codes.append(discount_code)

            print("Mã giảm giá hợp lệ")

            print(f"Danh sách mã giảm giá hiện tại: {discount_codes}")

        case "4":

            if not product_data:
                print("Chưa có dữ liệu mô tả sản phẩm")
                continue

            find_keyword = input("Nhập từ khóa cần tìm: ").strip()

            replace_keyword = input(
                "Nhập từ khóa thay thế: "
            ).strip()

            description = product_data["description"]

            if find_keyword in description:

                keyword_count = description.count(find_keyword)

                new_description = description.replace(
                    find_keyword,
                    replace_keyword
                )
                print(
                    f"Số lần xuất hiện của từ khóa: {keyword_count}"
                )

                print("Mô tả sau khi thay thế:")

                print(new_description)

            else:
                print("Không tìm thấy từ khóa trong mô tả sản phẩm")

        case "5":

            print("Thoát chương trình")
            break

        case _:
            print("Không có lựa chọn này")