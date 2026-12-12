
from flask import Flask, render_template, request
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained model and encoder
saved_data = joblib.load('pokemon_type_model.pkl')

model = saved_data['model']
label_encoder = saved_data['label_encoder']
features = saved_data['features']


# Home Page
@app.route('/')
def home():
    return render_template('index.html')


# Prediction Page
@app.route('/predict', methods=['GET', 'POST'])
def predict():

    if request.method == 'POST':

        try:
            # Get values from the form
            hp = float(request.form['hp'])
            attack = float(request.form['attack'])
            defense = float(request.form['defense'])
            height = float(request.form['height'])
            weight = float(request.form['weight'])
            base_experience = float(
                request.form['base_experience']
            )

            # Validate inputs
            if not all(map(
                lambda x: pd.notna(x) and x >= 0,
                [hp, attack, defense, height,
                 weight, base_experience]
            )):
                raise ValueError("Invalid input values")

            if hp > 255 or attack > 190 or defense > 250:
                raise ValueError("Combat statistics exceed expected limits")

            # Prepare input data
            input_data = pd.DataFrame([{
                'hp': hp,
                'attack': attack,
                'defense': defense,
                'height_dm': height,
                'weight_hg': weight,
                'base_experience': base_experience
            }], columns=features)

            # Predict Pokémon type
            prediction = model.predict(input_data)

            # Convert numerical prediction to type
            predicted_type = label_encoder.inverse_transform(
                prediction
            )[0]

            return render_template(
                'result.html',
                prediction=predicted_type
            )

        except (ValueError, TypeError):
            return render_template(
                'predict.html',
                error="Please enter valid non-negative numerical values."
            )

    return render_template('predict.html')


if __name__ == '__main__':
    app.run(debug=True)
