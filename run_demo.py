import sys

# Ensure console uses UTF-8 for correct Thai output
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

from Recipe import Recipe, FoodRecipe
from Food import Food

if __name__ == '__main__':
    f = Food()
    f.init("Pad Thai", "Noodles")
    f.addRecipe(Recipe("Rice Noodles", 200, "g"))
    f.addRecipe(Recipe("Tamarind Paste", 50, "g"))
    f.display()

    fr = FoodRecipe("ผัดแบบแห้ง")
    fr.addIngredient(Recipe("พริก", 10, "g"))
    fr.addIngredient(Recipe("กระเทียม", 5, "g"))
    fr.displayRecipe()
