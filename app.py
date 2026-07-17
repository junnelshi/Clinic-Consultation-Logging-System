from flask import Flask, render_template, redirect, url_for, request, session, flash 
from datetime import datetime 
from werkzeug.security import generate_password_hash, check_password_hash
from dbhelper import(
    init_database,
    add_doctor, get_all_doctors, get_doctor, update_doctor, delete_doctor, 
    add_patient, get_all_patients, get_patient, update_patient, delete_patient,
    add_consultation, get_all_consultations, get_consultation, update_consultation, delete_consultation,
    add_user, get_all_users, get_user_by_id, get_user_by_username, get_user_by_email, update_users, update_users_password, delete_users
)

app = Flask(__name__)
app.secret_key = "clinic"
init_database()

SITE_NAME = "Clinic Consultation Logging System"

@app.context_processor
def inject_site_name(): 
    return dict(SITE_NAME=SITE_NAME)

def login_required():
    return 'user_id' not in session

@app.route("/")
def home():
    if login_required():
        return redirect(url_for('login'))
    return redirect(url_for('doctor_page'))

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = get_user_by_username(username)
        if user and check_password_hash(user["password"], password):
            session['user_id'] = user["userID"]
            session['username'] = user["username"]
            return redirect(url_for('doctor_page'))

        flash("Invalid username or password.", "error")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for('login'))

@app.route("/register", methods=["GET", "POST"])
def register():
    """Create a new account. Public — no login required to reach this page."""
    if request.method == "POST":
        firstName = request.form.get("firstName")
        lastName = request.form.get("lastName")
        email = request.form.get("email")
        username = request.form.get("username")
        password = request.form.get("password")

        if not all([firstName, lastName, email, username, password]):
            flash("All fields are required.", "error")
            return redirect(url_for('register'))

        if get_user_by_username(username):
            flash("That username is already taken.", "error")
            return redirect(url_for('register'))

        if get_user_by_email(email):
            flash("That email is already registered.", "error")
            return redirect(url_for('register'))

        password_hash = generate_password_hash(password)
        add_user(username, password_hash, firstName, lastName, email)
        flash("Account created! You can log in now.", "success")
        return redirect(url_for('login'))

    return render_template("register.html")

@app.route("/account")
def account():
    if login_required():
        return redirect(url_for('login'))

    current_user = get_user_by_id(session['user_id'])
    return render_template("account.html", user=current_user)


@app.route("/account/edit", methods=["POST"])
def edit_account():
    if login_required():
        return redirect(url_for('login'))

    userID = session['user_id']
    firstName = request.form.get("firstName")
    lastName = request.form.get("lastName")
    email = request.form.get("email")
    username = request.form.get("username")
    new_password = request.form.get("password")  

    update_users(userID, username, '', firstName, lastName, email,)

    
    if new_password and new_password.strip():
        update_users_password(userID, generate_password_hash(new_password))

    session['username'] = username  
    flash("Account updated.", "success")
    return redirect(url_for('account'))

@app.route("/account/delete")
def delete_account():
    if login_required():
        return redirect(url_for('login'))

    delete_users(session['user_id'])
    session.clear()
    flash("Account deleted.", "success")
    return redirect(url_for('login'))

# routes doctor 

@app.route("/doctor", methods=["GET", "POST"])
def doctor_page():
    if login_required():
        return redirect(url_for('login'))

    if request.method == "POST":
        docFName = request.form.get("docFName")
        docLName = request.form.get("docLName")
        docAddress = request.form.get("docAddress")
        docSpecial = request.form.get("docSpecial")
        add_doctor(docFName, docLName, docAddress, docSpecial)
        flash("Added successfully.", "success")
        return redirect(url_for('doctor_page'))
    
    search = request.args.get("search", "").lower()
    all_doctors = get_all_doctors()
    if search:
        all_doctors = [d for d in all_doctors if search in d["docFName"].lower()
               or search in d["docLName"].lower()]

    return render_template("doctor.html", doctors=all_doctors)

