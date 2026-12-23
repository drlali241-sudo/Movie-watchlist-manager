
import json
import os

FILE_NAME = "movies.json"


def view_movies():
    if not os.path.exists(FILE_NAME):
        print("No movies found!")
        return

    with open(FILE_NAME, "r") as file:
        movies = json.load(file)

    if not movies:
        print("No movies in your watchlist!")
        return

    print("\n========== ALL MOVIES ==========")

    for i, movie in enumerate(movies, start=1):
        status = "Watched" if movie["watched"] else "Not Watched"

        print(f"\nMovie {i}")
        print("Title:", movie["title"])
        print("Genre:", movie["genre"])
        print("Year:", movie["year"])
        print("Status:", status)

    print("\n================================")


def search_movie(title):
    if not os.path.exists(FILE_NAME):
        print("No movies found!")
        return

    with open(FILE_NAME, "r") as file:
        movies = json.load(file)

    found = False

    for movie in movies:
        if title.lower() in movie["title"].lower():
            print("\n========== MOVIE FOUND ==========")
            print("Title:", movie["title"])
            print("Genre:", movie["genre"])
            print("Year:", movie["year"])
            print("Status:", "Watched" if movie["watched"] else "Not Watched")
            print("=================================")
            found = True

    if not found:
        print("Movie not found!")
