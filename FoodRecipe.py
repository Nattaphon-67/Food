# ตัวอย่างโค้ดสำหรับนำไปใช้สร้างสูตรในไฟล์ main.py หรือ Controller
from Recipe import Recipe, FoodRecipe

def get_recipe_data() -> dict:
    recipe_book = {}

    # 1. สูตรคั่วพริกเกลือ
    r_chili_salt = FoodRecipe("คั่วพริกเกลือ")
    r_chili_salt.add_ingredient(Recipe("รากผักชีสับละเอียด", 5.0, "ราก"))
    r_chili_salt.add_ingredient(Recipe("กระเทียมสับ", 5.0, "กลีบ"))
    r_chili_salt.add_ingredient(Recipe("พริกขี้หนูสับหยาบ", 10.0, "เม็ด"))
    r_chili_salt.add_ingredient(Recipe("เกลือ", 0.5, "ช้อนชา"))
    r_chili_salt.add_ingredient(Recipe("ผงปรุงรส", 1.0, "ช้อนโต๊ะ"))
    r_chili_salt.add_ingredient(Recipe("ผักชีซอย", 1.0, "ต้น"))
    recipe_book["คั่วพริกเกลือ"] = r_chili_salt

    # 2. สูตรกะเพราแห้ง
    r_basil = FoodRecipe("กะเพราแห้ง")
    r_basil.add_ingredient(Recipe("พริกสด", 6.0, "เม็ด"))
    r_basil.add_ingredient(Recipe("กระเทียมกลีบเล็ก", 2.0, "ช้อนโต๊ะ"))
    r_basil.add_ingredient(Recipe("น้ำมันพืช", 2.0, "ช้อนโต๊ะ"))
    r_basil.add_ingredient(Recipe("พริกไทยป่น", 1.0, "ช้อนชา"))
    r_basil.add_ingredient(Recipe("ผงปรุงรส", 0.5, "ช้อนชา"))
    r_basil.add_ingredient(Recipe("น้ำตาลทราย", 1.0, "ช้อนโต๊ะ"))
    r_basil.add_ingredient(Recipe("ซอสหอยนางรม", 1.0, "ช้อนโต๊ะ"))
    r_basil.add_ingredient(Recipe("ซอสปรุงรส", 0.5, "ช้อนโต๊ะ"))
    r_basil.add_ingredient(Recipe("ใบกะเพรา", 1.0, "กำ (ตามชอบ)"))
    recipe_book["กะเพราแห้ง"] = r_basil

    # 3. สูตรผัดกระเทียมพริกไทย
    r_garlic = FoodRecipe("ผัดกระเทียมพริกไทย")
    r_garlic.add_ingredient(Recipe("กระเทียม", 0.5, "ถ้วยตวง"))
    r_garlic.add_ingredient(Recipe("น้ำมันหอย", 1.0, "ช้อนโต๊ะ"))
    r_garlic.add_ingredient(Recipe("ซีอิ๊วขาว", 2.0, "ช้อนโต๊ะ"))
    r_garlic.add_ingredient(Recipe("น้ำตาล", 1.0, "ช้อนชา"))
    r_garlic.add_ingredient(Recipe("น้ำมัน", 1.0, "ช้อนโต๊ะ"))
    r_garlic.add_ingredient(Recipe("พริกไทย", 1.0, "หยิบมือ (โรยหน้า)"))
    r_garlic.add_ingredient(Recipe("ผักชี", 1.0, "ต้น (ตกแต่ง)"))
    recipe_book["ผัดกระเทียมพริกไทย"] = r_garlic

    # 4. สูตรผัดขี้เมา
    r_drunken = FoodRecipe("ผัดขี้เมา")
    r_drunken.add_ingredient(Recipe("พริกไทยสด", 3.0, "พวง"))
    r_drunken.add_ingredient(Recipe("พริกชี้ฟ้าแดง", 4.0, "เม็ด"))
    r_drunken.add_ingredient(Recipe("กระเทียมสับ", 4.0, "กลีบ"))
    r_drunken.add_ingredient(Recipe("ข้าวโพดอ่อน", 5.0, "ฝัก"))
    r_drunken.add_ingredient(Recipe("ใบมะกรูด", 5.0, "ใบ"))
    r_drunken.add_ingredient(Recipe("ใบกะเพรา", 1.0, "กำ"))
    r_drunken.add_ingredient(Recipe("น้ำตาลทราย", 0.5, "ช้อนโต๊ะ"))
    r_drunken.add_ingredient(Recipe("น้ำมันหอย", 1.0, "ช้อนโต๊ะ"))
    r_drunken.add_ingredient(Recipe("น้ำเปล่า", 0.5, "ช้อนโต๊ะ"))
    r_drunken.add_ingredient(Recipe("น้ำมันพืช", 1.0, "ช้อนโต๊ะ"))
    recipe_book["ผัดขี้เมา"] = r_drunken

    # 5. สูตรผัดผงกะหรี่
    r_curry = FoodRecipe("ผัดผงกะหรี่")
    r_curry.add_ingredient(Recipe("ผงกะหรี่", 2.0, "ช้อนโต๊ะ"))
    r_curry.add_ingredient(Recipe("น้ำพริกเผา", 0.5, "ช้อนโต๊ะ"))
    r_curry.add_ingredient(Recipe("กระเทียมสับ", 1.0, "ช้อนโต๊ะ"))
    r_curry.add_ingredient(Recipe("ซอสปรุงรส", 0.5, "ช้อนโต๊ะ"))
    r_curry.add_ingredient(Recipe("น้ำตาลทราย", 1.0, "ช้อนโต๊ะ"))
    r_curry.add_ingredient(Recipe("ซีอิ๊วขาว", 1.0, "ช้อนโต๊ะ"))
    r_curry.add_ingredient(Recipe("ซอสเห็ดหอม", 3.0, "ช้อนโต๊ะ"))
    r_curry.add_ingredient(Recipe("นมข้นจืด", 0.5, "ถ้วยตวง"))
    r_curry.add_ingredient(Recipe("น้ำเปล่า", 0.5, "ถ้วยตวง"))
    r_curry.add_ingredient(Recipe("น้ำมันพืช", 1.0, "ช้อนโต๊ะ"))
    recipe_book["ผัดผงกะหรี่"] = r_curry

    # 6. สูตรผัดพริกแกง
    r_paste = FoodRecipe("ผัดพริกแกง")
    r_paste.add_ingredient(Recipe("ถั่วฝักยาวหั่น", 1.0, "ถ้วย"))
    r_paste.add_ingredient(Recipe("น้ำมันพืช", 2.0, "ช้อนโต๊ะ"))
    r_paste.add_ingredient(Recipe("น้ำพริกแกงเผ็ด", 2.0, "ช้อนโต๊ะ"))
    r_paste.add_ingredient(Recipe("น้ำปลา", 1.0, "ช้อนโต๊ะ"))
    r_paste.add_ingredient(Recipe("น้ำตาลทราย", 0.5, "ช้อนโต๊ะ"))
    r_paste.add_ingredient(Recipe("ใบมะกรูดซอย", 3.0, "ใบ"))
    r_paste.add_ingredient(Recipe("พริกชี้ฟ้าแดง", 1.0, "เม็ด (ตกแต่ง)"))
    recipe_book["ผัดพริกแกง"] = r_paste

    return recipe_book