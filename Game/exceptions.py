class ChampionUnavailableError(Exception):
    def __str__(self):
        return 'The champion is not ready'
