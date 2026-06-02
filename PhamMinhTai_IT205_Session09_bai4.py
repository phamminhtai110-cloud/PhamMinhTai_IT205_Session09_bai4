order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True:
    print("\n1. Hien thi")
    print("2. Cap nhat")
    print("3. Thong ke")
    print("4. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":

        if len(order_list) == 0:
            print("Danh sach rong")
        else:
            for i in range(len(order_list)):
                print(i + 1, ".", order_list[i], sep="")

    elif choice == "2":

        print("\n1. Them")
        print("2. Sua")
        print("3. Xoa")
        print("4. Quay lai")

        sub = input("Nhap lua chon: ")

        if sub == "1":

            code = input("Nhap ma: ").strip().upper()
            status = input("Nhap trang thai: ").strip().upper()

            order_list.append(code + " - " + status)

        elif sub == "2":

            pos = input("Nhap vi tri: ")

            if pos.isdigit():

                pos = int(pos)

                if 1 <= pos <= len(order_list):

                    code = input("Nhap ma moi: ").strip().upper()
                    status = input("Nhap trang thai moi: ").strip().upper()

                    order_list[pos - 1] = code + " - " + status

                else:
                    print("Khong ton tai don hang")

            else:
                print("Vi tri khong hop le")

        elif sub == "3":

            pos = input("Nhap vi tri: ")

            if pos.isdigit():

                pos = int(pos)

                if 1 <= pos <= len(order_list):
                    print("Da xoa:", order_list.pop(pos - 1))
                else:
                    print("Khong ton tai don hang")

            else:
                print("Vi tri khong hop le")

    elif choice == "3":

        pending = 0
        delivering = 0
        completed = 0
        cancelled = 0

        for order in order_list:

            status = order.split(" - ")[1]

            if status == "PENDING":
                pending += 1
            elif status == "DELIVERING":
                delivering += 1
            elif status == "COMPLETED":
                completed += 1
            elif status == "CANCELLED":
                cancelled += 1

        print("PENDING:", pending)
        print("DELIVERING:", delivering)
        print("COMPLETED:", completed)
        print("CANCELLED:", cancelled)
        print("Tong:", len(order_list))

    elif choice == "4":
        print("Thoat chuong trinh")
        break

    else:
        print("Lua chon khong hop le")