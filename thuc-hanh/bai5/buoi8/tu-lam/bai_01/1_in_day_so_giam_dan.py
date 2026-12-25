try:
    n = int(input("Nhập số nguyên dương n: "))
    for i in range(n, 0, -1):
     print(i)
except ValueError:
    print("không hợp lệ")
