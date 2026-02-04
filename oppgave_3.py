import random
hemmelig = random.randint(1, 100)
forsøk = 0
maks_forsøk = 10

while forsøk < maks_forsøk:
    gjett = int(input("gjett et tall fra en til hundre: "))
    forsøk += 1

    if gjett < hemmelig:
        print("For lavt!")
    elif gjett > hemmelig:
        print("For høyt!")
    else:
        print(f"Du gjettet riktig på {forsøk} forsøk.")
        break
if forsøk >= maks_forsøk and gjett != hemmelig:
    print("game over!")