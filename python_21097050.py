#### Global Variables ####
read = "read"
toread = "to-read"
column_headers = ["ISBN", "Author", "Title", "Publisher", "Genre", "Year Published", "Date Purchased", "Status"]


#### Functions ####

# DEVELOPED BY: KARL
# EDITED BY: JERRY
#Takes information from the Text File and places it in a Nested List which can be read by the Program
def databaseimport():
    lineslist = []
    mainnestedlist = []
    # Opens the Text file
    try:
        with open("books_21097050.txt", 'r') as file:
            for line in file:
                # Append entire line to lineslist
                lineslist.append(line.strip())
                # Split each line into a list using commas and append to MainDoubleList
                templist = line.strip().split(',')
                mainnestedlist.append(templist)
    except:
        print("[ERROR!] - SOMETHING WENT WRONG WITH THE DATABASE FILE!") # Error Message if The File is not found
    return mainnestedlist



# DEVELOPED BY: KARL
def file_test(database):  # Tests for if Database is Empty!
    if not database: #If database is Empty it is returns a True
        return True
    else:
        return False #If database has data in it, returns a False

#Does Date Error checking using the format of (DD - MM - YYYY)

# DEVELOPED BY: JERRY
# EDITED BY: KARL
def date_checking(yearpublish):
    while True:
        # Asks user to input the year
        year = input("1. Enter the year (YYYY): ")

        # Checks if the inputted year is valid
        if year.isdigit() and int(year) >= int(yearpublish) and len(year) == 4:
            break
        elif year.isdigit() == False or len(
                year) != 4:  # Checks if the year is all numbers and makes sure there are only 4 digits
            print(
                "\n[Error] - Invalid year, please re-enter the year in the correct format (e.g. 2020) and refrain "
                "from using alphabets and/or special characters.\n")
        elif int(year) < int(yearpublish):  # Checks if the entered year is lower than the year the book was published
            print("\n[Error] - The year of purchase can not be before the year the book was published.\n")

    while True:
        # Asks user to input the month
        month = input("2. Enter the month (MM): ")

        if month.isdigit() and 12 >= int(month) >= 1 and len(
                month) == 2:  # Checks if the month entered are numbers, no other months like -1 or 13 exist,
            # makes sure the format is two digit
            break
        else:
            print(
                "\n[Error] - Invalid month, please re-enter the month in the correct format (e.g. 04 or 10) and "
                "refrain from using alphabets and/or special characters.\n")

    while True:
        # Asks user to input the day
        day = input("3. Enter the day (DD): ")
        # Checks if the month selected has 31 days in it
        if month == "01" or month == "03" or month == "05" or month == "07" or month == "08" or month == "10" or month == "12":
            # Checks if the inputted day is valid
            if day.isdigit() and 31 >= int(day) >= 1 and len(day) == 2:
                break
            else:
                print(
                    "\n[Error] - Invalid day, please re-enter the day in the correct format (e.g. 05 or 21) and "
                    "refrain from using alphabets and/or special characters.\n")
        # Checks if the month selected has 30 days in it
        elif month == "04" or month == "06" or month == "09" or month == "11":
            # Checks if the inputted day is valid
            if day.isdigit() and 30 >= int(day) >= 1 and len(day) == 2:
                break
            else:
                print(
                    "\n[Error] - Invalid day, please re-enter the day in the correct format (e.g. 05 or 21) and "
                    "refrain from using alphabets and/or special characters.\n")
        # Checks if the month is february
        elif month == "02":
            # checks if it is a leap year
            if int(year) % 4 == 0 or int(year) % 400 == 0:
                # checks if the inputted day is valid
                if day.isdigit() and 29 >= int(day) >= 1 and len(day) == 2:
                    break
                else:
                    print(
                        "\n[Error] - Invalid day, please re-enter the day in the correct format (e.g. 05 or 21) and "
                        "refrain from using alphabets and/or special characters.\n")
            # If it isn't a leap year
            else:
                # checks if the inputted day is valid
                if day.isdigit() and 28 >= int(day) >= 1 and len(day) == 2:
                    break
                else:
                    print(
                        "\n[Error] - Invalid day, please re-enter the day in the correct format (e.g. 05 or 21) and "
                        "refrain from using alphabets and/or special characters.\n")

    # Variable used to contain and format the date of purchase
    newdatepurchase = f"{day}-{month}-{year}"
    return newdatepurchase


