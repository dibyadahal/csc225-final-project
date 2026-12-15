from study_tracker.data_loader import StudyDataLoader


def main():
    print("Welcome to Study Tracker")

    while True:
        print("1. View study sessions")
        print("2. View study summary")
        print("3. Most studied subject")
        print("4. Most productive day")
        print("5.Longest session ")
        print("6.Exit")
        choice = input("Enter your choice:")

        try:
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
                loader = StudyDataLoader()
                loader.longest_session()

            elif choice == "6":
                print("Exiting...")
                break

            else:
                print("Invalid choice. Please try again.")

        except FileNotFoundError as error:
            print("Could not find the study data file:", error)
        except ValueError as error:
            print("There is a problem with the data file:", error)


if __name__ == "__main__":
    main()