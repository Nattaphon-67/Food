import pytest
from Recipe import Recipe, FoodRecipe
from Food import Food


def test_recipe_dataclass_and_methods():
    r = Recipe("Salt", 5, "g")
    assert r.getRecipeName() == "Salt"
    assert r.getQuantity() == 5
    assert r.getUnitName() == "g"
    r.setRecipeName("Sugar")
    r.setQuantity(10)
    r.setUnitName("g")
    assert r.getRecipeName() == "Sugar"
    assert r.getQuantity() == 10


def test_food_add_and_display():
    f = Food()
    f.init("Test Food", "TestCat")
    assert f.nameTh == "Test Food"
    assert f.category == "TestCat"
    f.addRecipe(Recipe("Item1", 1, "pc"))
    assert len(f.recipeList) == 1


def test_foodrecipe_collection():
    fr = FoodRecipe("Style")
    fr.addIngredient(Recipe("A", 1, "g"))
    fr.addIngredient(Recipe("B", 2, "g"))
    assert len(fr.ingredients) == 2
