age =int(input("Nhap vao tuoi cua benh nhan: "))
systolic_bp = int(input("Nhap vao Huyết áp tâm thu cua benh nhan: "))
blood_sugar= int(input("Nhap vao Duong Huyet cua benh nhan: "))

if age <= 0 or systolic_bp <=0 or blood_sugar <=0:
    print("Dữ liệu nhập vào không hợp lệ")
else:
    if age < 75 and (systolic_bp >= 90 and systolic_bp <= 140) and blood_sugar < 150:
        print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
    else:
        print("TỪ CHỐI PHẪU THUẬT")