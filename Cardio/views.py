from django.shortcuts import render, redirect
import numpy as np
import pickle
import os
from django.conf import settings

# ---------------- Load ML Model ---------------- #
model = None
def load_model():
    global model
    if model is None:
        model_path = os.path.join(settings.BASE_DIR, "logistic_model.pkl")
        with open(model_path, "rb") as f:
            model = pickle.load(f)
    return model

# ---------------- Hardcoded Credentials ---------------- #
USERNAME = "admin"
PASSWORD = "1234"

# ---------------- Login View ---------------- #
def login_page(request):
    error = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if username == USERNAME and password == PASSWORD:
            # Save a session variable to simulate login
            request.session['logged_in'] = True
            return redirect('heart_form')
        else:
            error = "Invalid username or password"
    return render(request, "login.html", {'error': error})

# ---------------- Heart Form View ---------------- #
def heart_form(request):
    # Check session for login
    if not request.session.get('logged_in'):
        return redirect('login')

    prediction = None
    if request.method == 'POST':
        # Read form values
        age = int(request.POST['age'])
        sex = int(request.POST['sex'])
        cp = int(request.POST['cp'])
        trestbps_sys = int(request.POST['trestbps_systolic'])
        trestbps_dia = int(request.POST['trestbps_diastolic'])
        chol_hdl = int(request.POST['chol_hdl'])
        chol_ldl = int(request.POST['chol_ldl'])
        chol_vldl = int(request.POST['chol_vldl'])
        fbs = int(request.POST['fbs'])
        restecg = int(request.POST['restecg'])
        thalach = int(request.POST['thalach'])
        exang = int(request.POST['exang'])
        oldpeak = float(request.POST['oldpeak'])
        slope = int(request.POST['slope'])
        ca = int(request.POST['ca'])
        thal = int(request.POST['thal'])

        # Combine & process features
        chol_total = chol_hdl + chol_ldl + chol_vldl
        trestbps = (trestbps_sys + trestbps_dia) / 2
        features = np.array([[age, sex, cp, trestbps, chol_total, fbs,
                              restecg, thalach, exang, oldpeak, slope, ca, thal]])

        model = load_model()
        prediction = model.predict(features)[0]

    return render(request, 'heart_form.html', {'prediction': prediction})

# ---------------- Logout View ---------------- #
def logout_page(request):
    request.session.flush()  # remove session
    return redirect('login')
