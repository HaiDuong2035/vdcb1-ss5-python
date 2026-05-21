branch_count = int(input( "Nhập sô lượng chi nhánh: "))
month_count = 3

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )

for month in range(1, month_count + 1):
    for branch in range(1, branch_count + 1):
        print(f"Chi nhánh {branch}, thắng {month}: "f"{revenue} triệu đồng")

# Chương trình không gom dựa trên chi nhánh vì vòng lặp ngoài là tháng, vòng lặp trong là chi nhánh (Bị đảo ngược)
# Theo yêu cầu, chương trình phải gom dựa trên chi nhánh
# Vòng lặp trong nên duyệt dựa trên tháng

# Sửa code

branch_count = int(input('Nhập số lượng chi nhánh: '))
month_count = 3

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: "))

for branch in range(1, branch_count + 1):
    for month in range (1, month_count + 1):
        print(f'Chi nhánh {branch}, tháng {month}:' f'{revenue} triệu đồng')