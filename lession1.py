inventory_stock = 100 
total_revenue = 0.0

def add_stock():
    global inventory_stock
    global total_revenue
    while True:
        add_stock = int(input("Nhập số lượng:"))
        if add_stock< 0 or add_stock>100:
            print("Yêu cầu hập lại")
        else:
            inventory_stock += add_stock
            print(f"TỒN KHO HIỆN TẠI: {inventory_stock}")
            break

def process_sale(quantity):
    global inventory_stock
    global total_revenue
    if quantity <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return False
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

def calculate_final_price(quantity, price):
    if price <= 0:
        print("Dữ liệu nhập vào phải lớn hơn 0.")
        return None

    subtotal = quantity * price
    discount = 0.0
    if subtotal >= 1000:
        discount = subtotal * 0.10
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: {price}")
    print(f"Tạm tính: ${subtotal}")
    if discount > 0:
        print(f"Giảm giá (10%): {discount}")
    print(f"Thuế VAT (8%): {vat}")
    print(f"Tổng thanh toán: {final_total}")
    return final_total

def sales():
    global inventory_stock
    global total_revenue
    print("--- BÁN HÀNG ---")
    try:
        quantity = int(input("Nhập số lượng mua: "))
        price = float(input("Nhập đơn giá ($): "))
        if process_sale(quantity):
            final_total = calculate_final_price(quantity, price)
            if final_total is not None:
                inventory_stock -= quantity
                total_revenue += final_total
                print("Đã bán thành công!")
    except ValueError:
        print("Dữ liệu nhập vào phải là số.")

# Hàm in báo cáo
def print_report():
    global inventory_stock
    global total_revenue
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: {total_revenue}")

while True:
    choice = int(input("""
========== TECHSTORE MANAGEMENT SYSTEM ==========
1. Nhập thêm hàng vào kho
2. Bán hàng (Tính toán hóa đơn)
3. Xem báo cáo tổng quan
4. Thoát chương trình
=================================================
Chọn chức năng (1-4):
"""))
    match choice:
        case 1:
            add_stock()
        case 2:
            sales()  
        case 3:
            print_report()
        case 4:
            print("Thoát chương trình Lưu dữ liệu")
            break
        case _:
            print("Không hợp lệ")