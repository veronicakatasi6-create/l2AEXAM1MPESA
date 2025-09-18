# Fichier 2 : Résolution du TP avec input()
# Saisie des données par l'utilisateur
date_heure = input("Entrez la date et l'heure (ex: 2025-09-10 14:00:00) : ")
expediteur = input("Entrez le nom de l'expéditeur : ")
tel_expediteur = input("Entrez le numéro de téléphone de l'expéditeur : ")
destinataire = input("Entrez le nom du destinataire : ")
tel_destinataire = input("Entrez le numéro de téléphone du destinataire : ")
montant = float(input("Entrez le montant de la transaction : "))
reference = input("Entrez la référence de la transaction : ")

# Calcul des frais (1% du montant avec un minimum de 100)
frais = montant * 0.01
if frais < 100:
 frais = 100

# Calcul du total débité
total_debite = montant + frais

# Affichage avec f-strings
print("\n=== REÇU (f-string) ===")
print(f"Date/Heure : {date_heure}")
print(f"Expéditeur : {expediteur} ({tel_expediteur})")
print(f"Destinataire : {destinataire} ({tel_destinataire})")
print(f"Montant : {montant:.2f} CDF")
print(f"Frais : {frais:.2f} CDF")
print(f"Total débité : {total_debite:.2f} CDF")
print(f"Référence : {reference}")

# Affichage avec str.format()
print("\n=== REÇU (str.format) ===")
print("Date/Heure : {}".format(date_heure))
print("Expéditeur : {} ({})".format(expediteur, tel_expediteur))
print("Destinataire : {} ({})".format(destinataire, tel_destinataire))
print("Montant : {:.2f} CDF".format(montant))
print("Frais : {:.2f} CDF".format(frais))
print("Total débité : {:.2f} CDF".format(total_debite))
print("Référence : {}".format(reference))

# Affichage avec l'opérateur %
print("\n=== REÇU (% operator) ===")
print("Date/Heure : %s" % date_heure)
print("Expéditeur : %s (%s)" % (expediteur, tel_expediteur))
print("Destinataire : %s (%s)" % (destinataire, tel_destinataire))
print("Montant : %.2f CDF" % montant)
print("Frais : %.2f CDF" % frais)
print("Total débité : %.2f CDF" % total_debite)
print("Référence : %s" % reference)