# Movie Watchlist Manager

## 1. Project Overview

Movie Watchlist Manager is a Python-based application developed to manage a personal movie collection. It allows users to add, view, search, update and delete movie records easily.

The application stores movie information in a JSON file, making it simple to maintain and retrieve movie details.

## 2. Objectives

- To develop a simple movie management application using Python.
- To add and maintain movie details.
- To search for movies by title.
- To track watched and unwatched movies.
- To delete unwanted movie records.
- To implement file handling using JSON.
- To understand collaborative development using Git and GitHub.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application development |
| JSON | Data storage |
| Git | Version control |
| GitHub | Team collaboration |
| VS Code | Code editor |
| Git Bash | Git commands |

## 4. Features

1. **Add Movie:** Add movie title, genre and release year.
2. **View All Movies:** Display all movies stored in the watchlist.
3. **Search Movie:** Search for a movie using its title.
4. **Mark as Watched:** Update the watched status of a movie.
5. **Delete Movie:** Remove a movie from the watchlist.
6. **Exit:** Close the application.

## 5. Project Structure

```text
Movie-Watchlist-Manager/
│
├── main.py
├── add_movie.py
├── search_movie.py
├── update_movie.py
├── delete_movie.py
├── movies.json
├── README.md
├── .gitignore
├── tests/
└── .github/
    └── workflows/
```

## 6. Description of Modules

- **main.py:** Provides the main menu and integrates all modules.
- **add_movie.py:** Adds new movie details.
- **search_movie.py:** Displays and searches movie records.
- **update_movie.py:** Changes a movie's watched status.
- **delete_movie.py:** Deletes selected movie records.
- **movies.json:** Stores movie information in JSON format.

## 7. Data Storage

The application uses a JSON file named `movies.json` to store movie information.

Each movie record contains:

- Title
- Genre
- Release Year
- Watched Status

Example:

```json
[
    {
        "title": "Inception",
        "genre": "Science Fiction",
        "year": 2010,
        "watched": false
    }
]
```

## 8. Installation and Execution

### Requirements
- Python 3.x
- Visual Studio Code or any Python editor
- Git (for version control)

### Steps to Run

1. Download or clone the project repository.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Execute the following command:

```bash
python main.py
```

5. Select an option from the displayed menu.
6. Follow the instructions to manage movies.

## 9. Team Collaboration

The project was developed using Git and GitHub with a feature-branch workflow.

- **Samyuktha:** Add Movie
- **Gagan:** Search and View Movies
- **Harsha:** Mark as Watched and Delete Movie
- **Durga Prasad:** Main Integration and Testing

Each feature was developed in a separate branch and integrated into the main branch through pull requests.

## 10. Advantages

- Simple and user-friendly interface.
- Easy movie record management.
- Fast movie searching.
- Tracks watched and unwatched movies.
- Stores data permanently using JSON.
- Supports modular programming.

## 11. Future Enhancements

- Develop a graphical user interface.
- Add movie ratings and reviews.
- Add filtering by genre and release year.
- Implement user login functionality.
- Add database support.

## 12. Conclusion

Movie Watchlist Manager is a simple and useful application for maintaining personal movie records. The project helped demonstrate Python programming, functions, modules, file handling, JSON storage and collaborative software development using Git and GitHub.