# DEVELOPED BY: JERRY
# EDITED BY: KARL
# Adds new book into the database
def add_book(AddDatabase):
    cont = True

    while cont:
        # Prints the instructions on how to add a new book into the system
        print(
            "\n========================================================================================================================")
        print(
            "- Follow the format to add a new book: ISBN, author, title, publisher, genre, year published, date purchased, and status")
        print(
            "========================================================================================================================")

        # Adding ISBN into the system
        while True:
            checkisbnlist = []  # List storing all ISBN in the text file
            isbn = input("\n[1] Add your ISBN (Must be in ISBN-13): ")
            try:
                # For loop to take all the ISBN inside the text file and appends it into the checkisbnlist
                for idx in range(len(AddDatabase)):
                    checkisbnlist.append(AddDatabase[idx][0])
            finally:
                # ISBN validation checking
                if len(isbn) == 13 and isbn.isdigit():  # Checks if the ISBN is an ISBN-13 and the input are all numbers
                    # Checking if the ISBN already exists inside the text file or not
                    if isbn not in checkisbnlist:
                        break
                    else:
                        print("\n[Error] - This ISBN already exists in the system. Please enter a different ISBN.")
                else:
                    print(
                        "\n[Error] - This system only accepts ISBN-13. Please re-enter your ISBN and refrain from using alphabets and/or special characters.\n")

        # Prompts user to add the author name into the system
        print("\n[2] Add your author: ")

        while True:
            firstname = input("1. Enter author's first name: ")

            if firstname.isalpha():  # Checks if the input is fully alphabetical
                break
            else:
                print(
                    "\n[Error] - Author name is invalid, please only enter alphabets and be mindful of spaces. Re-enter your author name.")

        while True:
            middlename = input("2. (Optional) [Press ENTER to skip] Enter author's middle name: ")

            if middlename.isalpha():  # Checks if the input is fully alphabetical
                break
            elif middlename == "":  # Checks if the user wants to skip
                break
            else:
                print(
                    "\n[Error] - Author name is invalid, please only enter alphabets and be mindful of spaces. Re-enter your author name.")

        while True:
            lastname = input("3. Enter author's last name: ")

            if lastname.isalpha():  # Checks if the input is fully alphabetical
                break
            else:
                print(
                    "\n[Error] - Author name is invalid, please only enter alphabets and be mindful of spaces. Re-enter your author name.")

        # Checks if the user provided a middle name or not so that it can be formatted into the text file properly
        if middlename == "":
            author = f"{firstname.lower().capitalize()} {lastname.lower().capitalize()}"
        else:
            author = f"{firstname.lower().capitalize()} {middlename.lower().capitalize()} {lastname.lower().capitalize()}"

        # Adding title of the book into the system
        while True:
            title = input("\n[3] Add your book title: ")
            if title != "":  # Checks if the user didn't enter anything
                break
            else:
                print("\n[Error] - There must be a title for your book.")

        # Adding the publisher of the book into the system
        while True:
            publisher = input("\n[4] Add your publisher: ")
            if publisher != "":  # Checks if the user didn't enter anything
                break
            else:
                print("\n[Error] - There must be a publisher for your book.")

        # Adding the genre of the book into the system
        while True:
            genre = input("\n[5] Add your genre: ")
            if genre != "":  # Checks if the user didn't enter anything
                break
            else:
                print("\n[Error] - There must be a genre for your book.")

        # Adding the year the book was published in
        while True:
            yearpublished = input("\n[6] Add the year the book was published in: ")

            if yearpublished.isdigit() and int(yearpublished) >= 2007 and len(yearpublished) == 4:
                break
            elif not yearpublished.isdigit():  # Checks if the user input are numbers
                print("\n[Error] - Please enter numbers only.")
            elif len(yearpublished) > 4:  # Checks if they enter a year above 9999 (e.g. year 20112)
                print("\n[Error] - This year is too large.")
            else:  # Checks if the year is above 2007 (Since all ISBN-13 starts after 2006)
                print("\n[Error] - Sorry, but we do not accept books that are published before the year 2007.")

        # Prompts user to add the date of purchase
        print("\n[7] Add the date of purchase (DD-MM-YYYY): ")
        datepurchased = date_checking(yearpublished)

        # Adding the status of the book
        while True:
            status = input("\n[8] Add status of the book (read/to-read): ").lower()
            # Checks to make sure that the user must input only read or to-read
            if status == "read" or status == "to-read":
                break
            else:
                print(
                    "\n[Error] - Status is invalid, please re-enter either 'read' or 'to-read' and refrain from using numbers and/or special characters.")

        # Adds the new book information inside it
        newlineList = [isbn, author, title, publisher, genre, yearpublished, datepurchased, status]
        AddDatabase.append(newlineList)

        # Message prompt to notify the user that the book has been successfully added
        print(
            "\n--------------------------------------------------------\n  New book has been successfully added into the system!\n--------------------------------------------------------\n")
        # Asks if the user would like to add another book into the system
        while True:
            print("~ Would you like to add another book? \n[1] Yes \n[2] No")
            UInput = input("\nEnter your choice: ").lower()

            if UInput == "1" or UInput == "yes":
                break
            elif UInput == "2" or UInput == "no":
                cont = False
                break
            else:
                print("\n[Error] - Please enter '1', '2', 'Yes' or 'No'.\n")


