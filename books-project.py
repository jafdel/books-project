import json, csv, array

# message display string to build upon main menu options during implementation
msg = "Please enter a corresponding number to select one of the below options:\n1 - Add book to collection\n2 - Search collection for books by title\n"
msg += "3 - Sort collection by title\n4 - Find oldest book in collection\n5 - Find newest book in collection\n"
msg += "6 - Export book titles to CSV file\n7 - Export book publication years to CSV file\n8 - Count number of books written by author\n"

# function to format book JSON dictionary strings for display
def format(string):
  return string.replace("[", "").replace("]", "").replace("{", "").replace("},", "").replace("}", "").replace('",', '').replace('"', '').replace(",\n        price", "\n        price")

# function to add book to JSON file
def add_book():
  # unusable variable values to begin with, so that while loop can be used to prevent issues with empty inputs
  title = ""
  author = ""
  genre = ""
  year = -1
  price = -1.00
  # prompts for each of the attributes in the new dictionary (only genre is allowed to be blank)
  while title == "":
    title = input("Enter the book's title:\n")
  while author == "":
    author = input("Enter the book's author:\n")
  genre = input("Enter the book's genre:\n")
  while year < 0 or year > 2024:
    try:
      year = int(input("Enter the book's publication year (must be a number between 0 and 2024):\n"))
    except KeyError:
      year = int(input("Enter the book's publication year (must be a number between 0 and 2024):\n"))
  while price < 0.00:
    price = float(input("Enter the book's price (must be a number to two decimal places):\n"))
  # new dictionary from entered (and verified) values
  data = {
      "title": title,
      "author": author,
      "genre": genre,
      "year": year,
      "price": price
  }
  # JSON object loaded with original file contents
  with open("books.json", "r") as original:
    books = json.load(original)
  # rewriting of the JSON file with new data added to existing contents, properly indented
  with open("books.json", "w") as original:
    json.dump(json.loads(f"{json.dumps(books).replace(']', '')},{json.dumps(data)}]"), original, indent=4)
  # confirmation message
  print(f"\"{title}\" by {author} has been added to the collection.\n")

# function to search JSON file for books based on user-submitted term (matching with book title)
def search():
  # new list to be populated with dictionaries (books) according to search results
  matches = list()
  # empty term so that check cen be made for something actually being entered
  term = ""
  # boolean to represent whether any items have matched
  found = False
  # prompt for search term
  while term == "":
    term = input("Enter search term:\n")
  # JSON object loaded
  with open("books.json", "r") as original:
    books = json.load(original)
    # loop to search through each book looking for entered term
    for book in books:
      # check for existence of term (i.e. that removing it changes the string contents)
      if book["title"].lower().replace(term.lower(), "") != book["title"].lower():
        # matched book added to list of results
        matches.append(book)
        # set found boolean to true
        found = True
    # search results displayed with formatting if they exist, otherwise a message confirming no matches
    if found:
      print(f"Your search results are below:\n{format(json.dumps(matches, indent=4))}")
    else:
      print("No items matched your search.\n")

# function to sort books
def sort():
  # JSON object loaded
  with open("books.json", "r") as original:
    books = json.load(original)
  # new list for sort result
  sorted = list()
  # loop to go through original collection and use new list to sort them
  for book in books:
    # book to be added to new, sorted list
    current = book
    # loop to check each book in new list and compare titles with current for purposes of sorting
    for item in sorted:
      # conditional to check whether this book comes before item in sorted list alphabetically
      if book["title"] < item["title"]:
        # starting index in loop with insertion point established
        index = sorted.index(item)
        # first instance of book at insertion point needing to be stored before moving to new position (last one is appended)
        current = sorted[index]
        # loop to rearrange remaining books in new list so that new addition can be placed in its slot
        for i in range((len(sorted) - 1) - index):
          # temporary use of insertion point (which will be populated after loop) for storage of *next* book (which will mean two successive entries in sorted list)
          sorted[index] = sorted[index + i + 1]
          # *previous* book replacing duplicated of book currently stored at insertion point
          sorted[index + i + 1] = current
          # book stored from insertion point now ready to be either appended or moved to next iteration
          current = sorted[index]
        # book from original collection placed at insertion point
        sorted[index] = book
        break
    # current item added to sorted list
    sorted.append(current)
  # display sorted list
  print(f"The results are below:\n{format(json.dumps(sorted, indent=4))}")

