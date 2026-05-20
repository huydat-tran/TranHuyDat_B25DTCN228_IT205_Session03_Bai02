# Đầu tiên là ở trong điều kiện kiểm tra thiếu đi 1 dấu "=" nó đang là gán giá trị chứ không phải là kiểm tra xem có bằng 0
# THứ 2 là vào trường hợp đấy nhưng mà lại không có break hay là continue bỏ qua thế là nó lại tiếp tục chạy xuống cái gửi email

print('----- Hệ thống email thưởng tết ')

for employee_number in range (1,4):
    print('Đang xử lí nhân viên số', employee_number)

    working_days = int(input('Nhập số ngày công: '))

    if working_days == 0: 
        print('Nhân viên nghỉ cả tháng, không được xét duyệt')
        continue
    
    bonus_amount =working_days * 200000
    print(f'-> Đã gửi email: Chúc mừng nhận được {bonus_amount} VNĐ tiền thưởng')
    print('-------------------------------------------------------------')

print('Đã thành công in mức lương cho 3 nhân viên')