// This class was created by Esther Steiner
// using the ideas presented in figure 1.3.1 of the textbook.
//
public class SalesPerson implements Comparable<SalesPerson> {
    // instance variables
    private String name;
    private float salesTotal;
    // constructor
    public SalesPerson( String n, float s ) {
        name = n;      salesTotal = s;
    }
    // accessors
    public String getName( ) {
        return name;
    }
    public float getSalesTotal( ) {
        return salesTotal;
    }
    // mutators
    public void setName( String n ) {
        name = n;
    }   public void setSalesTotal( float s ) {
        salesTotal = s;
    }
    // toString - makes it easier to print the data from an object
    public String toString( ) {
        return String.format("%-25s $ %,10.2f", name, salesTotal);
    }
    // compareTo - allows us to compare one object with another
    //
    // For SalesPerson objects, we compare using the salesTotal.

    public int compareTo( SalesPerson other ) {
        if (salesTotal < other.salesTotal)
            return -1;
        if (salesTotal > other.salesTotal)
            return 1;
        return 0;
    }
} // end class
