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


def delete_movie(title):
    movies = load_movies()

    for movie in movies:
        if movie["title"].lower() == title.lower():
            print("Movie Found:", movie["title"])

            confirm = input("Are you sure you want to delete? (yes/no): ")

            if confirm.lower() == "yes":
                movies.remove(movie)
                save_movies(movies)
                print("Movie deleted successfully!")
            else:
                print("Deletion cancelled!")

            return

    print("Movie not found!")


if __name__ == "__main__":
    title = input("Enter movie title to delete: ")
    delete_movie(title)