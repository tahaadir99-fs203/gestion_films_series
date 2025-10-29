from models.film import Film
from models.serie import Serie
from services.gestionnaire import GestionnaireMedias

def menu():
    print("\n Application de gestion des films et des series TV")
    print("1 Ajouter un film")
    print("2 Ajouter une serie")
    print("3 Afficher tous les medias")
    print("4 Rechercher un media")
    print("5 Supprimer un media")
    print("6 Quitter")

def main():
    gestion = GestionnaireMedias()

    while True:
        choix = input("Choisissez une option : ")

        if choix == "1":
            titre = input("Titre du film : ")
            annee = input("Annee : ")
            realisateur = input("Realisateur : ")
            genre = input("Genre : ")
            film = Film(titre, annee, realisateur, genre)
            gestion.ajouter({
                "type": "Film",
                "titre": film.titre,
                "annee": film.annee,
                "realisateur" : film.realisateur,
                "genre" : film.genre
            })
        elif choix == "2":
            titre = input("Titre de la serie : ")
            saisons = input("Nombre de saisons : ")
            episodes = input("Nombre total d'episodes : ")
            createur = input("Createur : ")
            genre = input("Genre : ")
            serie = Serie(titre, saisons, episodes, createur, genre)
            gestion.ajouter({
                "type" : "Serie",
                "titre" : serie.titre,
                "annee" : "N/A",
                "createur" : serie.createur,
                "saisons" : serie.saisons,
                "episodes" : serie.episodes,
                "genre" : serie.genre
            })
        elif choix == "3":
            gestion.afficher()
        elif choix == "4":
            titre = input("Titre a rechercher : ")
            gestion.rechercher(titre)
        elif choix == "5":
            titre = input("Titre a supprimer : ")
            gestion.supprimer()
        elif choix == "6":
            print("Au revoir !")
            break
        else:
            print("Choix invalide, veuillez ressayer.")

if __name__ == "__main__":
    main()                               