try:
    n = int(input("nhập số nguyên có 3 chữ số:"))
    if n <  100:
        print("không hợp lệ")
    else:
        if 100 <= n <= 999:
            tram = n // 100
            chuc = ( n // 10) % 10
            donvi = n % 10
            so_dao_nguoc = donvi * 100 + chuc * 10 + tram
            print(f" so dao nguoc cua n la :{so_dao_nguoc}")
            tong_chu_so =  tram + chuc + donvi
            print(f"tổng 3 chữ số là : {tong_chu_so}")
        if n == so_dao_nguoc:
            print("true")
        else:
            print("false")
        if n == tram** 3 + chuc**3 + donvi** 3:
            print("true")
        else:
            print("false")
except ValueError:
    print("Dữ liệu không hợp lệ")  