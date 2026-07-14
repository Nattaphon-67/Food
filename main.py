import sys
import argparse

# Ensure UTF-8 stdout for Windows consoles
try:
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

from Recipe import Recipe, FoodRecipe
from Food import Food


FOODS: list[Food] = []
STYLES: list[FoodRecipe] = []


def demo():
    f = Food()
    f.init("Pad Thai", "Noodles")
    f.addRecipe(Recipe("Rice Noodles", 200, "g"))
    f.addRecipe(Recipe("Tamarind Paste", 50, "g"))
    f.display()

    fr = FoodRecipe("ผัดแบบแห้ง")
    fr.addIngredient(Recipe("พริก", 10, "g"))
    fr.addIngredient(Recipe("กระเทียม", 5, "g"))
    fr.displayRecipe()


def run_tests():
    # Lightweight fallback test runner (no pytest required)
    r = Recipe("Salt", 5, "g")
    assert r.getRecipeName() == "Salt"
    r.setRecipeName("Sugar")
    r.setQuantity(10)
    assert r.getRecipeName() == "Sugar"

    f = Food()
    f.init("Test Food", "TestCat")
    assert f.nameTh == "Test Food"
    f.addRecipe(Recipe("Item1", 1, "pc"))

    fr = FoodRecipe("Style")
    fr.addIngredient(Recipe("A", 1, "g"))
    fr.addIngredient(Recipe("B", 2, "g"))

    print("All tests passed")


def input_float(prompt: str) -> float:
    v = input(prompt).strip()
    try:
        return float(v)
    except Exception:
        return 0.0


def menu_print():
    print("Main Menu")
    print("1) Demo")
    print("2) Test")
    print("3) Manage Foods")
    print("4) Manage FoodRecipe Styles")
    print("5) Interactive Entry")
    print("0) Exit")


def manage_foods():
    while True:
        print("\n-- Foods Menu --")
        print("1) List foods")
        print("2) Create food")
        print("3) Select food")
        print("0) Back")
        choice = input("Choose: ").strip()
        if choice == '1':
            if not FOODS:
                print("(no foods)")
            else:
                for i, f in enumerate(FOODS, 1):
                    print(f"{i}) {f.nameTh} ({f.category})")
        elif choice == '2':
            name = input("Food name: ")
            cat = input("Category: ")
            nf = Food()
            nf.init(name, cat)
            FOODS.append(nf)
            print("Created.")
        elif choice == '3':
            if not FOODS:
                print("(no foods)")
                continue
            idx = input("Food number: ")
            try:
                i = int(idx) - 1
                if i < 0 or i >= len(FOODS):
                    print("Invalid")
                    continue
            except Exception:
                print("Invalid")
                continue
            food = FOODS[i]
            while True:
                print(f"\n-- {food.nameTh} Menu --")
                print("1) View details")
                print("2) Add recipe")
                print("0) Back")
                c2 = input("Choose: ").strip()
                if c2 == '1':
                    food.display()
                elif c2 == '2':
                    rname = input("Ingredient name: ")
                    qty = input_float("Quantity: ")
                    unit = input("Unit: ")
                    food.addRecipe(Recipe(rname, qty, unit))
                    print("Added.")
                elif c2 == '0':
                    break
                else:
                    print("Invalid")
        elif choice == '0':
            return
        else:
            print("Invalid")


def manage_styles():
    while True:
        print("\n-- Styles Menu --")
        print("1) List styles")
        print("2) Create style")
        print("3) Select style")
        print("0) Back")
        choice = input("Choose: ").strip()
        if choice == '1':
            if not STYLES:
                print("(no styles)")
            else:
                for i, s in enumerate(STYLES, 1):
                    print(f"{i}) {s.styleName}")
        elif choice == '2':
            name = input("Style name: ")
            sf = FoodRecipe(name)
            STYLES.append(sf)
            print("Created.")
        elif choice == '3':
            if not STYLES:
                print("(no styles)")
                continue
            idx = input("Style number: ")
            try:
                i = int(idx) - 1
                if i < 0 or i >= len(STYLES):
                    print("Invalid")
                    continue
            except Exception:
                print("Invalid")
                continue
            style = STYLES[i]
            while True:
                print(f"\n-- Style: {style.styleName} --")
                print("1) View ingredients")
                print("2) Add ingredient")
                print("0) Back")
                c2 = input("Choose: ").strip()
                if c2 == '1':
                    style.displayRecipe()
                elif c2 == '2':
                    rname = input("Ingredient name: ")
                    qty = input_float("Quantity: ")
                    unit = input("Unit: ")
                    style.addIngredient(Recipe(rname, qty, unit))
                    print("Added.")
                elif c2 == '0':
                    break
                else:
                    print("Invalid")
        elif choice == '0':
            return
        else:
            print("Invalid")


def interactive():
    # Start main interactive menu loop
    while True:
        menu_print()
        choice = input("Choose: ").strip()
        if choice == '1':
            demo()
        elif choice == '2':
            run_tests()
        elif choice == '3':
            manage_foods()
        elif choice == '4':
            manage_styles()
        elif choice == '5':
            # quick interactive entry (single food)
            f = Food()
            name = input("Food name: ")
            cat = input("Category: ")
            f.init(name, cat)
            print("Enter ingredients (blank name to finish):")
            while True:
                rname = input("  Ingredient name: ").strip()
                if not rname:
                    break
                qty = input_float("  Quantity: ")
                unit = input("  Unit: ")
                f.addRecipe(Recipe(rname, qty, unit))
            f.display()
        elif choice == '0':
            print("Bye")
            return
        else:
            print("Invalid")


def main(argv=None):
    parser = argparse.ArgumentParser(prog="main.py")
    sub = parser.add_subparsers(dest="cmd")
    sub.add_parser("demo")
    sub.add_parser("test")
    sub.add_parser("interactive")
    sub.add_parser("menu-print")

    args = parser.parse_args(argv)
    if args.cmd == "demo":
        demo()
    elif args.cmd == "test":
        run_tests()
    elif args.cmd == "interactive":
        interactive()
    elif args.cmd == "menu-print":
        menu_print()
    else:
        # default: start interactive menu loop
        interactive()


if __name__ == '__main__':
    main()
