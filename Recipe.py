from dataclasses import dataclass
from typing import List


@dataclass
class Recipe:
    recipeName: str = ""
    quantity: float = 0.0
    unitName: str = ""

    # Getters
    def getRecipeName(self) -> str:
        return self.recipeName

    def getQuantity(self) -> float:
        return self.quantity

    def getUnitName(self) -> str:
        return self.unitName

    # Setters
    def setRecipeName(self, recipeName: str):
        self.recipeName = recipeName

    def setQuantity(self, quantity: float):
        self.quantity = quantity

    def setUnitName(self, unitName: str):
        self.unitName = unitName

    def display(self):
        print(f"   - {self.recipeName} : {self.quantity} {self.unitName}")


class FoodRecipe:
    def __init__(self, styleName: str):
        self.styleName = styleName    # เช่น "คั่วพริกเกลือ", "กะเพราแห้ง"
        self.ingredients: List[Recipe] = []         # เก็บรายการ Object ของคลาส Recipe (วัตถุดิบต่างๆ)

    def addIngredient(self, ing: Recipe):
        self.ingredients.append(ing)

    def displayRecipe(self):
        print(f"=== สูตรสไตล์: {self.styleName} ===")
        for ing in self.ingredients:
            ing.display()