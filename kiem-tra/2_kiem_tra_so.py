def la_so_chinh_phuong(n):
    n = int(input("nhập số:"))
    if n < 0:
        return False
    a = n ** 0.5
    if a ==int(a):
        return True
    else:
        return False
def la_so_nguyen_to(n):
    if n < 2 or n > 100:
        return False
    else:
        return True
        
