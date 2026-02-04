alder = int(input("hva er alderen din? "))

if alder < 6:
    print("gratis inngang")
elif alder < 18:
    print("ungdomspris")
elif alder < 67:
    print("voksenpris")
else:
    print("pensjonistpris")