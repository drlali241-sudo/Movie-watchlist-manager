from add_movie import add_movie
from search_movie import view_movies, search_movie
from update_movie import mark_as_watched
from delete_movie import delete_movie
def main():
    while True:
        print("\n================================")
        print("     MOVIE WATCHLIST MANAGER")
        print("================================")
        print("1. Add Movie")
        print("2. View All Movies")
        print("3. Search Movie")
        print("4. Mark Movie as Watched")
        print("5. Delete Movie")
        print("6. Exit")
        choice = input("\nEnter your choice: ")
        if choice == "1":
            title = input("Enter movie title: ")
            genre = input("Enter movie genre: ")
            try:
                year = int(input("Enter release year: "))
                add_movie(title, genre, year)
            except ValueError:
                print("Please enter a valid release year!")
        elif choice == "2":
            view_movies()
        elif choice == "3":
            title = input("Enter movie title to search: ")
            search_movie(title)
        elif choice == "4":
            title = input("Enter movie title: ")
            mark_as_watched(title)
        elif choice == "5":
            title = input("Enter movie title to delete: ")
            delete_movie(title)
        elif choice == "6":
            print("Thank you for using Movie Watchlist Manager!")
            break
        else:
            print("Invalid choice! Please try again.")
if __name__ == "__main__":
    main()
