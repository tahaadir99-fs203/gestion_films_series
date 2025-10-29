class Film:
    def __init__(self, titre, annee, realisateur, genre):
        self.titre = titre
        self.annee = annee
        self.realisateur = realisateur
        self.genre = genre

    def __str__(self):
        return f"Film: {self.titre} ({self.annee})  - Realise par {self.realisateur} | Genre: {self.genre}"    