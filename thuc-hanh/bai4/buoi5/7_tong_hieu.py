def tong_hieu(a, b):
    return a + b, a - b

a = int(input())
b = int(input())
tong, hieu = tong_hieu(a, b)
print(tong)
print(hieu)