import base64
from caesar_cipher import encrypt
from caesar_breaker import brute_force

def solve_level_1():
    esadecimale = "666c61677b68337834646563696d616c5f63346e5f62335f41424144424142457d"
    flag = bytes.fromhex(esadecimale).decode()
    return flag

def solve_level_2():
    parte1 = base64.b64decode("ZmxhZ3t3NDF0XzF0c19hbGxfYjE=")

    numero = 664813035583918006462745898431981286737635929725
    lunghezza = (numero.bit_length() + 7) // 8
    parte2 = numero.to_bytes(length=lunghezza, byteorder="big")

    flag = (parte1 + parte2).decode()
    return flag

def solve_level_3():
    encoded = "NjY2YzYxNjc3YjZjMzQ3OTMzNzIzNTVmMzA2ZTVmNmMzNDc5MzM3MjM1N2Q="

    strato1 = base64.b64decode(encoded).decode()
    flag = bytes.fromhex(strato1).decode()
    return flag

def solve_level_4():
    encoded = "Wm14aFozdGlOSE16WDNNeGVIUjVYMll3ZFhKZk1XNWpNM0IwTVRCdWZRPT0="

    strato1 = base64.b64decode(encoded).decode()
    flag = base64.b64decode(strato1).decode()

    return flag

def solve_level_5():
    encoded = "7d72337474346d5f73337479625f35647234776b6334627b67616c66"

    flag = bytes.fromhex(encoded).decode()[::-1]

    return flag

def solve_level_6():
        encoded = "0066006c00610067007b007a003300720030005f00700034006400640031006e0067005f0033007600330072007900770068003300720033007d"

        flag = bytes.fromhex(encoded).decode("utf-16-be")

        return flag

def solve_level_7():
    encoded = "4e6a5932597a59784e6a6333596a63304e6a67334d6a4d7a4d7a4d315a6a5a6a4d7a51334f544d7a4e7a49334d7a566d4e6a517a4d7a4d7a4e7a41335a413d3d"

    strato1 = bytes.fromhex(encoded).decode()
    strato2 = base64.b64decode(strato1).decode()
    flag = bytes.fromhex(strato2).decode()

    return flag

def solve_level_8():
    encoded = "666c6167 | e20xeA== | 5f346e64 | X200dA== | 63685f33 | bmMwZA== | 316e6735 | fQ=="

    blocchi = encoded.split(" | ")

    parti = []
    for blocco in blocchi:
        if "=" in blocco:
            parti.append(base64.b64decode(blocco).decode())
        else:
            parti.append(bytes.fromhex(blocco).decode())

    flag = "".join(parti)
    return flag

def solve_level_9():
    encoded = "bXNobntqNDN6NHlfdDMzYXpfaTR6MzY0fQ=="

    decoded = base64.b64decode(encoded).decode()
    flag = encrypt(decoded, -7)

    return flag

def solve_level_10():
    encoded = "pHSjnRW0lF9iW2AgIjXuHjXynP8jmtBpnDL5o2nrlQI="

    for shift, testo in brute_force(encoded):
        try:
            risultato = base64.b64decode(testo).decode()[::-1]
            return risultato
        except:
            pass

def solve_level_11():

    pass

def main():
    print(f"Livello 1: {solve_level_1()}")
    print(f"Livello 2: {solve_level_2()}")
    print(f"Livello 3: {solve_level_3()}")
    print(f"Livello 4: {solve_level_4()}")
    print(f"Livello 5: {solve_level_5()}")
    print(f"Livello 6: {solve_level_6()}")
    print(f"Livello 7: {solve_level_7()}")
    print(f"Livello 8: {solve_level_8()}")
    print(f"Livello 9: {solve_level_9()}")
    print(f"Livello 10: {solve_level_10()}")
    print(f"Livello 11: {solve_level_11()}")

if __name__ == '__main__':
    main()
