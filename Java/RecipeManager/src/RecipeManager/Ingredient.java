package RecipeManager;

import java.util.Scanner;

/**
 * Java Class: Object Ingredient
 * Variables:   String nameOfIngredient
 *              double ingredientAmount
 *              String unitMeasurement
 *              int caloriesPerUnit
 *              double totalCalories
 * Purpose: The purpose of this class is to represent an object
 * of type ingredient. Ingredient type objects will be able to be
 * added to a recipe.
 *
 **/

public class Ingredient {
    // Define the variables of the ingredient object.
    private String nameOfIngredient;
    private double ingredientAmount;
    private String unitMeasurement;
    private int caloriesPerUnit;
    private double totalCalories;

    /**
     * The default constructor for a new ingredient will create a new
     * object of class Ingredient with no values for all variables.
     */
    public Ingredient() {
        nameOfIngredient = "";
        ingredientAmount = 0.0;
        unitMeasurement = "";
        caloriesPerUnit = 0;
        totalCalories = 0.0;
    }

    /**
     * A constructor for a new ingredient that will create a new
     * object of class Ingredient with only the name of the ingredient set.
     */
    public Ingredient(String ingredientName) {
        nameOfIngredient = ingredientName;
        ingredientAmount = 0.0;
        unitMeasurement = "";
        caloriesPerUnit = 0;
        totalCalories = 0.0;
    }

    /**
     * Constructor that creates a new Ingredient with all values
     * filled for the item.
     */
    public Ingredient(String ingredientName, String units, double amount,
                      int numberCaloriesPerUnit) {
        nameOfIngredient = ingredientName;
        ingredientAmount = amount;
        unitMeasurement = units;
        caloriesPerUnit = numberCaloriesPerUnit;
        totalCalories = ingredientAmount * caloriesPerUnit;
    }

    /**
     * The accessors for each variable within an object of type Ingredient.
     */
    public String getNameOfIngredient() {
        return nameOfIngredient;
    }
    public double getIngredientAmount() {
        return ingredientAmount;
    }
    public String getUnitMeasurement() {
        return unitMeasurement;
    }
    public int getNumberCaloriesPerUnit() {
        return caloriesPerUnit;
    }
    public double getTotalCalories() {
        return totalCalories;
    }

    /**
     * The mutators for each variable within an object of type Ingredient.
     */
    public void setNameOfIngredient(String ingredientName) {
        nameOfIngredient = ingredientName;
    }
    public void setIngredientAmount(double Amount) {
        ingredientAmount = Amount;
    }
    public void setUnitMeasurement(String measurement) {
        unitMeasurement = measurement;
    }
    public void setNumberCaloriesPerUnit(int unitCalories) {
        caloriesPerUnit = unitCalories;
    }
    public void setTotalCalories() {
        totalCalories = ingredientAmount * caloriesPerUnit;
    }

    /**
     * Method that creates a new ingredient with a specific name.
     * @param   nameOfIngredient  name of new ingredient
     * @return  newly created ingredient
     */
    public Ingredient addNewIngredient(String nameOfIngredient) {
        return new Ingredient(nameOfIngredient);
    }

    /**
     * A method that prints out the ingredient name along with its
     * respective values.
     */
    public void printIngredient() {
        System.out.println(getIngredientAmount() + " " +
                getUnitMeasurement() + " of " + getNameOfIngredient() +
                " (" + getNumberCaloriesPerUnit() + " calories per " + getUnitMeasurement() + ")");
    }

    /**
     * Method createNewIngredient will take user input, create an object
     * of type ingredient and return that object.
     * @return Ingredient
     */
    public static Ingredient createNewIngredient() {
        // Create a scanner to collect user input.
        Scanner scan = new Scanner(System.in);

        // Temporary variables to be used to create object to be returned.
        String name = "";
        String measurement = "";
        double amount = 0.0;
        int calories = 0;

        // Try/Catch block will ensure correct data is entered.
        try {
            // Collect user input for ingredient
            System.out.println("Enter the name of the ingredient: ");
            name = scan.nextLine();
            System.out.println("Enter the unit of measurement: ");
            measurement = scan.nextLine();
            System.out.println("Enter the amount of " + measurement + " needed: ");
            amount = Double.parseDouble(scan.nextLine());
            System.out.println("Enter the amount of calories per " + measurement + ": ");
            calories = Integer.parseInt(scan.nextLine());
        } catch (Exception e) {
            System.out.println("You entered incorrect input, please try again!!");
        }
        return new Ingredient(name, measurement, amount, calories);
    }
}
