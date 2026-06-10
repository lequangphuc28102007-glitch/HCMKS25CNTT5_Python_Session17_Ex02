import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


# ==========================
# Hàm tách dữ liệu sản phẩm
# ==========================
def parse_product(product):
    try:
        data = product.split("-")

        if len(data) != 4:
            raise IndexError

        code = data[0]
        name = data[1]
        price = data[2]
        rating = data[3]

        if not price.isdigit():
            raise ValueError

        return {
            "code": code,
            "name": name,
            "price": int(price),
            "rating": float(rating)
        }

    except IndexError:
        code = product.split("-")[0]
        print(f"Bỏ qua sản phẩm [{code}] do sai cấu trúc dữ liệu.")
        return None

    except ValueError:
        code = product.split("-")[0]
        print(f"Bỏ qua sản phẩm [{code}] do dữ liệu giá không hợp lệ.")
        return None


# ==========================
# Chức năng 1
# ==========================
def show_labels():
    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {code:<10} | "
        "Tên: {name:<20} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in product_list:
        info = parse_product(product)

        if info:
            data = {
                "code": info["code"],
                "name": info["name"],
                "price": f"{info['price']:,}",
                "rating": info["rating"]
            }

            print(template.format_map(data))


# ==========================
# Key sắp xếp
# ==========================
def sort_key(product):
    info = parse_product(product)

    if info is None:
        return (999999, 999999)

    return (-info["rating"], info["price"])


# ==========================
# Chức năng 2
# ==========================
def smart_sort():
    print("\n--- SẮP XẾP SẢN PHẨM ---")

    product_list.sort(key=sort_key)

    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(product_list, start=1):
        print(f"{index}. {product}")


# ==========================
# Chức năng 3
# ==========================
def calculate_total_value():
    print("\n--- TỔNG GIÁ TRỊ KHO ---")

    prices = []

    for product in product_list:
        info = parse_product(product)

        if info:
            prices.append(info["price"])

    if not prices:
        print("Không có dữ liệu hợp lệ.")
        return 0

    total = functools.reduce(
        lambda acc, value: acc + value,
        prices
    )

    print(
        f"Tổng giá trị các mặt hàng hiện tại là: "
        f"{total:,} VND."
    )

    return total


# ==========================
# Menu
# ==========================
def main():
    while True:
        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")

        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            show_labels()

        elif choice == "2":
            smart_sort()

        elif choice == "3":
            calculate_total_value()

        elif choice == "4":
            print("\nĐóng hệ thống...")
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 4.")


main()