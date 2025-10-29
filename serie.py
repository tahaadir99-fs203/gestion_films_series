class Serie:
    def __init__(self, titre, saisons, episodes, createur, genre):
        self.titre = titre
        self.saisons = saisons
        self.episodes = episodes
        self.createur = createur
        self.genre = genre

    def __str__(self):
        return f"Serie: {self.titre} - {self.saisons} saisons, {self.episodes} episodes | Creee par {self.createur} | Genre: {self.genre}"    