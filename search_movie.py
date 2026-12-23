
import json
import os

FILE_NAME = "movies.json"


# Load movie details from JSON file
def load_movies():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Error reading movie data!")
        return []


# Display all movies
def view_movies():
    movies = load_movies()

    if not movies:
        print("\nNo movies found in your watchlist!")
        return

    print("\n========== YOUR MOVIE WATCHLIST ==========")

    for index, movie in enumerate(movies, start=1):
        print("\nMovie Number:", index)
        print("Title:", movie["title"])
        print("Genre:", movie["genre"])
        print("Release Year:", movie["year"])
        print("Watched:", "Yes" if movie["watched"] else "No")

    print("\n==========================================")


# Search movie by title
def search_movie(title):
    if not title.strip():
        print("Movie title cannot be empty!")
        return

    movies = load_movies()
    found = False

    for movie in movies:
        if title.lower() in movie["title"].lower():
            print("\nMovie Found!")
            print("----------------------------")
            print("Title:", movie["title"])
            print("Genre:", movie["genre"])
            print("Release Year:", movie["year"])
            print("Watched:", "Yes" if movie["watched"] else "No")
            print("----------------------------")
            found = True

    if not found:
        print("\nMovie not found in your watchlist!")


# Main menu for search and view
if __name__ == "__main__":

    while True:
        print("\n====== MOVIE SEARCH MENU ======")
        print("1. View All Movies")
        print("2. Search Movie")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_movies()

        elif choice == "2":
            title = input("Enter movie title to search: ")
            search_movie(title)

        elif choice == "3":
            print("Returning to main program...")
            break

        else:
            print("Invalid choice! Please try again.")
