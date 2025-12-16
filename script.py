from func import StudentManager

def main():
    manager = StudentManager("data.txt")

    print("Welcome to the Students Enrollment System")

    while True:
        print("\nWhat would you like to do today?")
        print("1. Add a student")
        print("2. Search for student")
        print("3. Edit student info")
        print("4. Remove a student")
        print("5. Print the student list")
        print("6. Save the data to a file")

        choice = input("")
        if choice == "1":
            print("Enter id of the student, followed by the student's information.")
            while True:
                manager.add_student()
                print("Do you want to add more students? y(yes)/n(no)")
                add_more = input().lower()
                if add_more not in ("y","yes"):
                    break
                else:
                    print("Enter id of the student, followed by the student's information.")         
       
        elif choice == "2":
            manager.search_student()      
               
        elif choice == "3":
            manager.edit_student()
      
        elif choice == "4":
            manager.remove_student()
      
        elif choice == "5":
            manager.print_students()
       
        elif choice == "6":
            manager.save_data()
      
        else:
            print("Invalid choice")
        
        print("What you like to continue(y/yes), or exit the program(n/no)?")
        cont = input().lower()
        if cont not in ("y", "yes"):
            break

if __name__ == "__main__":
    main()