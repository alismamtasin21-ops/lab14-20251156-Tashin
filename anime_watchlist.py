class Anime_watchlist:
    def __init__(self, title, genre, status, episodes):
        self.title = title
        self.genre = genre
        self.status = status
        self.episodes = episodes

    def display_info(self):
        print("Title:", self.title)
        print("Genre:", self.genre)
        print("Status:", self.status)
        print("Episodes:", self.episodes)
        print("-" * 25)
        
    def update_status(self, new_status):
        self.status = new_status

anime1 = Anime_watchlist("Attack on Titan", "Action", "Watching", "75")
anime2 = Anime_watchlist("One Piece", "Adventure", "Completed", "1000+")
anime3 = Anime_watchlist("My Hero Academia", "Action", "Plan to Watch", "138")

anime_list = [anime1, anime2, anime3]

print("===== Anime Watchlist =====")
for anime in anime_list:
    anime.display_info()

print("Updating status...\n")
anime3.update_status("Completed")

print("Updated Anime:")
anime3.display_info()