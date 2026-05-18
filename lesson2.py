# Phân tích lỗi bởi vì input khi nhập vào sẽ luôn là dạng chuỗi nên khi in kết quả cân nặng ra sẽ là dạng chuỗi
# nên sẽ không thê thực hiện phép tính BMI dành cho dạng dữ liệu là int hay float

print (" --- HỆ THỐNG NHẬP CHI SỐ SINH TỔN --- ")
name_patient = input ("Nhập tên bệnh nhân : ")
weight = input ("Nhập cân nặng bệnh nhân : ")
# chuyển chuỗi nhập và thành dạng float
change_to_float = float(weight)

print(" --- KIỂM TRA DỮ LIỆU LƯU TRỮ --- ")
print ("Bệnh nhân : ", name_patient)
print ("Cân nặng dã nhập : " , change_to_float)

# Trưong nhom IT viet thêm dòng này dể kiểm tra dữ Liệu của cân nặng
print ("CẢNH BÁO - Kiểu dữ Liệu dang lưu là : ", type(change_to_float))