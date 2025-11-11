from ingredient import Ingredient
from bereidingsstap import Bereidingsstap
from recept import Recept
import pandas as pd
from flask import Flask, render_template

app = Flask(__name__)


def ReceptenLezen(bestand):
    df = pd.read_csv(bestand, sep=';', encoding='utf-8')
    df.columns = df.columns.str.strip()
    recepten_lijst = []

    for index, row in df.iterrows():
        recept = Recept(row['titel'], row['beschrijving'])

        for ingr in str(row['ingredienten']).split(';'):
            parts = ingr.strip().split(' ')
            if not parts:
                continue

            try:
                hoeveelheid_num = float(parts[0])
                parts = parts[1:]
            except ValueError:
                hoeveelheid_num = 0
            
            if len(parts) > 1:
                eenheid = parts[0]
                naam = ' '.join(parts[1:])
            else:
                eenheid = ""
                naam = ' '.join(parts)

            recept.VoegIngredientToe(Ingredient(naam, hoeveelheid_num, eenheid))

        for stap in str(row['bereidingswijze']).split(';'):
            stap = stap.strip()
            if ':' in stap:
                volgorde, omschrijving = stap.split(':', 1)
                recept.VoegStapToe(Bereidingsstap(int(volgorde), omschrijving))

        recepten_lijst.append(recept)

    return recepten_lijst

@app.route('/')
def index():
    recepten = ReceptenLezen('recepten.csv')
    return render_template('index.html', recepten=recepten)

if __name__ == '__main__':
    app.run(debug=True)


