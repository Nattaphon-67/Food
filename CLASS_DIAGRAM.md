# Class Diagram

```mermaid
classDiagram
    class Food {
        - nameTh: string
        - category: string
        - recipeList: Recipe[]
        + init(name, category)
        + display()
        + addRecipe(recipe)
    }
    class Recipe {
        - recipeName: string
        - quantity: float
        - unitName: string
        + __init__(recipeName: str, quantity: float, unitName: str)
        + getRecipeName()
        + getQuantity()
        + getUnitName()
        + setRecipeName()
        + setQuantity()
        + setUnitName()
        + display()
    }
    Food "1" o-- "*" Recipe : contains

    class FoodRecipe {
        - styleName: string
        - ingredients: Recipe[]
        + __init__(styleName: str)
        + addIngredient(ing)
        + displayRecipe()
    }
```
