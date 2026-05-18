# Kiểm tra kiểu dữ liệu của cân nặng khi nhập là dạng chuỗi (string) và không phải là số thực (float) vì nó chưa được ép kiểu dữ liệu

# Cách sửa: Sử dụng hàm float() để ép kiểu dữ liệu 

print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : " , name_patient)
print("Cân nặng đã nhập : " , weight)
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : " , type(weight))