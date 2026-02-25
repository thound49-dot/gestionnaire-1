etudiants = []

def afficher_etudiants():
    if not etudiants:
        print(" Aucun étudiant enregistré.")
    else:
        print("\n Liste des étudiants :")
        for e in etudiants:
            print(f"Matricule: {e['matricule']} | Nom: {e['nom']} | Prénom: {e['prenom']} | Note: {e['note']}")

def ajouter_etudiant():
    matricule = input("Entrez le matricule : ")
    nom = input("Entrez le nom : ")
    prenom = input("Entrez le prénom : ")
    note = float(input("Entrez la note : "))
    etudiants.append({"matricule": matricule, "nom": nom, "prenom": prenom, "note": note})
    print("Étudiant ajouté avec succès.")

def modifier_etudiant():
    matricule = input("Entrez le matricule de l'étudiant à modifier : ")
    for e in etudiants:
        if e["matricule"] == matricule:
            print("Étudiant trouvé. Entrez les nouvelles informations :")
            e["nom"] = input("Nouveau nom : ")
            e["prenom"] = input("Nouveau prénom : ")
            e["note"] = float(input("Nouvelle note : "))
            print("Modification effectuée.")
            return
    print("Étudiant introuvable.")

def supprimer_etudiant():
    matricule = input("Entrez le matricule de l'étudiant à supprimer : ")
    for e in etudiants:
        if e["matricule"] == matricule:
            etudiants.remove(e)
            print("Étudiant supprimé.")
            return
    print("Étudiant introuvable.")

def menu():
    while True:
        print("\n--- Menu Gestion des Étudiants ---")
        print("1. Voir la liste des étudiants")
        print("2. Ajouter un étudiant")
        print("3. Modifier un étudiant")
        print("4. Supprimer un étudiant")
        print("5. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            afficher_etudiants()
        elif choix == "2":
            ajouter_etudiant()
        elif choix == "3":
            modifier_etudiant()
        elif choix == "4":
            supprimer_etudiant()
        elif choix == "5":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, veuillez réessayer.")

if __name__ == "__main__":
    menu()