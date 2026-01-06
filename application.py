from flask import Flask,render_template,request,redirect
from flask_cors import CORS,cross_origin
import pickle
import pandas as pd
import numpy as np
import os
from jinja2 import TemplateNotFound

app=Flask(__name__)
cors=CORS(app)
model = pickle.load(open('LinearRegressionModel.pkl','rb'))

# Load cleaned car data. Support either the original expected filename or
# the existing 'Cleaned quikr_car.csv' as a fallback so the app doesn't
# crash if one of them is missing.
csv_candidates = ['Cleaned_Car_data.csv', 'Cleaned quikr_car.csv']
for csv_file in csv_candidates:
    if os.path.exists(csv_file):
        car = pd.read_csv(csv_file)
        break
else:
    raise FileNotFoundError(f"None of the expected CSV files were found: {csv_candidates}")

@app.route('/',methods=['GET','POST'])
def index():
    companies=sorted(car['company'].unique())
    car_models=sorted(car['name'].unique())
    year=sorted(car['year'].unique(),reverse=True)
    fuel_type=car['fuel_type'].unique()

    companies.insert(0,'Select Company')
    # If template files were intentionally removed, return a small fallback message
    try:
        return render_template('index.html',companies=companies, car_models=car_models, years=year,fuel_types=fuel_type)
    except TemplateNotFound:
        example_cmd = (
            'Template "index.html" not found. The UI files are removed.\n\n'
            'Use the /predict API to get a prediction. Example curl:\n'
            'curl -X POST -F "company=maruti" -F "car_models=alto" -F "year=2015" '
            '-F "fuel_type=Petrol" -F "kilo_driven=30000" http://127.0.0.1:5000/predict\n'
        )
        return example_cmd, 200


@app.route('/predict',methods=['POST'])
@cross_origin()
def predict():

    company=request.form.get('company')

    car_model=request.form.get('car_models')
    year=request.form.get('year')
    fuel_type=request.form.get('fuel_type')
    driven=request.form.get('kilo_driven')

    prediction=model.predict(pd.DataFrame(columns=['name', 'company', 'year', 'kms_driven', 'fuel_type'],
                              data=np.array([car_model,company,year,driven,fuel_type]).reshape(1, 5)))
    print(prediction)

    return str(np.round(prediction[0],2))



if __name__=='__main__':
    app.run()