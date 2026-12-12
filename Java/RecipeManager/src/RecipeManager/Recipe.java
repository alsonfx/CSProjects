package RecipeManager;

import java.util.Scanner;
import java.util.ArrayList;

/**
 * Java Class: Object Recipe
 * Variables:   String recipeName
 *              int servings
 *              ArrayList<Ingredient> recipeIngredients
 *              int totalRecipeCalories
 * Purpose: The purpose of this class is to represent an object
 * of type recipe. Recipe type objects will be able to be
 * added to a Recipe Manger.
 **/

public class Recipe {
    private String recipeName;
    private int servings;
    private ArrayList<Ingredient> recipeIngredients;
    private int totalRecipeCalories;

    /**
     * Add mutators and accessors for the class variable.
     */
    public void setRecipeName(String recipeName) {
        this.recipeName = recipeName;
    }
    public void setServings(int servings) {
        this.servings = servings;
    }
    public void setRecipeIngredients(ArrayList<Ingredient> recipeIngredients) {
        this.recipeIngredients = recipeIngredients;
    }
    public void setTotalRecipeCalories(int totalRecipeCalories) {
        this.totalRecipeCalories = totalRecipeCalories;
    }

    public String getRecipeName() {
        return recipeName;
    }
    public int getServings() {
        return servings;
    }
    public double getTotalRecipeCalories() {
        return totalRecipeCalories;
    }
    public ArrayList<Ingredient> getRecipeIngredients() {
        return recipeIngredients;
    }

    // Default Constructor for Recipe class.
    public Recipe() {
        recipeName = "";
        servings = 0;
        recipeIngredients =  new ArrayList<>();
        totalRecipeCalories = 0;

    }

    // Constructor for recipe class that sets all variables.
    public Recipe(String recipeName, int servings, ArrayList<Ingredient> recipeIngredients,
                  int totalRecipeCalories) {
        this.recipeName = recipeName;
        this.servings = servings;
        this.recipeIngredients = recipeIngredients;
        this.totalRecipeCalories = totalRecipeCalories;
    }

    /**
     * Method to print out the details of a Recipe in the following format:
     *      Print the following recipe information:
     *          Recipe: <<recipeName>>
     *          Serves: <<servings>>
     *          Ingredients:
     *          <<Amount1>> <<measurement1>> of <<Ingredient1>>
     *          <<Amount2>> <<measurement2>> of <<Ingredient2>>
     *          ...
     *          <<Last Amount>> <<Last measurement>> of <<Last Ingredient>>
     *
     *          Each serving has <<singleServingCalories>> Calories.
     *
     */
    public void printRecipe() {
        System.out.println("Recipe: " + recipeName);
        System.out.println("Serves: " + servings);
        System.out.println("Ingredients:");
        for (Ingredient item : recipeIngredients) {
            item.printIngredient();
        }
        System.out.println();
        System.out.println("Each serving has " + (totalRecipeCalories / servings) + " Calories.");
        System.out.println();
    }

    /**
     * Method to create a new recipe from user input.
     */
    public static Recipe addNewRecipe() {
        // Variables that will be used to add new recipe.
        String recipeName = "";
        int servings = 0;
        int totalRecipeCalories = 0;
        ArrayList<Ingredient> recipeIngredients = new ArrayList<>();

        // Temporary variables.
        boolean addMoreIngredients = true;
        String reply = "add";
        Scanner scan = new Scanner(System.in);

        // Collects user input for recipe name and servings
        try {
            System.out.println("Please enter the recipe name: ");
            recipeName = scan.nextLine();
            System.out.println("Please enter the number of servings: ");
            servings = Integer.parseInt(scan.nextLine());
        } catch (Exception e) {
            System.out.println("You entered incorrect data! Exiting program");
        }



        do {
            // This ensures that at least one ingredient is added per recipe.
            if (!recipeIngredients.isEmpty()) {
                System.out.println("Type 'add' to add another ingredient or" +
                        " type 'done' if you have finished adding ingredients.");
                reply = scan.nextLine();
            }
            if (reply.equalsIgnoreCase("done")) {
                addMoreIngredients = false;
            } else {
                // Collects user input for new Ingredient and adds ingredient
                // to list of recipe ingredients.
                Ingredient newIngredient = Ingredient.createNewIngredient();
                recipeIngredients.add(newIngredient);

                // Add the total Calories from this ingredient to the totalRecipeCalories.
                totalRecipeCalories += newIngredient.getTotalCalories();
            }
        } while (addMoreIngredients);

        return new Recipe(recipeName, servings, recipeIngredients,
                totalRecipeCalories);
    }


    /**
     * Method that adjusts a single recipe serving size along with
     * ingredient amounts and total calories and prints out the
     * adjusted amounts for a given recipe.
     */
    public void printAdjustedRecipe() {

        // Get user input for new serving size for Recipe.
        Scanner scan = new Scanner(System.in);
        System.out.println("Please enter the amount of servings you'd like to adjust the recipe for.");
        System.out.println("(Must be greater than 0)");
        int adjServings = Integer.parseInt(scan.nextLine());

        // Calculate adjustment ratio.
        double adjustment = (double) adjServings / getServings();

        // Create a new Recipe that will have the adjusted servings and amounts.
        Recipe adjRecipe = new Recipe();
        adjRecipe.setRecipeName(recipeName + " for " + adjServings);
        adjRecipe.setServings(adjServings);
        adjRecipe.setTotalRecipeCalories(0);

        // Create ingredients for the new recipe with amounts adjusted and calculate total calories for Recipe.
        ArrayList<Ingredient> adjIngredients = new ArrayList<>();
        for (Ingredient ingredient: getRecipeIngredients()) {
            Ingredient newIngredient = new Ingredient();
            newIngredient.setNameOfIngredient(ingredient.getNameOfIngredient());
            newIngredient.setIngredientAmount(ingredient.getIngredientAmount() * adjustment);
            newIngredient.setUnitMeasurement(ingredient.getUnitMeasurement());
            newIngredient.setNumberCaloriesPerUnit(ingredient.getNumberCaloriesPerUnit());
            newIngredient.setTotalCalories();
            adjIngredients.add(newIngredient);
            adjRecipe.setTotalRecipeCalories((int) (adjRecipe.getTotalRecipeCalories() + newIngredient.getTotalCalories()));
        }

        // Add ingredients to adjusted Recipe
        adjRecipe.setRecipeIngredients(adjIngredients);

        // Print out adjusted Recipe.
        adjRecipe.printRecipe();
    }
}
