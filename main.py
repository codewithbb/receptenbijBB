from ingredient import Ingredient
from bereidingsstap import Bereidingsstap
from recept import Recept

if __name__ == "__main__":
    recept = Recept("Pasta pesto", "Een snelle en lekkere maaltijd.", 5, 20, 2)

    recept.VoegIngredientToe(Ingredient("Pasta", 200, "gram"))
    recept.VoegIngredientToe(Ingredient("Pesto", 2, "eetlepels"))
    recept.VoegIngredientToe(Ingredient("Parmezaanse kaas", 30, "gram"))

    recept.VoegStapToe(Bereidingsstap(1, "Kook de pasta volgens de aanwijzingen."))
    recept.VoegStapToe(Bereidingsstap(2, "Meng de pesto door de pasta."))
    recept.VoegStapToe(Bereidingsstap(3, "Bestrooi met Parmezaanse kaas."))

    recept.ToonRecept()