age = int(input("Nhập tuổi: "))
blood_pressure = float(input("Nhập huyết áp tâm thu: "))
blood_sugar = float(input("Nhập đường huyết: "))

if age < 0:
    print("Dữ liệu nhập vào không hợp lệ")
elif blood_pressure < 0:
    print("Dữ liệu nhập vào không hợp lệ")
elif blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    if age > 75:
        print("TỪ CHỐI PHẪU THUẬT")
    elif blood_pressure < 90 or blood_pressure > 140:
        print("TỪ CHỐI PHẪU THUẬT")
    elif blood_sugar > 150:
        print("TỪ CHỐI PHẪU THUẬT")
    else:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

'''
    Cách giải quyết vấn đề:
        dùng if-else để kiểm tra dữ liệu nhập vào có hợp lệ không
        nếu hợp lệ, sử dụng else để dùng thêm 1 vòng if-else
        để kiểm tra điều kiện phẫu thuật 
'''