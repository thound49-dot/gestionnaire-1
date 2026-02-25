import argparse

class Gestionnaire:
    def __init__(self, nom, note, tache):
        # Les "attributs" de la classe : données stockées
        self.etudiants = {}
        self.taches = []
        self.nom = nom
        self.note = note
        self.tache = tache

    # --- Gestion des étudiants ---
    def ajouter_etudiant(self, nom):
        self.etudiants[nom] = []
        print(f"Étudiant {nom} ajouté.")

    def ajouter_note(self, nom, note):
        if nom in self.etudiants:
            self.etudiants[nom].append(note)
            print(f"Note {note} ajoutée à {nom}.")
        else:
            print("Étudiant introuvable.")

    def moyenne(self, nom):
        if nom in self.etudiants and self.etudiants[nom]:
            moy = sum(self.etudiants[nom]) / len(self.etudiants[nom])
            print(f"Moyenne de {nom}: {moy:.2f}")
        else:
            print("Pas de notes ou étudiant introuvable.")

    def lister_notes(self, nom):
        if nom in self.etudiants:
            print(f"Notes de {nom}: {self.etudiants[nom]}")
        else:
            print("Étudiant introuvable.")

    # --- Gestion des tâches ---
    def ajouter_tache(self, description):
        self.taches.append({"desc": description, "done": False})
        print(f"Tâche '{description}' ajoutée.")

    def lister_taches(self):
        for i, t in enumerate(self.taches, 1):
            status = "✔️" if t["done"] else "❌"
            print(f"{i}. {t['desc']} [{status}]")

    def terminer_tache(self, index):
        if 0 <= index-1 < len(self.taches):
            self.taches[index-1]["done"] = True
            print(f"Tâche {index} terminée.")
        else:
            print("Index invalide.")


# --- CLI avec argparse ---
parser = argparse.ArgumentParser(description="Gestionnaire Étudiants & Tâches")
parser.add_argument("action", help="Action à effectuer")
parser.add_argument("params", nargs="*", help="Paramètres de l'action")
args = parser.parse_args()

#gestionnaire = Gestionnaire()

if args.action == "ajouter_etudiant":
    Gestionnaire.ajouter_etudiant(args.params[0])
elif args.action == "ajouter_note":
    Gestionnaire.ajouter_note(args.params[0], float(args.params[1]))
elif args.action == "moyenne":
    Gestionnaire.moyenne(args.params[0])
elif args.action == "lister_notes":
    Gestionnaire.lister_notes(args.params[0])
elif args.action == "ajouter_tache":
    Gestionnaire.ajouter_tache(" ".join(args.params))
elif args.action == "lister_taches":
    Gestionnaire.lister_taches()
elif args.action == "terminer_tache":
    Gestionnaire.terminer_tache(int(args.params[0]))
else:
    print("Action inconnue.")


#name = input("Entrer un nom :")
#note = float(input("Entrer un nom :"))
#tache = input("Entrer la tache à executer :")

#E = Gestionnaire(name, note, tache)
#Listes = []
#Listes = Listes.append(E)

#print("attribut du nouvel etudiant :", E)
#print("liste des taches :", Listes)