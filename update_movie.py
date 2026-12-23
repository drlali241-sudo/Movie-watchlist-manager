import json
import os

FILE_NAME = "movies.json"


def load_movies():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


def save_movies(movies):
    with open(FILE_NAME, "w") as file:
        json.dump(movies, file, indent=4)


def mark_as_watched(title):
    movies = load_movies()

    for movie in movies:
        if movie["title"].lower() == title.lower():
            if movie["watched"]:
                print("Movie is already watched!")
            else:
                movie["watched"] = True
                save_movies(movies)
                print("Movie marked as watched successfully!")
            return

    print("Movie not found!")


if __name__ == "__main__":
    title = input("Enter movie title: ")
    mark_as_watched(title)