# DEVELOPED BY: CHRIS
# EDITED BY: KARL AND JERRY
# deleting books in database
def del_book_database(delBook):
    repeat_Cont = False  # Allows the while loop to "Cont(inue)" to loop
    display_Cont = True
    # Almost all variable names in this function starts or ends with "del", for example, delisbnlist is read as "delete isbn list"

    while display_Cont:
        # Prompts user to select an option for deleting book(s)
        print("\n===============================\nSelect an option to delete book\n===============================")
        search_book_display()

        # Option variable used to ask if user would like to delete by ISBN, author & title or go back
        option = input("\nEnter your option: ")

        # User selects ISBN
        if option == '1':
            # Prompt to show that the user has selected ISBN as their option
            isFound, del_line = search_book_isbn(delBook)
            if isFound:
                # If it is Found, it pops the specified data in the database.
                delBook.pop(del_line)
                # Prompt to show user that the book has indeed been deleted
                print(
                    "\n-----------------------------------\nBook has been successfully deleted!\n-----------------------------------")
                repeat_Cont = True #if Book is found Give the option to delete more books

            else:
                repeat_Cont = False #If Book is Not Found OR User decided to Exit Makes sure it Doesnt Give the User the option to delete more books

        # User selects Author & Title
        elif option == '2':
            # Prompt to show the user they have chosen author & title
            isFound, del_line = search_book_at(delBook)
            if isFound:
                # if it matches it deletes the data in the database
                # .index() method example: testlist = [a,b,c] | testlist.index("a") --> returns 0 because element "a" inside the list is at index 0
                # Used the index of delatlist instead of delBook / database because nested lists are hard to work with when using index() method.
                # Since delBook / database and delatlist have the same indexes when finding the specific author & title, they are used interchangeably.
                delBook.pop(del_line)
                # Prompt to show the user that the book has indeed been deleted
                print(
                    "\n--------------------------\nBook has been successfully deleted!\n--------------------------")
                repeat_Cont = True
                  # used to break out of this while loop
            # if the author and/or title doesn't exist
            else:
                repeat_Cont = False

        elif option == "3":
            break

        # If user didn't enter 1,2 nor 3
        else:
            print("\n[Error] - Please only enter either '1', '2' or '3'.")

        # This while loop is for asking if the user wants to delete more books.
        while repeat_Cont:
            # Prompt asking if user wants to delete more books
            print("\n~ Would you like to delete another book?")
            print("\n[1] Yes")
            print("[2] No")
            # useroption variable is for user to enter their choice
            useroption = input(
                "\nEnter your choice: ").lower()  # lower() method used to format user's choice into lowercase
            # if yes
            if useroption == "1" or useroption == "yes":
                break  # breaks out of this while loop but still loops around this entire function
            # if no
            elif useroption == "2" or useroption == "no":
                display_Cont = False  # Set cont to false to stop and break out of the entire function
                repeat_Cont = False  # breaks out of this while loop
            # if user didn't enter the expected inputs
            else:
                print("\n[ERROR] - Please only enter either '1', '2', 'Yes' or 'No'.")

        # User selects Go Back to the main program




