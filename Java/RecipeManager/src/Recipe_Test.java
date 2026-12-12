import RecipeManager.*;
import java.util.ArrayList;


/**
 * This a test class to test the methods, accessors, and mutators o the Recipe
 * and ingredient classes.
 */


public class Recipe_Test {
    public static void main(String[] args) {

        // Create first recipe object using default constructor
        Recipe myFirstRecipe = new Recipe();

        // Create two lists of recipe ingredients for each recipe
        ArrayList<Ingredient> recipeIngredients = new ArrayList<>();
        ArrayList<Ingredient> recipeIngredientsTwo = new ArrayList<>();

        // Create second recipe using constructor with parameters
        Recipe mySecondRecipe = new Recipe("Pizza", 2, recipeIngredientsTwo, 300);

        // Set variables for ingredient of first recipe and add it to first
        // recipe ingredient list.
        String ingredientName = "Noodles";
        Ingredient tempIngredient = new Ingredient().addNewIngredient(ingredientName);
        tempIngredient.setIngredientAmount(2);
        tempIngredient.setUnitMeasurement("cans");
        tempIngredient.setNumberCaloriesPerUnit(100);
        tempIngredient.setTotalCalories();
        recipeIngredients.add(tempIngredient);


        // Set variables for ingredient of second recipe and add it to second
        // recipe ingredient list.
        String ingredientNameTwo = "Anchovies";
        Ingredient tempIngredientTwo = new Ingredient().addNewIngredient(ingredientNameTwo);
        tempIngredientTwo.setIngredientAmount(2);
        tempIngredientTwo.setUnitMeasurement("cans");
        tempIngredientTwo.setNumberCaloriesPerUnit(100);
        tempIngredientTwo.setTotalCalories();
        recipeIngredientsTwo.add(tempIngredientTwo);

        // Use mutators to set variables for first recipe
        myFirstRecipe.setRecipeName("Ramen");
        myFirstRecipe.setServings(2);
        myFirstRecipe.setRecipeIngredients(recipeIngredients);
        myFirstRecipe.setTotalRecipeCalories(200);

        // Print details of both recipes
        myFirstRecipe.printRecipe();
        mySecondRecipe.printRecipe();

        // Test adding a recipe whose data is all inputted by user
        try {
            Recipe newRecipe = Recipe.addNewRecipe();
            newRecipe.printRecipe();
        } catch (Exception e) {
            System.out.println("You entered incorrect data!!");
        }
    }
}
