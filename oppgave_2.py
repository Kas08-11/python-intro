poeng = int(input("tall fra 1-100? "))

if poeng > 0 and poeng <= 35:
    print("karakter 1")
elif poeng > 35 and poeng <= 50:
    print("karakter 2")
elif poeng > 50 and poeng <= 65:
    print("karakter 3")
elif poeng > 65 and poeng <= 80:
    print("karakter 4")
elif poeng > 80 and poeng <= 90:
    print("karakter 5")
elif poeng > 90 and poeng <= 100:
    print("karakter 6") 
else:
    print("ugyldig poengsum")