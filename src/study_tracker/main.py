from study_tracker.data_loader import StudyDataLoader


def main():
    print("Welcome to Study Tracker")
    print("1. View study sessions")
    print("2. View study summary")
    print("3. Most studied subject")
    print("4. Most productive day")
    print("5. Exit")

    while True:
        choice = input("Enter your choice: ")

        if choice == "1":
            loader = StudyDataLoader()
            loader.display_data()

        elif choice == "2":
            loader = StudyDataLoader()
            loader.display_summary()

        elif choice == "3":
            loader = StudyDataLoader()
            loader.most_studied_subject()

        elif choice == "4":
            loader = StudyDataLoader()
            loader.most_productive_day()

        elif choice == "5":
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()