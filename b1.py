# Lỗi:
#    - Sai vị trí đối số: Khi gọi hàm, truyền nhầm vị trí của Phí ship (15000) vào vị trí Tỉ lệ giảm giá (discount), làm công thức nhân giá gốc với 15000 lần, sinh ra số tiền âm khổng lồ.
#    - Thiếu lệnh return: Hàm cũ dùng print() thay vì return. Do đó, hàm  không trả về dữ liệu gì (mặc định là None). Khi lấy 'order_total'  (đang là None) cộng với 5000 đã gây ra lỗi sập hệ thống (TypeError).

# Sửa:
#    - Thay thế lệnh print() trong hàm thành 'return total' để chuyển tiếp dữ liệu ra ngoài, phục vụ cho các bước tính toán tiếp theo.
#    - Sửa lại thứ tự truyền đối số lúc gọi hàm theo đúng cấu trúc định nghĩa: calculate_final_price(giá_gốc, tỉ_lệ_giảm, phí_ship)

def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total  # Trả kết quả về cho nơi gọi hàm

order_total = calculate_final_price(100000, 0.1, 15000)

final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)