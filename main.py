
from add_movie import add_movie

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
        add_movie()

    elif choice == "6":
        print("Thank you for using Movie Watchlist Manager!")
        break

    else:
        print("This option is not available yet.")
