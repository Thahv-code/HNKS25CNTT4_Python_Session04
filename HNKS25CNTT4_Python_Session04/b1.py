amount_input = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
if amount_input > 500000 :
    amount_discount  = amount_input * 0.1
    total_price = amount_input - amount_discount
    print(f"Số tiền được giảm giá: {amount_discount} VND")
    print(f"Tổng tiền khách phải trả: {total_price} VND")
else :
    total_price = amount_input
    print(f"Số tiền được giảm giá: 0 VND")
    print(f"Tổng tiền khách phải trả: {total_price} VND")


    