// Program Name: Book.java
// Author:  Albert Alvarez
// Date:  September 3, 2020
// Purpose: Java program that tests Book type constructors, mutators, accessors,
// and functions/methods.

import java.io.*;

//   Test Class for Class Book
public class BookTest {

   public static void main(String[] args) {
   
      // Create two books and display them.
      Book book1 = new Book( "Java in easy steps", 2019, "005.133 Mcg" );
      Book book2 = new Book( "Beginning Python: from novice to professional", 2017, "005.133 Het" );
      System.out.println("Book 1: " + book1);
      System.out.println("Book 2: " + book2);

      // add tests for accessors
      System.out.println("Testing accessors by printing each variable from book 1 and book 2.");
      System.out.println("Book 1 title is: " + book1.getTitle());
      System.out.println("Book 1 year is: " + book1.getYear());
      System.out.println("Book 1 callNumber is: " + book1.getCallNumber());
      System.out.println("Book 2 title is: " + book2.getTitle());
      System.out.println("Book 2 year is: " + book2.getYear());
      System.out.println("Book 2 callNumber is: " + book2.getCallNumber());
      
      // add test for mutators
      System.out.println("We will test mutators by making book 1 match book 2");
      System.out.println("Book 1 before: " + book1.toString());
      book1.setTitle(book2.getTitle());
      book1.setYear(book2.getYear());
      book1.setCallNumber(book2.getCallNumber());
      System.out.println("Book 1 after: " + book1.toString());
      
      // Resets book 1 to original value
      book1 = new Book( "Java in easy steps", 2019, "005.133 Mcg" );
      
      // test the compareTo method
      int compareValue = book1.compareTo( book2 );
      if ( compareValue < 0 )
         System.out.println( book1.getCallNumber( ) + " comes before "+ book2.getCallNumber( ) );
      if ( compareValue > 0 )
         System.out.println( book2.getCallNumber( ) + " comes before "+ book1.getCallNumber( ) );
      if ( compareValue == 0 )
         System.out.println( "Both books have the same call number." );
   
   } //end main
   
} //end BookTest