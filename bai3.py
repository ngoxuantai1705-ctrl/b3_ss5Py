'''
NHẬP num_rooms (Số lượng phòng học)

NẾU num_rooms <= 0 THÌ:
    IN "So luong phong hoc khong hop le"
    IN "Chuong trinh ket thuc"
    DỪNG CHƯƠNG TRÌNH

VÒNG LẶP i CHẠY TỪ 1 ĐẾN num_rooms:
    IN "--- Thong tin phong thu i ---"
    NHẬP num_rows (Số hàng ghế)
    NHẬP num_seats_per_row (Số ghế trên mỗi hàng)

    NẾU num_rows > 10 HOẶC num_seats_per_row > 10 THÌ:
        IN "Phong qua lon. Dung nhap du lieu"
        THOÁT VÒNG LẶP (Dừng chương trình)

    NẾU num_rows <= 0 HOẶC num_seats_per_row <= 0 THÌ:
        IN "Du lieu phong hoc khong hop le. Bo qua phong nay"
        CHUYỂN SANG PHÒNG TIẾP THEO (continue)

    IN "So do cho ngoi phong thu i:"
    VÒNG LẶP r CHẠY TỪ 1 ĐẾN num_rows:
        VÒNG LẶP s CHẠY TỪ 1 ĐẾN num_seats_per_row:
            IN "*" (khong xuong dong)
        IN (xuong dong cho hang tiep theo)
'''


# Nhap so luong phong hoc can kiem tra
num_rooms = int(input("Nhap so luong phong hoc can kiem tra: "))

# Bay 1: So luong phong khong hop le
if num_rooms <= 0:
    print("So luong phong hoc khong hop le")
    print("Chuong trinh ket thuc")
else:
    # Bien flag de kiem tra xem co can dung toan bo chuong trinh hay khong (dung cho Bay 3)
    stop_program = False

    # Vong lap duyet qua tung phong hoc
    for room_index in range(1, num_rooms + 1):
        if stop_program:
            break

        print(f"\n--- Phong hoc thu {room_index} ---")
        num_rows = int(input(f"Nhap so hang ghe cua phong {room_index}: "))
        num_seats_per_row = int(input(f"Nhap so ghe tren moi hang cua phong {room_index}: "))

        # Bay 3: Phong qua lon
        if num_rows > 10 or num_seats_per_row > 10:
            print("Phong qua lon. Dung nhap du lieu")
            stop_program = True
            continue

        # Bay 2: So hang hoac so ghe khong hop le
        if num_rows <= 0 or num_seats_per_row <= 0:
            print("Du lieu phong hoc khong hop le. Bo qua phong nay")
            continue

        # Neu du lieu hop le, tien hanh in so do cho ngoi bang dau *
        print(f"So do cho ngoi phong thu {room_index}:")
        for row in range(num_rows):
            for seat in range(num_seats_per_row):
                print("*", end=" ")  
            print()
