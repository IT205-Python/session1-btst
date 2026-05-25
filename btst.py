# Lấy dữ liệu người dùng bằng input
patient_full_name = input('Hãy nhập vào đầy đủ họ và tên của bạn: ')
patient_id = input('Hãy nhập vào mã bệnh nhân của bạn: ')
patient_age = input('Hãy nhập vào tuổi của bạn: ')
patient_temperature = input('Hãy nhập vào nhiệt độ cơ thể của bạn: ')
patient_heart_rate = input('Hãy nhập vào nhịp tim của bạn: ')
patient_weight = input('Hãy nhập vào cân nặng của bạn: ')
patient_height = input('Hãy nhập vào chiều cao của bạn: ')

# Ép kiểu dữ liệu
age = int(patient_age)
tempeture = float(patient_temperature)
heart_rate = int(patient_heart_rate)
weight = float(patient_weight)
height = float(patient_height)

#In ra thông tin phiếu khám bệnh

print('\n----- PHIẾU KHÁM BỆNH ĐIỆN TỬ -----')
print('Họ và tên: ',patient_full_name)
print('Mã bệnh nhân: ',patient_id)
print('Tuổi: ',age)
print('Nhiệt độ: ',tempeture, 'độ C')
print('Nhịp tim: ',heart_rate, 'nhịp/phút')
print('Cân nặng: ',weight, 'kg')
print('Chiều cao: ',height, 'm')
print('------------------------------------')


# Log hệ thống
print('\n----- LOG HỆ THỐNG -----')
print('Kiểu dữ liệu hệ thống ghi nhận mã bệnh nhân: ',type(patient_id))
print('Kiểu dữ liệu hệ thống ghi nhận tuổi: ',type(age))
print('Kiểu dữ liệu hệ thống ghi nhận nhiệt độ: ',type(tempeture))
print('Kiểu dữ liệu hệ thống ghi nhận nhịp tim: ',type(heart_rate))
print('Kiểu dữ liệu hệ thống ghi nhận cân nặng: ',type(weight))
print('Kiểu dữ liệu hệ thống ghi nhận chiều cao: ',type(height))
print('------------------------------------')