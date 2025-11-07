
from pyscript import document

subjects = ["Science", "Math", "English", "Filipino", "ICT", "PE"]
units = (4, 3, 3, 3, 2, 1) 

def calculating_gwa(e=None):
    first_name = document.getElementById("fname").value.strip()
    last_name = document.getElementById("lname").value.strip()

    grades = [float(document.getElementById(sub.lower()).value or 0) for sub in subjects]

    weighted_sum = sum(g * u for g, u in zip(grades, units))
    total_units = sum(units)
    gwa = weighted_sum / total_units

    receipt = f"--- Student Grades Summary ---\n"
    receipt += f"Name: {first_name} {last_name}\n\n"
    receipt += "Subjects:\n"
    for sub, grade in zip(subjects, grades):
        receipt += f"- {sub}: {grade}\n"
    receipt += f"\nGeneral Weighted Average: {gwa:.2f}"
    
    document.getElementById("output").innerHTML = receipt
