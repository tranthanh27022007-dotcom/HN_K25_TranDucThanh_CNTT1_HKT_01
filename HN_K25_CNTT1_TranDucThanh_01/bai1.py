list_employes = [
    {
        'mnv': 'SV001',
        'name': 'Nguyen Van A',
        'salary' : 400000,
        'day_word' : 25,
        'price' : 1500000,
        'sum_price' : 11500000,
        'ranker' : 'Khá'
    }
]

def show_list (list_employes):
    if not list_employes:
        print('Hiện chưa có nhân viên nào')
        return
    
    print('\n =================  Danh sách nhân viên  ================= \n')
    for i, epl in enumerate(list_employes):
        print(f"{i}. Mã nhân viên: {epl['mnv']}, Tên: {epl['name']}, "
              f"Lương: {epl['salary']}, Ngày làm việc: {epl['day_word']}, "
              f"Trợ cấp: {epl['price']}, Tổng thu nhập: {epl['sum_price']}, "
              f"Xếp loại: {epl['ranker']}")
        print("-----------------------------------------------------------------------------------------------------------------------")
def add_epl(list_employes):
    mnv = input("Nhập mã nhân viên: ")
    for epl in list_employes:
        if epl['mnv'] == mnv:
            print("mnv đã tồn tại. Không thể thêm nhân viên mới.")
            return
    name = input("Nhập họ tên nhân viên: ")
    if name.strip() == '':
        print('Tên không được để trống!')
    salary = float(input("Nhập lương: "))
    if salary.strip() == '':
        print('Lương không được để trống!')
    day_word = float(input("Nhập ngày làm việc: "))
    if day_word.strip() == '':
        print('Ngày làm không được để trống!')
    price = float(input("Nhập Thưởng: "))
    if price.strip() == '':
        print('Thưởng không được để trống!')
    sum_price = (salary * day_word) + price
    
    if sum_price > 30000000:
        ranker = "Cao"
    elif 15000000 <= sum_price < 30000000:
        ranker = "Khá"
    elif 9000000 <= sum_price < 15000000:
        ranker = "Trung bình"
    else:
        ranker = "Thấp"
    emplayess = {
    'mnv': mnv,
    'name_employes': name,
    'salary': salary,
    'day_word': day_word,
    'price': price,
    'sum_price': sum_price,
    'ranker': ranker
    }
    list_employes.append(emplayess)
    print(" Đã thêm nhân viên thành công!")

def update_epl(list_employes):
    mnv = input("Nhập mã nhân viên cần cập nhật: ")
    if mnv.strip() == '':
        print('Mã nhân viên không được để trống!')
        return
    for epl in list_employes:
        if epl['mnv'] == mnv:
            print(f"Đang cập nhật cho nhân viên {epl['name']}")
            salary = float(input("Nhập vào lương: "))
            day_word = float(input("Nhập vào ngày làm việc: "))
            price = float(input(": "))
            sum_price = (salary * day_word) + price
            
            if sum_price > 30000000:
                ranker = "Cao"
            elif 15000000 <= sum_price < 30000000:
                ranker = "Khá"
            elif 9000000 <= sum_price < 15000000:
                ranker = "Trung bình"
            else:
                ranker = "Thấp"
            epl['salary'] = salary
            epl['day_word'] = day_word
            epl['price'] = price
            epl['sum_price'] = sum_price
            epl['ranker'] = ranker
            
            print(" Đã cập nhật xếp hạng lương thành công!")
            return
    print(" Không tìm thấy nhân viên với mã này.")

def delete_employee (list_employes):
    mnv = input('Nhập vào mã nhân viên: ')
    if mnv.strip() == '':
        print('Mã nhân viên không được để trống!')
        return
    for mnv in list_employes:
        if mnv == list_employes['mnv']:
            list_employes.pop['mnv']
            print('Xóa thành công nhân viên')

def seart_emplyee(list_employes):
    mnv = input('Nhập vào mã nhân viên: ')
    for mnv in list_employes:
        if mnv == list_employes['mnv']:
            print('Thông tin nhân viên: ',list_employes)

def rank_salary(list_employes):
    for slr in list_employes:
        slr['sum_price'] = (slr['salary'] * slr['day_word']) + slr['price']
        if slr['sum_price'] > 30000000:
            slr['ranker'] = "Cao"
        elif 15000000 <= slr['sum_price'] < 30000000:
            slr['ranker'] = "Khá"
        elif 9000000 <= slr['sum_price'] < 15000000:
            slr['ranker'] = "Trung bình"
        else:
            slr['ranker'] = "Thấp"

while True:
    print('===== Menu =====')
    print('1.Hiển thị danh sách')
    print('2.Tiếp nhận sinh viên')
    print('3.Cập nhật thông tin và ngày công')
    print('4.Xóa nhân viên')
    print('5.Tìm kiếm nhân viên')
    print('6.Thống kê quỹ lương và nhân sự')
    print('7.Phân loại thu nhập tự động')
    print('8.Thoát')
    choice = input('Hãy nhập vào lựa chọn của bạn: ')
    if not choice.isdigit() or int(choice) not in range(0,9):
        print('Lựa chọn không hợp lệ!')
    if choice == '1':
        show_list (list_employes)
    if choice == '2':
        add_epl(list_employes)
    if choice == '3':
        update_epl(list_employes)
    if choice == '4':
        delete_employee (list_employes)
    if choice == '5':
        seart_emplyee(list_employes)
    if choice == '6':
        pass
    if choice == '7':
        rank_salary(list_employes)
    if choice == '8':
        print('Thoát chương trình...')
        break





