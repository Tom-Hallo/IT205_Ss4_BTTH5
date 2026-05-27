
total_revenue = 0
total_bills = 0
large_bills = 0
customer_number = 1

while True:

    bill_value = int(input(f"Khách hàng {customer_number} - Nhập giá trị hóa đơn: "))


    total_revenue += bill_value
    total_bills += 1


    if bill_value >= 1000000:
        large_bills += 1

    continue_input = input("Có muốn nhập tiếp không? (C/K): ")

    if continue_input.lower() == "k":
        break

    customer_number += 1

print("\n--- BÁO CÁO DOANH THU CUỐI NGÀY RIKKEI STORE ---")
print(f"Tổng số hóa đơn đã xử lý: {total_bills} hóa đơn.")
print(f"Tổng doanh thu ngày hôm nay: {total_revenue:,} VND.")
print(f"Số hóa đơn lớn (>= 1,000,000 VND): {large_bills} hóa đơn.")


if total_bills > 0:
    large_bill_ratio = (large_bills / total_bills) * 100
else:
    large_bill_ratio = 0

print(f"Tỷ lệ hóa đơn lớn đạt: {large_bill_ratio:.1f}% trên tổng số đơn hàng.")