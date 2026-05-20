tiep_tuc = "y"

while tiep_tuc == "y":
    so_nv = int(input("Nhập số lượng nhân viên : "))
    print()

    for i in range(so_nv):
        print("Nhân viên :", i + 1)

        ten = input("Tên nhân viên : ")
        ngay_lam = int(input("Nhập số ngày đi làm : "))

        print()
        print("Thông tin nhân viên")
        print("Tên nhân viên :", ten)
        print("Số ngày đi làm :", ngay_lam)

        if ngay_lam >= 20:
            print("Nhân viên chuyên cần tốt")
        else:
            print("Cần cải thiện chuyên cần")

        print()

    tiep_tuc = input("Tiếp tục chương trình ? (y/n) : ")