class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price
    
    def toggle_available(self, new_is_available):
        self.is_available = new_is_available


menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]


def display_drink():
    if not menu:
        print("Danh sách đang trống")
        return
    print("Mã bán | Tên món | Giá bán | Trạng thái")
    for value in menu:
        print(f"{value.code} | {value.name} | {value.price} | {value.is_available}")

def add_drink():
    new_code = input("Hãy nhập mã món muốn thêm: ").strip().upper()
    for value in menu:
        if value.code == new_code:
            print("Mã đã tồn tại")
            return
    while True:
        new_name = input("Hãy nhập tên món mới: ").strip().title()
        if not new_name:
            print("Tên món không được để trống")
            continue
        break
    while True:
        try:
            new_price = float(new_price)
            if new_price < 0:
                print("Giá phải lớn hơn 0")
                continue
            break
        except ValueError:
            print("Dữ liệu không hợp lệ")
    new_drink = Drink(new_code, new_name, new_price)
    print(f"Thành công: Đã thêm món {new_name} vào thực đơn!")

def update_drink():
    new_code = input("Hãy nhập mã món muốn cập nhật: ").strip().upper()
    for value in menu:
        if value.code == new_code:
            value.toggle_available("Ngừng bán")
            return
    print("Không tìm thấy món có mã này!")

def main():
    while True:
        choice = input('''
                === HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

                1. Xem danh sách đồ uống
                2. Thêm đồ uống mới
                3. Cập nhật trạng thái kinh doanh
                4. Thoát chương trình

                ==============================================
                Chọn chức năng (1-4): ''').strip()
        match choice:
            case "1":
                display_drink()
            case "2":
                add_drink()
            case "3":
                update_drink()
            case "4":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
                break
            case _:
                print("Dữ liệu không hợp lệ")

main()