# function to find oldest book
def find_oldest():
  # JSON object loaded
  with open("books.json", "r") as original:
    books = json.load(original)
  # current lowest year value
  lowest = 2024
  # loop to check each book and compare with current lowest
  for book in books:
    # conditional to compare books' years
    if book["year"] <= lowest:
      # new lowest recorded
      lowest = book["year"]
      # oldest book assigned
      oldest = book
  # display result
  print(f"The oldest book is:\n" + format(json.dumps(oldest, indent=4)).replace(',\n    price', '\n    price'))

# function to find newest book
def find_newest():
  # JSON object loaded
  with open("books.json", "r") as original:
    books = json.load(original)
  # current highest year value
  highest = 0
  # loop to check each book and compare with current highest
  for book in books:
    # conditional to compare books' years
    if book["year"] >= highest:
      # new highest recorded
      highest = book["year"]
      # newest book assigned
      newest = book
  # display result
  print("The newest book is:\n" + format(json.dumps(newest, indent=4)).replace(',\n    price', '\n    price'))

# function to export titles to CSV
def export_titles():
  # JSON object loaded
  with open("books.json", "r") as original:
    books = json.load(original)
  # new object to hold titles of books in list
  data = []
  # loop to go through list and add each title
  for book in books:
    # title appended to list
    data.append(book["title"])
  # CSV file opened to write
  with open("titles.csv", "w") as titles:
    writer = csv.writer(titles)
    # top row for header
    writer.writerow(["Title"])
    # loop to write each book title as a line
    writer.writerows([line] for line in data)
  # display message
  print("The file \"titles.csv\" has been written.")

# function to export years to CSV
def export_years():
  # JSON object loaded
  with open("books.json", "r") as original:
    books = json.load(original)
  # new object to hold years of books in list
  data = array.array('I')
  # loop to go through list and add each title
  for book in books:
    # year appended to list
    data.append(book["year"])
  # CSV file opened to write
  with open("years.csv", "w") as years:
    writer = csv.writer(years)
    # top row for header
    writer.writerow(["Year"])
    # loop to write each book year as a line
    writer.writerows([line] for line in data)
  # display message
  print("The file \"years.csv\" has been written.")

# function to count books by author
def count():
  # JSON object loaded
  with open("books.json", "r") as original:
    books = json.load(original)
  # starting total set at 0
  total = 0
  # starting blank search term used to allow for exception handling
  name = ""
  # input for the name of the author to be counted
  while name == "":
    try:
      name = input("Enter the name of the author to count:\n")
    except KeyError:
      name = input("Enter the name of the author to count:\n")
  # loop to check the author of each book
  for book in books:
    # conditional to see whether entered name and current book's author match
    if book["author"] == name:
      # total incremented
      total += 1
  # display total
  print(f"{name} has {total} book(s) in the collection.")

# variable starting at zero
choice = 0
# while loop to check input for correct numbers
while choice <= 0 or choice >= 9:
  try:
    choice = int(input(msg))
  except KeyError:
    choice = int(input(msg))
# conditions to decide which component of the application will be launched based on what choice (input) equals
  if choice == 1:
    add_book()
  elif choice == 2:
    search()
  elif choice == 3:
    sort()
  elif choice == 4:
    find_oldest()
  elif choice == 5:
    find_newest()
  elif choice == 6:
    export_titles()
  elif choice == 7:
    export_years()
  elif choice == 8:
    count()
  choice = 0