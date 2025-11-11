from ingredient import Ingredient
from bereidingsstap import Bereidingsstap


class Recept:
    def __init__(self, titel, beschrijving, waardering, bereidingstijd, aantalpersonen):
        self.titel = titel
        self.beschrijving = beschrijving
        self.waardering = waardering
        self.bereidingstijd = bereidingstijd
        self.aantalpersonen = aantalpersonen
        self.ingredienten = []
        self.bereidingswijze = []

    def VoegIngredientToe(self, ingredient):
        self.ingredienten.append(ingredient)
    
    def VoegStapToe(self, stap):
        self.bereidingswijze.append(stap)

    def ToonRecept(self):
        print(self.titel)
        print("Waardering: ", self.waardering)
        print(self.beschrijving)
        print("Bereidingstijd: ", self.bereidingstijd)
        print("Recept voor: ", self.aantalpersonen)
        print("\nIngrediënten:")
        for ingr in self.ingredienten:
            print("- ", ingr.hoeveelheid, " ", ingr.eenheid, " ", ingr.naam)
        
        print("\nBereidingswijze:")
        for stap in self.bereidingswijze:
            print(stap.volgorde, ". ", stap.omschrijving)

        