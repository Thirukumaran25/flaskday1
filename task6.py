from flask import Flask

app = Flask(__name__)

@app.route('/')
def usage_info():
    return (
        "Welcome to the BMI Calculator!\n\n"
        "Usage:\n"
        "/bmi/<weight>/<height>\n"
        "Example:\n"
        "/bmi/70/1.75  -> Calculates BMI for 70kg and 1.75m height"
    )



@app.route('/bmi/<float:weight>/<float:height>')
def calculate_bmi(weight, height):
    if height == 0:
        return "Height cannot be zero."

    bmi = weight / (height ** 2)

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal weight"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    return (
        f"BMI Calculator\n"
        f"-------------------\n"
        f"Weight: {weight} kg\n"
        f"Height: {height} m\n"
        f"BMI: {bmi:.2f}\n"
        f"Category: {category}",
        200
    )

if __name__ == '__main__':
    app.run(debug=True)
