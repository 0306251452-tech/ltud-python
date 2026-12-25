try:
    n = int(input("Nhập số nguyên n : "))
    celsius = range(0, n * 5, 5)
    fahrenheit = map(lambda c: c * 9 / 5 + 32, celsius)
    for stt, f in enumerate(fahrenheit, start=1):
     print(f"{stt} {f:.1f}")
except ValueError:
   print("không hợp lệ")