# DEVELOPED BY: KARL
# EDITED BY: JERRY
# Display for Update
def update_display(isfound, databaseline, updateDatabase):
    # Checks if the book is found or not
    if not isfound and databaseline == -1:
        print("Book's information inputed is Invalid")
    elif isfound:
        while True:
            #Gets Title and Author information from the List.
            titlename = updateDatabase[databaseline][2]
            authorname = updateDatabase[databaseline][1]
            display_single_book([updateDatabase[databaseline]], column_headers) #shows the Table Display of the Information
            print(f"The Book {titlename} by {authorname} has been Selected! What Information do you want to edit?")
            print("[1] Publisher")
            print("[2] Genre")
            print("[3] Year Published")
            print("[4] Date Purchased")
            print("[5] Status")
            print("[6] Go Back")
            try:
                displayuserinput = int(input("\nEnter in an Option: "))
            except:
                print("\nInvalid input, Enter in a Valid Option!")
            else:
                # Output for Updating Publisher
                if displayuserinput == 1:
                    # Asked User for Publisher Information
                    publisherinfo = input("Enter in the Updated Information :")
                    # Checks if the Information is Empty
                    if publisherinfo.strip() == '':
                        print("\nUser inputed invalid Information!")
                    else:
                        updateDatabase[databaseline][3] = publisherinfo #Updates the information
                        print("\nInformation has been Updated!")

                # Output for Updating Genre
                elif displayuserinput == 2:
                    # Asked User for Genre Information
                    genreinfo = input("Enter in the Updated Information :")
                    # Checks if the Information is Empty
                    if genreinfo.strip() == '':
                        print("\nUser inputed invalid Information!")
                    else:
                        updateDatabase[databaseline][4] = genreinfo
                        print("\nInformation has been Updated!") #Updates the information

                # Output for Updating Date
                elif displayuserinput == 3:
                    try:
                        userinputyear = input("Enter in the Updated The Year the book is Published:")
                    except:
                        print("Invalid Year has been Inputed, Enter in a Valid Year!")
                    else:
                        databasedate = updateDatabase[databaseline][6].strip().split('-')
                        #Checks if Book is published before 2007
                        if int(userinputyear) <= 2007:
                            print(
                                "\n[Error] - Sorry, but we do not accept books that are published before the year 2007.")
                        #Checks if updated information is After the Book is bought
                        elif int(databasedate[2]) <= int(userinputyear):
                            print("Error has been Found")
                            print("Year Inputted is After Date the Book is Bought")
                        elif int(len(userinputyear)) > 4:  # Checks if they enter a year above 9999 (e.g. year 20112)
                            print("\n[Error] - This year is too large.")
                        elif int(databasedate[2]) >= int(userinputyear):
                            updateDatabase[databaseline][5] = str(userinputyear)
                            print("Information has been Updated!")

                # Output for Updating Date Published information
                elif displayuserinput == 4:
                    userinputyear = date_checking(updateDatabase[databaseline][5]) #Does the Error Checking and Formatting for Date
                    updateDatabase[databaseline][6] = str(userinputyear)  #Updates the Information
                    print("Information has been Updated!")

                # Output for Updating Read Status
                elif displayuserinput == 5:
                    while True:
                        print("What Status do you want to set to on said Book?")
                        print("[1] Read")
                        print("[2] To - Read")
                        print("[3] Go Back")
                        try:
                            userinputifread = int(input("\nEnter in an Option: "))
                        except:
                            print("Invalid Option has been placed!")
                        else:
                            #Options for User to pick aka read/to-read
                            if userinputifread == 1:
                                updateDatabase[databaseline][7] = read
                                print("Information has been Updated!")
                                break
                            elif userinputifread == 2:
                                updateDatabase[databaseline][7] = toread
                                print("Information has been Updated!")
                                break
                            elif userinputifread == 3:
                                break
                            else:
                                print("Option Selected is Invalid!")

                # Exiting the Display
                elif displayuserinput == 6:
                    break
                #Error Checking if User input is unavaliable
                else:
                    print(f"Invalid input, Enter in a Valid Option!\n")

