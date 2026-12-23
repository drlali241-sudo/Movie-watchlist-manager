import json
import os

def add_movie():
    title = input("Enter movie title: ")
    genre = input("Enter movie genre: ")
    year = input("Enter release year: ")

    filename = "movies.json"

    if os.path.exists(filename):
        with open(filename, "r") as file:
            try:
                movies = json.load(file)
            except json.JSONDecodeError:
                movies = []
    else:
        movies = []

    movie = {
        "title": title,
        "genre": genre,
        "year": year,
        "watched": False
    }

    movies.append(movie)

    with open(filename, "w") as file:
        json.dump(movies, file, indent=4)

    print("Movie added successfully!")