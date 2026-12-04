def he_to_de(hex):
    num = list(hex.lower())
    letters = ["a", "b", "c", "d", "e", "f"]
    den = 0
    length = len(num)
    for i in range(length):
        if num[i] in letters:
            num[i] = ord(num[i]) - 87
        else:
            num[i] = int(num[i])
        den += num[i]*(16**(length-i-1))
    return den

print(he_to_de("FFf"))