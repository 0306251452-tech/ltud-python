try:
    tuoi= int(input())
except ValueError:
    print("Cần nhập số tuổi")
else:
    if tuoi >= 18:
        print("trưởng thành")
    elif    tuoi < 0 :
            print("tuổi không hợp lệ")
    else:
        print("chưa trưởng thành")