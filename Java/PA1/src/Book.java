// Program Name: Book.java
// Author:  Albert Alvarez
// Date:  September 3, 2020
// Purpose: Java class that creates an object type Book

// Import needed packages
import java.io.*;

public class Book implements Comparable<Book> {
   
   // Instance variables
   private String title;
   private int year;
   private String callNumber;
   
   // Constructors
   public Book() {
      this.title = "";
      this.year = 0;
      this.callNumber = "";
   } // end constructor
      
   public Book (String title, int year, String callNum) {
      this.title = title;
      this.year = year;
      this.callNumber = callNum;
   } // end constructor
   
   // Mutators
   public void setTitle(String newTitle) {
      this.title = newTitle;
   } // end mutator
   
      public void setYear(int newYear) {
      this.year = newYear;
   } // end mutator
   
      public void setCallNumber(String newCallNum) {
      this.callNumber = newCallNum;
   } // end mutator
   
   // Accessors
   public String getTitle() {
      return this.title;
   } // end accessor
   
      public int getYear() {
      return this.year;
   } // end accessor
   
      public String getCallNumber() {
      return this.callNumber;
   } // end accessor
   
   // Functions/Methods
   public String toString() {
      // Code that creates a string verion of the book object to make
      // print easy. Should callNumber, title, and year in that order in
      // a one line format
      
      return "" + this.callNumber + " - " + this.title + " " + this.year;
      
   } // end function toString
   
   public int compareTo(Book comp_Book) {      
      // compares the call numbers
      // return 1 If the calling object's call number is greater than the parameter object's call number
      // return 0 If both books have the same call number.
      // return -1 If the callingobject's call number is less than the parameter object's call number.
      
      if (this.getCallNumber().compareTo(comp_Book.getCallNumber()) > 0) {
         return 1;
      } else if (this.getCallNumber().compareTo(comp_Book.getCallNumber()) < 0) {
         return -1;
      } else {
         return 0;
      } // end if
      
   } // end function compareTo
         
} // End Book Object