# DEVELOPED BY: CHIA KHANG
# EDITED BY: KARL
# Prints the UI table
def print_table(data, headers):
    column_widths = []  # Create an empty list to store the widths of each column
    if file_test(data):
        print("There is no Books to Display! The Database is Currently Empty!")
    else:

        # Loop through each column to find the maximum width for each
        for i in range(len(headers)):
            max_width = len(headers[i])  # Start with the header width

            # Loop through each row in the data to find the maximum width for this column
            for row in data:
                current_width = len((row[i]))  # Get the length of the data in the current column
                if current_width > max_width:
                    max_width = current_width  # Update the maximum width if needed

            # Append the maximum width of the current column to the list of column widths
            column_widths.append(max_width)

        # Calculate the total width of the table
        total_width = sum(column_widths) + len(column_widths) * 3 + 1  # Total width

        # Print top border of the table
        print("-" * total_width)

        # Print headers
        print_row(headers,column_widths)

        # Print header-divider line
        print("-" * total_width)

        # Print data rows
        for row in data:
            print_row(row,column_widths)

        # Print bottom border of the table
        print("-" * total_width)

# DEVELOPED BY: CHIA KHANG
# Define a function to print a row of data
def print_row(wholeRow,column_widths):
    print("|", end="")
    print("|".join(f" {str(cell):<{width}} " for cell, width in zip(wholeRow, column_widths)) + "|")

# Prints a two column table that only shows the specified info
def display_single_book(singleList, columnheaders):
    print_table(singleList, columnheaders)

# DEVELOPED BY: JERRY
# Displays the search book UI
def search_book_display():
    # Prompts UI asking to search book by ISBN or Author and Title
    print("==============================================")
    print("~ How would you like to search the book by?")
    print("\n[1] ISBN \n[2] Author and Title\n[3] Go Back")
    print("==============================================")

# DEVELOPED BY: JERRY
# EDITED BY: KARL
# Searching books in the database by ISBN
def search_book_isbn(ISBNSearchDatabase):
    # List to store all ISBN in the BookList variable
    IsbnList = []
    # For loop to take all the ISBN inside the text file and appends it into the IsbnList
    for i in range(len(ISBNSearchDatabase)):
        IsbnList.append(ISBNSearchDatabase[i][0])

    # Prompts user to enter the ISBN
    print("----------------")
    print("      ISBN")
    print("----------------")
    while True:
        Isbn = input("\nPlease enter the ISBN: ")
        # Checks if the ISBN entered has 13 digits, checks if input are numbers and that the ISBN exists in the BookList
        if Isbn == "-":
            return False, -2
        elif len(Isbn) == 13 and Isbn.isdigit() and Isbn in IsbnList:
            break
        elif len(Isbn) != 13 or Isbn.isdigit() == False:
            print(
                "\n[Error] - Please enter a ISBN in the ISBN-13 format and refrain from using alphabets and/or special characters or enter '-' to go back")
        else:
            print(f"\n[Error] - The ISBN '{Isbn}' does not exist in this system.")
            return False, -1
    # Searches through the BookList to find the information the user wants by ISBN
    for i in range(len(ISBNSearchDatabase)):
        if Isbn == ISBNSearchDatabase[i][0]:
            return True, i

