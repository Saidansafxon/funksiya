def tup(son)->int:
    if son <= 1:
        return "tub son emas"
    for i in range(2, int(son**0.5) + 1):
        if son % i == 0:
            return "tub son emas"
    return "tub son"

son = int(input("Biror bir son kiriting: "))
print(tup(son))
