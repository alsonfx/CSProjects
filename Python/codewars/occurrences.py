# 1. get user input for string to search for
# findMe = "like this"  # This line for testing
findMe = input("Enter the string you want to search for: ")

# 2. Get user input for filename to be searched for string
filename = input("Enter the filename to be searched: ")
# myFile = open('findMeText.txt', 'r')  # This line for testing
myFile = open(filename, 'r')

# 3. Convert input from file into a single string
#    being sure to strip all tabs, excess spaces,
#    and newlines.
searchString = ""
for line in myFile:
    searchString += line
myFile.close()
searchString = ' '.join(searchString.split())

# 4. Count the number of occurrences of string in input file
count = searchString.count(findMe)


# 5. Print out results of search
print("There are " + str(count) + " occurrences of the " + findMe + " in the " + filename)
