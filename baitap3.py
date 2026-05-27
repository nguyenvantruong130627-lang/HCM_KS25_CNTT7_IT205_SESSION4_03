# Chức năng 1: Yêu cầu người dùng nhập vào tổng số lượng hóa đơn đã xuất trong ca .
# Chức năng 2: Lặp và nhập giá trị cho từng hóa đơn.
# Chức năng 3: Tìm ra giá trị hóa đơn lớn nhất (Max) và nhỏ nhất (Min) sau khi kết thúc việc nhập
max_invoice = 0
min_invoice = 0
total_invoice = int(input('Nhập số hóa đơn trong ca:'))
for i in range(1, total_invoice + 1):
    invoice = int(input((f"Nhập giá trị hóa đơn ngày thứ {i}:")));
    if (i == 1):
        min_invoice = invoice
        max_invoice = invoice
    max_invoice = max(max_invoice, invoice)
    min_invoice = min(min_invoice, invoice)


print('--- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE ---')
print('Hóa đơn có giá trị cao nhất:',max_invoice)
print('Hóa đơn có giá trị nhấp nhất:', min_invoice)