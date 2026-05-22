ton_kho = 100 
while True:
    so_luong =int(input("Nhập số lượng muốn xuất: "))
    if so_luong < 0:
        print("Không được nhập số âm, vui lòng nhập lại!")
    elif so_luong < ton_kho:
        print("Kho không đủ hàng, vui lòng nhập lại!")
    else:
        while True:
            ton_kho -= so_luong
            print("Xuất kho thành công")
            print("Tồn kho còn lại", so_luong)
            break