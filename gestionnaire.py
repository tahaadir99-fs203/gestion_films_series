import json
import os

class GestionnaireMedias:
    def __init__(self, fichier_json="data/medias.json"):
        self.fichier_json = fichier_json
        self.medias = self.charger()

    def charger(self):
        if os.path.exists(self.fichier_json):
            with open(self.fichier_json, "r", encoding="utf-8") as f:
                return json.load(f)
        return []

    def sauvegarder(self):
        with open(self.fichier_json, "w", encoding="utf-8") as f:
            json.dump(self.medias, f, indent=4, ensure_ascii=False)

    def ajouter(self, media):
        self.medias.append(media)
        self.sauvegarder()
        print("Media ajoute avec succes !")

    def afficher(self):
        if not self.medias:
            print("Aucun media trouve.")
        for m in self.medias:
            print(f"- {m['type']} : {m['titre']} ({m['annee']})")

    def rechercher(self, titre):
        resultats = [m for m in self.medias if titre.lower() in m["titre"].lower()]
        if resultats:
            for m in resultats:
                print(f"{m['type']} : {m['titre']} ({m['annee']})")
        else:
            print("Aucun media trouve avec ce titre.")

    def supprimer(self, titre):
        avant = len(self.medias)
        self.medias = [m for m in self.medias if m["titre"].lower() != titre.lower()]
        if len(self.medias) < avant:
            self.sauvegarder()
            print("Media supprime avec succes.")
        else:
            print("Titre introuvable.")                                                   