# DEVELOPED BY: JERRY
# EDITED BY: KARL
# Searching books in the database by Author and Title
def search_book_at(ATSearchDatabase):
    # Cont is short for continue
    Cont = True
    AList = []  # Author List, used to store all Author names in the booklist
    TList = []  # Title list, used to store all Titles in the booklist
    ATList = []  # Author and Title list, stores the pair of author and title. Used to check whether the author has actually created the title and vice versa.

    # For loop to iterate through all Author and Titles in the booklist and stores it into the AList and TList
    for i in range(len(ATSearchDatabase)):
        AList.append(ATSearchDatabase[i][1].lower().replace(" ",
                                                            ""))  # stores author names into AList. lower() method used to make all letters lowercase and replace() method used to get rid of any spaces.
        TList.append(ATSearchDatabase[i][2].lower().replace(" ", ""))  # stores titles into TList.

    # For loop used to pair the AList and TList together and stores it into the ATList
    # This ensures that when user enters an author, the title they are looking for must be made by the author and vice versa
    for (a, t) in zip(AList, TList):
        ATList.append([a, t])

    while Cont:
        # UI prompt for author name
        print("---------------------")
        print("   1. Author name")
        print("---------------------")
# Prompts user to enter the author name
        Author = input("\nPlease enter the author's name: ")
        # Checks if the author exists in the system

        # UI prompt for book title
        print("\n---------------------")
        print("   2. Book title")
        print("---------------------")
        # Prompts user to enter the book title
        Title = input("\nPlease enter the title: ")
        # Checks if the title exists in the system

        CheckATList = [Author.lower().replace(" ", ""), Title.lower().replace(" ",
                                                                              "")]  # Variable used to pair the user entered author name and title. Its used to check with the ATList.
        # lower() method used to make all letters lowercase and replace() method used to get rid of any spaces.

        # Checks if the user entered author did indeed create the user entered title and vice versa.
        if CheckATList in ATList:
            # For loop to iterate through the BookList
            for i in range(len(ATSearchDatabase)):
                # Compares the user entered input and the information inside the BookList to display it.
                if sorted(ATSearchDatabase[i][1].lower().replace(" ", "")) == sorted(
                        Author.lower().replace(" ", "")) and sorted(
                    ATSearchDatabase[i][2].lower().replace(" ", "")) == sorted(Title.lower().replace(" ", "")):
                    return True, i
        else:
            # Variable used to store the error message. AT stands for author and title.
            ATError = f"\n [Error] - No results for \"{Title} by {Author}\""
            print("")  # print statement to create a new line. for spacing.

            # For loop to check how long the error message is and prints "=" to make a border that fits the size of the message.
            for _ in ATError:
                print("=", end="")

            print(ATError)  # Prints the error message

            for _ in ATError:
                print("=", end="")

            # Asks the user if they would like to re-enter the author and title again.
            # Made this so it doesn't instantly loop and disorientates the user.
            while True:
                print("\n~ Would you like to try again?")
                print("\n[1] Yes \n[2] No")
                UserInput = input("\nEnter your choice: ").lower()

                if UserInput == "yes" or UserInput == "1":
                    break
                elif UserInput == "no" or UserInput == "2":
                    return False, -2
                else:
                    print("\n[Error] - Please enter either '1', '2', 'Yes' or 'No'.")


# DEVELOPED BY: KARL
# Saves new info into the database
def saving_info(newDatabase):
    f = open("books_21097050.txt", "w")
    for linenum in range(int(len(newDatabase))):
        lineinfo = f"{newDatabase[linenum][0]},{newDatabase[linenum][1]},{newDatabase[linenum][2]},{newDatabase[linenum][3]},{newDatabase[linenum][4]},{newDatabase[linenum][5]},{newDatabase[linenum][6]},{newDatabase[linenum][7]}\n"
        f.writelines(lineinfo)


# Opening and loading Project

## DEVELOPED BY: KARL, JERRY, CHIA KHANG AND CHRIS
#Imports the Text File into a Nested List
libarydatabase = databaseimport()

