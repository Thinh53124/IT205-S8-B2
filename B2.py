"""
PHÂN TÍCH INPUT/OUTPUT
- Input:
    + Người dùng nhập lựa chọn menu (1-5)
    + Tên shop
    + Tên sản phẩm
    + Mô tả sản phẩm
    + Danh mục sản phẩm
    + Danh sách từ khóa tìm kiếm
    + Mã giảm giá
    + Từ khóa cần tìm và thay thế

- Output:
    + Hiển thị báo cáo thống kê sản phẩm
    + Hiển thị tên shop sau khi chuẩn hóa
    + Kiểm tra mã giảm giá hợp lệ / không hợp lệ
    + Hiển thị mô tả sau khi thay thế từ khóa
    + Thông báo lỗi nếu dữ liệu không hợp lệ

GIẢI PHÁP
- Dùng strip() để xóa khoảng trắng
- Dùng title() để viết hoa chữ cái đầu
- Dùng lower() / upper() để chuẩn hóa chữ
- Dùng replace() để thay thế từ khóa
- Dùng split(",") để tách danh sách từ khóa
- Dùng count() để đếm số lần xuất hiện
- Dùng startswith() để kiểm tra mã SALE
- Dùng isupper() để kiểm tra chữ hoa
- Dùng isalnum() để kiểm tra chữ và số
- Dùng vòng lặp while để chạy menu liên tục
- Dùng if/elif xử lý menu
- Dùng try/except để xử lý nhập sai kiểu dữ liệu

THUẬT TOÁN
1. Hiển thị menu
2. Người dùng nhập lựa chọn
3. Nếu:
    - 1: Nhập dữ liệu sản phẩm và in báo cáo
    - 2: Chuẩn hóa tên shop
    - 3: Kiểm tra mã giảm giá
    - 4: Tìm kiếm và thay thế từ khóa
    - 5: Thoát chương trình
4. Nếu nhập sai menu -> báo lỗi và yêu cầu nhập lại
"""

product_description = ""
discount_code_list = []

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM SHOPEE =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát chương trình")

    choose = input("Nhập lựa chọn của bạn (1-5): ")

    if not choose.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choose = int(choose)

    if choose == 1:

        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")
            continue

        product_name = input("Nhập tên sản phẩm: ").strip()

        product_description = input("Nhập mô tả sản phẩm: ").strip()

        if product_description == "":
            print("Mô tả sản phẩm không được rỗng")
            continue

        product_category = input("Nhập danh mục sản phẩm: ").strip()

        keyword_input = input(
            "Nhập danh sách từ khóa (cách nhau bằng dấu phẩy): "
        )

        # Chuẩn hóa dữ liệu
        shop_name_format = shop_name.strip()
        product_name_format = product_name.strip().title()
        product_description_format = product_description.strip()
        product_category_format = product_category.strip().lower()
        keyword_list = keyword_input.split(",")

        clean_keyword_list = []

        for keyword in keyword_list:
            clean_keyword_list.append(keyword.strip())

        print("\n===== BÁO CÁO SẢN PHẨM =====")

        print("Tên shop:", shop_name_format)

        print("Tên sản phẩm:", product_name_format)

        print("Mô tả sản phẩm:", product_description_format)

        print("Độ dài mô tả:", len(product_description_format))

        print("Danh mục sản phẩm:", product_category_format)

        print("Danh sách từ khóa:", clean_keyword_list)

        print("Số lượng từ khóa:", len(clean_keyword_list))

        print(
            "Mô tả chữ thường:",
            product_description_format.lower()
        )

        print(
            "Mô tả chữ hoa:",
            product_description_format.upper()
        )

    elif choose == 2:

        shop_name = input("Nhập tên shop: ").strip()

        if shop_name == "":
            print("Tên shop không được bỏ trống")

        else:
            shop_name_format = shop_name.lower().strip()
            shop_name_format = shop_name_format.replace(" ", "-")
            if not shop_name_format.startswith("shop-"):
                shop_name_format = "shop-" + shop_name_format

            print("Tên shop ban đầu:", shop_name)
            print("Tên shop sau chuẩn hóa:", shop_name_format)

    elif choose == 3:

        discount_code = input("Nhập mã giảm giá: ").strip()

        if discount_code == "":
            print("Mã giảm giá không được rỗng")

        elif " " in discount_code:
            print("Mã giảm giá không được chứa khoảng trắng")

        elif len(discount_code) < 6 or len(discount_code) > 12:
            print("Mã giảm giá phải có độ dài từ 6 đến 12 ký tự")

        elif not discount_code.isupper():
            print("Mã giảm giá phải viết hoa toàn bộ")

        elif not discount_code.isalnum():
            print("Mã giảm giá chỉ được chứa chữ cái và chữ số")

        elif not discount_code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")

        else:
            print("Mã giảm giá hợp lệ")

            discount_code_list.append(discount_code)

            print("Danh sách mã giảm giá hiện tại:")
            print(discount_code_list)

    elif choose == 4:

        if product_description.strip() == "":
            print("Chưa có mô tả sản phẩm để xử lý")
            continue

        find_keyword = input("Nhập từ khóa cần tìm: ").strip()
        replace_keyword = input("Nhập từ khóa thay thế: ").strip()

        if find_keyword in product_description:

            count_keyword = product_description.count(find_keyword)

            new_description = product_description.replace(
                find_keyword,
                replace_keyword
            )

            print("Số lần xuất hiện của từ khóa:", count_keyword)

            print("Mô tả sau khi thay thế:")
            print(new_description)

        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")

    elif choose == 5:
        print("Thoát chương trình")
        break

    else:
        print("Lỗi, vui lòng nhập lại!")
        continue