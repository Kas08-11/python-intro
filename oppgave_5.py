forbudt_ordliste = ["ostehøvelser", "skinkesnadder", "melkekartong"]

melding = input("Skriv en melding: ").strip().lower()

stopp = False
for ord in forbudt_ordliste:
    if ord in melding:
        stopp = True
        break
if stopp:
    print("Melding stoppet på grunn av forbudte ord.")
else:
    print("Melding sendt.")