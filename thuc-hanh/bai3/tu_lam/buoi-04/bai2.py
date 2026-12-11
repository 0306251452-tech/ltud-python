try:
    tuoi= int(input())
except ValueError:
    print("Cần nhập số tuổi")
else:
    if tuoi >= 18:
        print("trưởng thành")
    
    else:
        print("chưa trưởng thành")