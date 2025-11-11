from ingredient import Ingredient
from bereidingsstap import Bereidingsstap
from recept import Recept
from bestandinlezen import ReceptenLezen
import pandas as pd
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    recepten = ReceptenLezen('recepten.csv')
    return render_template('index.html', recepten=recepten)

if __name__ == '__main__':
    app.run(debug=True)


