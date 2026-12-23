# Function to add a new movie to the watchlist
import json
import os
FILE_NAME = "movies.json"
def add_movie(title, genre, year):
    # Check whether the movie title is empty
    if not title.strip():
        print("Movie title cannot be empty!")
        return
    # Load existing movies
    movies = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            movies = json.load(file)
    # Create a new movie
    movie = {
        "title": title,
        "genre": genre,
        "year": year,
        "watched": False
    }
    # Add movie to the list
    movies.append(movie)
    # Save movies into JSON file
    with open(FILE_NAME, "w") as file:
        json.dump(movies, file, indent=4)
    print("Movie added successfully!")
# Test the function
if __name__ == "__main__":
    title = input("Enter movie title: ")
    genre = input("Enter movie genre: ")
    year = int(input("Enter release year: "))
    add_movie(title, genre, year)
