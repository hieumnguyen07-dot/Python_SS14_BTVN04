ma_bn = input("Nhập Mã bệnh nhân (Ví dụ: BN999): ")

try:
    nhiet_do = float(input("Nhập Nhiệt độ cơ thể (độ C): "))
    nhip_tim = int(input("Nhập Nhịp tim (nhịp/phút): "))
    
    print("----------------------------------------")
    print("---- KẾT QUẢ CHUẨN HÓA DỮ LIỆU ----")
    print(f"Mã bệnh nhân: {ma_bn}")
    
    print(f"Nhiệt độ cơ thể: {nhiet_do} độ C")
    print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(nhiet_do)}")
    
    print(f"Nhịp tim: {nhip_tim} nhịp/phút")
    print(f" => Kiểu dữ liệu hệ thống ghi nhận: {type(nhip_tim)}")
    
    print("----------------------------------------")
    print("Thông báo: Dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng kết nối!")
    print("----------------------------------------")

except ValueError:
    print("----------------------------------------")
    print("LỖI: Định dạng sinh hiệu nhập vào không hợp lệ!")
    print("Vui lòng chỉ nhập SỐ THỰC cho Nhiệt độ và SỐ NGUYÊN cho Nhịp tim.")
    print("----------------------------------------")