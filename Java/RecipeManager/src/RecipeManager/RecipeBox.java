package RecipeManager;

import java.util.ArrayList;

/**
 * Java Class: Object RecipeBox
 * Variables:   ArrayList<Recipe> listOfRecipes
 * Purpose: The purpose of this class is to store a collection
 *          of recipes.
 *
 */
public class RecipeBox {
    ArrayList<Recipe> listOfRecipes = new ArrayList<>();

    // Mutator and Accessor for RecipeBox
    public ArrayList<Recipe> getListOfRecipes() {
        return listOfRecipes;
    }
    public void setListOfRecipes(ArrayList<Recipe> recipes) {
        listOfRecipes = recipes;
    }

    // Default Constructor
    public RecipeBox(){
        ArrayList<Recipe> listOfRecipes = new ArrayList<>();
    }

    // Constructor that sets creates RecipeBox with recipes
    public RecipeBox(ArrayList<Recipe> recipes) {
        listOfRecipes = recipes;
    }

    /**
     * Method printAllRecipeDetails will take a parameter and search the
     * RecipeBox for a correlating recipe. If a recipe exists with with the
     * name being searched, this function will print all the details of that
     * Recipe.
     * @param  findMe Name of recipe being searched for.
     */
    public void printAllRecipeDetails(String findMe) {
        for (Recipe recipe: listOfRecipes) {
            if (recipe.getRecipeName().equals(findMe)) {
                recipe.printRecipe();
            }
        }
    }

    /**
     * Method printAllRecipeNames will print out all the names of each
     * Recipe within a RecipeBox.
     */
    public void printAllRecipeNames() {
        System.out.println("Here are the recipes in our Recipe Box: ");
        int num = 1;
        for (Recipe recipe: listOfRecipes) {
            System.out.println(num + ". " + recipe.getRecipeName());
            num++;
        }
        System.out.println();
    }

    /**
     * Method addNewRecipe will add a new object of type Recipe to the
     * RecipeBox.
     */
    public void addNewRecipe() {
        try {
            listOfRecipes.add(Recipe.addNewRecipe());
            System.out.println("Thank you for adding that recipe!!");
        } catch (Exception e) {
            System.out.println("Error adding recipe to box!!");
        }
    }
}

