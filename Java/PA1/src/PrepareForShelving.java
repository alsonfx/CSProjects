// Program Name: PrepareForShelving.java
// Author:  Albert Alvarez
// Date:  September 3, 2020
// Purpose: Java class that reads in a file of books and print outs
// the books in a sorted order. We assume that the input file will always
// be in correct order.

// Import needed packages
import java.io.*;
import java.util.*;

public class PrepareForShelving {

   public static void main(String[] args) {
   
      // Get input file books.dat
      // read each line on input file and do following:
         // 1. create a book object from 3 lines
         // 2. determine sorted location for new book
         // 3. insert new book into designated storage location
         // 4. do this until 50 books have been read or end of file
         // 5. print out sorted list of books
      
      // declare and instatiate variables
      Book[] bookList = new Book[50];
      int bookCount = 0;
      
      // Try statement to catch input/output error with files
      try {
      
         // declare and instantiate file and scanner
         File books = new File("books.dat");
         Scanner myReader = new Scanner(books);
         
         // While loop that reads lines from file and after reading in
         // three lines, creates a new book and sorts it into array.
         while (myReader.hasNextLine() && bookCount < 50 ) {
            
            // Creates a new book from three lines of input file
            String title = myReader.nextLine();
            int year = Integer.parseInt(myReader.nextLine());
            String callNumber = myReader.nextLine();
            Book newBook = new Book(title, year, callNumber);
            
            // sorted position is reset
            int sorted_position = -1;
            
            // if statement that will add the book to the start of the
            // list if the bookCount is zero
            if (bookCount == 0) {
               bookList[bookCount] = newBook;
               bookCount++;
            } else {
               // if bookCount is greater than zero, we loop through
               // our list to find the correct location for the new book
               // by comparing it to each book in the list until we either
               // a) reach the end of the booklist OR
               // b) find the sorted location
               for (int i = 0; i < bookCount; i++ ) {
                  if (newBook.compareTo(bookList[i]) < 0) {
                     sorted_position = i;
                     break;
                  }
               }
               
               // If case (a) from our for loop above, we insert the book
               // at the end of the bookList and increase our book count
               if (sorted_position < 0) {
                  bookList[bookCount] = newBook;
                  bookCount++;
                  
               // if case (b) from our for loop above, we shift all books
               // in the list to the right to make room for our new book
               // and then insert our new book into its designated sorted
               // position and finally increase our book count
               } else {
               
                  // This for loop shifts the books to a new location in
                  // our array
                  for (int i = bookCount; i > sorted_position; i-- ) {
                     bookList[i] = bookList[i-1];
                  } // end for loop
                  
                  // This places the new book into the correct locations
                  // and increases the book count
                  bookList[sorted_position] = newBook;
                  bookCount++;
                  
               } // end if statement
               
            } // end if statement
            
         } // end while loop
         
         // close Scanner to prevent memory loss
         myReader.close();
         
      } // end try
      
      // catch any errors with reading file or reading lines
      // and print a helpful error message.
      catch (FileNotFoundException e) {
         System.out.println("Error, please fix ASAP or else!");
      } // end catch
      
      // Print out the sorted list of books
      for(int i = 0; i < bookCount; i++ ) {
         System.out.println( (i + 1 ) + ". " + bookList[i].toString());
      } // end for loop
      
   } // end main
   
} // end PrepareForShelving