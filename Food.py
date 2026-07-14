from Recipe import Recipe
from typing import List


class Food:
    def __init__(self):
        self.nameTh: str = ""
        self.category: str = ""
        self.recipeList: List[Recipe] = []   # composition: Food 1 --- 1..* Recipe

    def init(self, name: str, category: str):
        self.nameTh = name
        self.category = category

    def addRecipe(self, recipe: Recipe):
        self.recipeList.append(recipe)

    def display(self):
        print("==============================")
        print(f"Food Name : {self.nameTh}")
        print(f"Category  : {self.category}")
        print("Ingredients (Recipe) :")

        if not self.recipeList:
            print("   (no recipe added yet)")
        else:
            for r in self.recipeList:
                r.display()
        print("==============================")

