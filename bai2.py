tong = 0
while True:
    hang_loi = int(input("Số lượng hàng lỗi của từng quầy là: "))
    if hang_loi == -1:
        print("Đã thống kê xong, kết thúc vòng lặp")
        break
    else:
        tong += hang_loi
print("Tổng số hàng lỗi thu hồi trong ngày là: ", tong)