while True:
#Main Menu for Programme
    print("\n===============================")
    print(" Welcome to the Book Database!")
    print("===============================\n")
    print("[1] Add Book in Records")
    print("[2] Delete Book from Records")
    print("[3] Update / Edit Book from Record")
    print("[4] Display Books")
    print("[5] Search for Books")
    print("[6] Exit Program")
    try:
        mainuserinput = int(input("\nEnter in an Option: "))
    except:
        print("Invalid input, Enter in a Valid Option!")
    else:

        # Add Book Function
        if mainuserinput == 1:
            add_book(libarydatabase)

        # Delete Book(s) from Records
        elif mainuserinput == 2:
            #Error Checking if Database is Unavaliable
            if file_test(libarydatabase):
                print(
                    "\n------------------------------------------------------------------------\n[ERROR] - There are no books to delete! The database is currently empty!\n------------------------------------------------------------------------")
            else:
                del_book_database(libarydatabase)

        # Update / Edit Book(s) from Records
        elif mainuserinput == 3:
            # Error Checking if Database is Unavaliable
            if file_test(libarydatabase):
                print("\n------------------------------------------------------------------------")
                print("[ERROR] - There are no books to update! The database is currently empty!")
                print("------------------------------------------------------------------------")
            else:
                while True:
                    print(
                        "\n==================================\nOptions to Select a book to Update\n==================================")
                    search_book_display()
                    try:
                        UpdateSearchUserInput = int(input("\nEnter in an Option: "))
                    except:
                        print("\n[Error] -Invalid input, Enter in a Valid Option!")
                    else:
                        #Search Book by Using ISBN
                        if UpdateSearchUserInput == 1:
                            TFvalue, bookline = search_book_isbn(libarydatabase)
                            update_display(TFvalue, bookline, libarydatabase)
                        #Search Book by using Author and Title
                        elif UpdateSearchUserInput == 2:
                            TFvalue, bookline = search_book_at(libarydatabase)
                            update_display(TFvalue, bookline, libarydatabase)
                        #Exit and return back to the Main Page
                        elif UpdateSearchUserInput == 3:
                            break
                        #Error Checking if user input is Invalid
                        else:
                            print("\n[Error] - Invalid input, Enter in a Valid Option!")

        # Display all Books
        elif mainuserinput == 4:
            # Error Checking if Database is unavaliable
            if file_test(libarydatabase):
                print(
                    "\n------------------------------------------------------------------------\n[ERROR] - There are no books to display! The database is currently empty!\n------------------------------------------------------------------------")
            else:
                print_table(libarydatabase, column_headers)
                # code for Display books

        # Search for Book(s)
        elif mainuserinput == 5:
            # Error Checking if Database is unavaliable
            if file_test(libarydatabase):
                print(
                    "\n------------------------------------------------------------------------\n[ERROR] - There are no books to search! The database is currently empty!\n------------------------------------------------------------------------")
            else:

                while True:
                    #Displays Search Book Menu
                    search_book_display()
                    userchoice = input("\nEnter your choice: ")
                    #Search Book by ISBN
                    if userchoice == "1":
                        info, dataline = search_book_isbn(libarydatabase)
                        if info:
                            display_single_book([libarydatabase[dataline]], column_headers)
                            break
                    #Search Book by Author and Title
                    elif userchoice == "2":
                        info, dataline = search_book_at(libarydatabase)
                        if info:
                            display_single_book([libarydatabase[dataline]], column_headers)
                            break
                    #Exit and return to the Main Page
                    elif userchoice == "3":
                        break
                    #Error Checking if input from User is Invalid
                    else:
                        print("\n[Error] - Please only enter either '1', '2' or '3'.")

        # Exits the Program
        elif mainuserinput == 6:
            #Runs the rewriting the information from the Nested list to the Text File
            saving_info(libarydatabase)
            print("\n=================================")
            print("Thank you for using the Database!")
            print("=================================\n")
            break
        else:
            print("[Error] - Invalid input, Enter in a Valid Option!")
