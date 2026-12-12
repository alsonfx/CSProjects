import java.util.Scanner;

/**
 *
 * Final Project
 *
 *For your Final Project:
 *
 * 1. Create a new java class named Ingredient
 *
 * 2. Adapt the code from this SteppingStone to include the following changes:
 *
 *   a. Rename the variable, numberCups, to represent the more general
 *      ingredientAmount;
 *
 *   b. Add a new text variable, unitMeasurement to store unit of measurement
 *      for the ingredient amount (e.g. cups, oz., etc.);
 *
 *   c. Prompt the user to input the measurement unit;
 *
 **/

public class Ingredient {
    String nameOfIngredient = "";
    double ingredientAmount = 0.0;
    int number = 0;
    double totalCalories = 0.0;

    Scanner scnr = new Scanner(System.in);

       System.out.println("Please enter the name of the ingredient: ");
    nameOfIngredient = scnr.next();

       System.out.println("Please enter the number of cups of "
               + nameOfIngredient + " we'll need: ");
    numberCups = scnr.nextFloat();

       System.out.println("Please enter the name of calories per cup: ");
    numberCaloriesPerCup = scnr.nextInt();

    /**
     * Write an expression that multiplies the number of cups
     * by the Calories per cup.
     * Assign this value to totalCalories
     */
    totalCalories = numberCups * numberCaloriesPerCup;

       System.out.println(nameOfIngredient + " uses " + numberCups
       + " cups and has " + totalCalories + " calories.");
}
