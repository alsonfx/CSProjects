import RecipeManager.*;
import java.util.Scanner;

/**
 * Java Class: RecipeManager
 * Variables:   None
 * Purpose: The purpose of this class is to act as a manager for
 * recipes stored inside an object of type RecipeBox. This class
 * has a main method and will utilize the RecipeManager package
 * to allows users to create and manage a recipe collection.
 *
 */
public class RecipeManager {

    // Method to print the menu choices for the user.
    public static void printMenu() {
        System.out.println("""
                -----------------------------
                Menu
                -----------------------------
                1. Add Recipe
                2. Print All Recipe Details
                3. Print All Recipe Names
                4. Adjust a Recipe
                5. Exit
                -----------------------------
                Please select a menu item:
                """);
    }

    public static void main(String[] args) {
        // Create a Recipe Box
        RecipeBox myRecipesBox = new RecipeBox();

        // Create scanner to take user input
        Scanner scanner = new Scanner(System.in);

        // Print the menu for the user
        RecipeManager.printMenu();

        // Run the Menu until the user exits or an error occurs.
        while (scanner.hasNextInt() || scanner.hasNextLine()) {
            int input = Integer.parseInt(scanner.nextLine());

            if (input == 1) {
                myRecipesBox.addNewRecipe();
            } else if (input == 2) {
                System.out.println("Which recipe?\n");
                String selectedRecipeName = scanner.nextLine();
                myRecipesBox.printAllRecipeDetails(selectedRecipeName);
            } else if (input == 3) {
                myRecipesBox.printAllRecipeNames();
            }else if (input == 4) {
                System.out.println("Which recipe do you want adjusted?");
                String selectedRecipeName = scanner.nextLine();
                for (Recipe recipe: myRecipesBox.getListOfRecipes()) {
                    if (recipe.getRecipeName().equalsIgnoreCase(selectedRecipeName)) {
                        recipe.printAdjustedRecipe();
                    }
                }
            } else if (input == 5 ) {
                break;
            } else {
                RecipeManager.printMenu();
            }
            RecipeManager.printMenu();
        }
    }
}