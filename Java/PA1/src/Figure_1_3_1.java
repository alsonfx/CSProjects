// Converted to Java by Esther Steiner
//
// Note:  Although this Java program follows the pseudocode given in the textbook, 
//        the method the textbook uses is not particularly efficient. 

public class Figure_1_3_1 {

   public static void displayTopFiveSalesPersons(SalesPerson allSalesPersons[]) {

      // the allSalesPersons array is not in order
      // 
   
      // The topSales array is where we will store the sales people with the highest sales.
      // It will have 5 elements of type SalesPerson.
      // (SalesPerson objects have private instance variables for name and salesTotal.)
      //
      // Each time a SalesPerson object is added to the topSales array, the array
      // will be sorted from highest total sales to lowest total sales by 
      // calling the SortDescending method.
   
   
      // Create topSales array with 5 elements 
      SalesPerson topSales[] = new SalesPerson[5];
   
      // Instantiate all array elements with empty string for name and -1 for salesTotal
      for (int i = 0; i < topSales.length; ++i) {
         topSales[i] = new SalesPerson( "", -1 );
      }

      for (SalesPerson salesPerson : allSalesPersons) {
         // If salesPerson's total sales is greater than the last
         // topSales element, salesPerson is one of the top five so far
         if (salesPerson.getSalesTotal() > topSales[topSales.length - 1].getSalesTotal()) {

            // Assign the last element in topSales with the current salesperson
            topSales[topSales.length - 1].setName( salesPerson.getName() ); 
            topSales[topSales.length - 1].setSalesTotal( salesPerson.getSalesTotal() ); 

            // Sort topSales in descending order
            sortDescending(topSales);
         } // end if
      } 

      // Display the top five salespersons
      System.out.println("The top five sales people (from highest to lowest) are:\n");
      for (int i = 0; i < topSales.length; i++) {
         System.out.println((i + 1) + ". " + topSales[i]);
      }
   } // end displayTopFiveSalesPersons

   public static void sortDescending (SalesPerson array[] ) {
       SalesPerson temp;
       // bubble sort with the comparison changed to <
       for (int i = 0; i < array.length - 1; i++)      
          // Last i elements are already in place  
          for (int j = 0; j < array.length - i - 1; j++)  
             if (array[j].compareTo(array[j+1]) < 0) {
                 temp = array[j];
                 array[j] = array[j + 1];
                 array[j + 1] = temp;
             } // end if
   } // end SortDescending 
   
   public static void main ( String args[] ) {
   
      SalesPerson sellers[ ] = { new SalesPerson( "Sam Jones", 1567.43f ),
                                 new SalesPerson( "Terry Matthews", 9282.00f ),
                                 new SalesPerson( "Bob Colins", 5232.00f ),
                                 new SalesPerson( "Alice Chalmers", 1691.00f ),
                                 new SalesPerson( "Martha Grimes", 4288.00f ),
                                 new SalesPerson( "Bill Thomas", 7219.00f ),
                                 new SalesPerson( "Yvette Paradis", 7314.00f ),
                                 new SalesPerson( "Julian Brandt", 7146.00f ),
                                 new SalesPerson( "Thomas Partey", 6238.00f ) };
                                 
      displayTopFiveSalesPersons( sellers );
   } // end main
} // end class