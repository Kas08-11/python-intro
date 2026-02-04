def add_item(items, item):
    items.append(item)

varer = []

while True:
    v = input("Legg til en vare i handlelisten (eller skriv 'ferdig' for å avslutte): ").strip().capitalize()
    if v.lower() == 'ferdig':
        break
    if v == "":
        print("Varenavn kan ikke være tomt. Prøv igjen.")
        continue
    add_item(varer, v)
print("Handlelisten din:")
for i in range(len(varer)):
    print(f"{i + 1}. {varer[i]}")

print(f"antall varer i listen: {len(varer)}")