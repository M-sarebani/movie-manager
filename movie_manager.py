movie = []

try:
    file = open("movie.txt", "r")
    movie = file.read().splitlines()
    file.close()
except:
    movie = []

def save_movie():
    file = open("movie.txt", "w")

    for m in movie:
        file.write(m + "\n")

    file.close()
def ask_back():
    if input("Back to menu? (y/n): ") == "n":
        print("Bye")
        exit()

while True:
    print("\n=== Movie Manager ===")
    print("1. Add Movie")
    print("2. Show Movies")
    print("3. Search Movie")
    print("4. Delete Movie")
    print("5. Exit")


    choice = input("\nChoice: ")

    if choice == "1":
        name = input("Movie Name: ")
        movie.append(name)
        save_movie()
        print("Added")
        ask_back()

    elif choice == "2":
        if len(movie) == 0:
            print("No movies yet! ")
        else:
            for i in range(len(movie)):
                print(i + 1, ".", movie[i])
        ask_back()

    elif choice == "3":
        name = input("Search Movie: ")
        if name in movie:
            print("Found it")
        else:
            print("Not found")
        ask_back()

    elif choice == "4":
        name = input("Movie to delete: ")
        if name in movie:
            movie.remove(name)
            save_movie()
            print("Deleted")
        else:
            print("Not found")

        ask_back()

    elif choice == "5":
        break