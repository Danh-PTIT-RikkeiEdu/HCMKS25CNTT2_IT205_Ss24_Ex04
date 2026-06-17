class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__base_price = base_price
        self.__is_available = True

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, value):
        if value > 0:
            self.__base_price = value
            print("Cập nhật giá gốc thành công!")
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    @property
    def is_available(self):
        return self.__is_available

    @property
    def listed_price(self):
        return self.__base_price + (self.__base_price * MenuItem.service_charge)

    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate
        print("Cập nhật phụ phí dịch vụ thành công!")

    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) == 4 and item_code[:2].isalpha() and item_code[:2].isupper() and item_code[2:].isdigit():
            return True
        return False

    def toggle_availability(self):
        self.__is_available = not self.__is_available
        if self.__is_available:
            status_str = "ĐANG BÁN"
        else:
            status_str = "HẾT HÀNG"
        print(f">> Đã cập nhật {self.item_name} thành {status_str}!")


def main():
    menu_db = [
        MenuItem("CF01", "Cà Phê Đen", 30000),
        MenuItem("CF02", "Bạc Xỉu", 45000),
        MenuItem("TE01", "Trà Đào Cam Sả", 50000)
    ]

    while True:
        choice = input("""
===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====
1. Xem thực đơn & Giá niêm yết
2. Thêm món mới vào menu
3. Cập nhật trạng thái (Hết hàng/Còn hàng)
4. Điều chỉnh giá gốc của món
5. Cập nhật phụ phí dịch vụ toàn hệ thống
6. Thoát chương trình
======================================================
Chọn chức năng (1-6): """).strip()

        match choice:
            case "1":
                print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
                if len(menu_db) == 0:
                    print("Thực đơn đang trống.")
                else:
                    for i in range(len(menu_db)):
                        current_item = menu_db[i]
                        if current_item.is_available:
                            status = "Đang bán"
                        else:
                            status = "Hết hàng"
                        
                        print(f"{i + 1}. Mã: {current_item.item_id:<4} | Tên: {current_item.item_name:<16} | Trạng thái: {status:<8} | Giá niêm yết: {current_item.listed_price:,.0f} VNĐ")

            case "2":
                print("\n--- THÊM MÓN MỚI VÀO MENU ---")
                item_id_input = input("Nhập mã món: ").strip()
                
                if not MenuItem.is_valid_item_id(item_id_input):
                    print("\nMã món không hợp lệ!")
                    print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
                else:
                    is_duplicate = False
                    for i in range(len(menu_db)):
                        if menu_db[i].item_id == item_id_input:
                            is_duplicate = True
                            break
                            
                    if is_duplicate:
                        print("\nMã món đã tồn tại trong hệ thống!")
                    else:
                        name_input = input("Nhập tên món: ").strip().title()
                        price_str = input("Nhập giá gốc: ").strip()
                        
                        if price_str.isdigit():
                            price_input = int(price_str)
                            if price_input > 0:
                                new_item = MenuItem(item_id_input, name_input, price_input)
                                menu_db.append(new_item)
                                print("\nThêm món mới thành công!")
                            else:
                                print("Giá gốc phải lớn hơn 0.")
                        else:
                            print("Vui lòng nhập giá tiền hợp lệ!")

            case "3":
                print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
                item_id_input = input("Nhập mã món cần cập nhật: ").strip().upper()
                
                found_item = None
                for i in range(len(menu_db)):
                    if menu_db[i].item_id == item_id_input:
                        found_item = menu_db[i]
                        break
                        
                if found_item is None:
                    print("Không tìm thấy mã món trong hệ thống!")
                else:
                    found_item.toggle_availability()

            case "4":
                print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
                item_id_input = input("Nhập mã món cần đổi giá: ").strip().upper()
                
                found_item = None
                for i in range(len(menu_db)):
                    if menu_db[i].item_id == item_id_input:
                        found_item = menu_db[i]
                        break
                        
                if found_item is None:
                    print("Không tìm thấy mã món trong hệ thống!")
                else:
                    price_str = input("Nhập giá tiền mới: ").strip()
                    
                    is_negative = price_str.startswith("-") and price_str[1:].isdigit()
                    is_positive = price_str.isdigit()
                    
                    if is_negative or is_positive:
                        new_price = int(price_str)
                        found_item.base_price = new_price
                    else:
                        print("Vui lòng nhập giá tiền hợp lệ!")

            case "5":
                print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
                current_charge_percent = int(MenuItem.service_charge * 100)
                print(f"Phụ phí hiện tại: {current_charge_percent}%")
                
                rate_str = input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: ").strip()
                
                if rate_str.replace(".", "", 1).isdigit():
                    new_rate = float(rate_str)
                    if new_rate >= 0:
                        MenuItem.update_service_charge(new_rate)
                    else:
                        print("Phụ phí không được nhỏ hơn 0.")
                else:
                    print("Vui lòng nhập số hợp lệ!")

            case "6":
                print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
                break
                
            case _:
                print("Vui lòng chọn chức năng hợp lệ từ 1 đến 6.")


main()