@app.route("/doctor/edit/<int:docID>", methods=["POST"])
def edit_doctor(docID):
    if login_required():
        return redirect(url_for('login'))

    docFName = request.form.get("docFName")
    docLName = request.form.get("docLName")
    docAddress = request.form.get("docAddress")
    docSpecial = request.form.get("docSpecial")
    update_doctor(docID, docFName, docLName, docAddress, docSpecial)
    flash("Updated successfully.", "success")
    return redirect(url_for('doctor_page'))

@app.route("/doctor/delete/<int:doctorID>")
def delete_doctor_route(doctorID):
    if login_required():
        return redirect(url_for('login'))

    delete_doctor(doctorID)
    flash("Deleted successfully.", "success")
    return redirect(url_for('doctor_page'))

# routes patient

@app.route("/patient", methods=["GET", "POST"])
def patient_page():
    if login_required():
        return redirect(url_for('login'))

    if request.method == "POST":
        patFName = request.form.get("patFName")
        patLName = request.form.get("patLName")
        patBDate = request.form.get("patBDate")
        patTelNo = request.form.get("patTelNo")
        add_patient(patFName, patLName, patBDate, patTelNo)
        flash("Added successfully.", "success")
        return redirect(url_for('patient_page'))
    
    search = request.args.get("search", "").lower()
    all_patients = get_all_patients()
    if search:
        all_patients = [p for p in all_patients if search in p["patFName"].lower()
                        or search in p["patLName"].lower()]
    return render_template("patient.html", patients=all_patients)



@app.route("/patient/edit/<int:patID>", methods=["POST"])
def edit_patient(patID):
    if login_required():
        return redirect(url_for('login'))

    patFName = request.form.get("patFName")
    patLName = request.form.get("patLName")
    patBDate = request.form.get("patBDate")
    patTelNo = request.form.get("patTelNo")
    update_patient(patID, patFName, patLName, patBDate, patTelNo)
    flash("Updated successfully.", "success")
    return redirect(url_for('patient_page'))

@app.route("/patient/delete/<int:patID>")
def delete_patient_route(patID):
    if login_required():
        return redirect(url_for('login'))

    delete_patient(patID)
    flash("Deleted successfully.", "success")
    return redirect(url_for('patient_page'))

# routes consultation

@app.route("/consultation", methods=["GET", "POST"])
def consultation_page():
    if login_required():
        return redirect(url_for('login'))

    if request.method == "POST":
        patID = request.form.get("patID")
        docID = request.form.get("docID")
        consultDate = request.form.get("consultDate")
        diagnosis = request.form.get("diagnosis")
        prescription = request.form.get("prescription")
        add_consultation(patID, docID, consultDate, diagnosis, prescription)
        flash("Added successfully.", "success")
        return redirect(url_for('consultation_page'))
    
    search = request.args.get("search", "").lower()
    all_consultations = get_all_consultations()
    if search:
        all_consultations = [c for c in all_consultations if search in c["diagnosis"].lower()]
    all_doctors = get_all_doctors()
    all_patients = get_all_patients()    
    return render_template("consultation.html",
                       consultations=all_consultations,
                       doctors=all_doctors,
                       patients=all_patients)

@app.route("/consultation/edit/<int:consultID>", methods=["POST"])
def edit_consultation(consultID):
    if login_required():
        return redirect(url_for('login'))

    patID = request.form.get("patID")
    docID = request.form.get("docID")
    consultDate= request.form.get("consultDate")
    diagnosis = request.form.get("diagnosis")
    prescription = request.form.get("prescription")
    update_consultation(consultID, patID, docID, consultDate, diagnosis, prescription)
    flash("Updated successfully.", "success")
    return redirect(url_for('consultation_page'))

@app.route("/consultation/delete/<int:consultID>")
def delete_consultation_route(consultID):
    if login_required():
        return redirect(url_for('login'))

    delete_consultation(consultID)
    flash("Deleted successfully.", "success")
    return redirect(url_for('consultation_page'))

if __name__ == "__main__":
    app.run(debug=True)