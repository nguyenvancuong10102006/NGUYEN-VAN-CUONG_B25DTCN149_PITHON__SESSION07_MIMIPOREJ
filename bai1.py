so_luong = int(input("Nhập số lượng tồn kho: "))
if so_luong >= 50:
    print("Tình trạng: Hàng đầy kho")
elif 10<= so_luong and so_luong < 50:
    print("Tình trạng: Mức an toàn")
elif so_luong < 10:
    print("Tình trạng: Sắp hết hàng, cần báo cá	o nhập thêm")
else:
    print("Lỗi số lượng yêu cầu nhập lại")