
from flask import Flask, render_template, request

app = Flask(__name__)


def check_password(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    # Check uppercase letter
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter")

    # Check lowercase letter
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter")

    # Check number
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add a number")

    # Check special character
    if any(not char.isalnum() for char in password):
        score += 1
    else:
        suggestions.append("Add a special character")

    # Determine password strength
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    return strength, suggestions


@app.route('/', methods=['GET', 'POST'])
def home():

    strength = None
    suggestions = []

    if request.method == 'POST':

        password = request.form.get('password', '')

        strength, suggestions = check_password(password)

    return render_template(
        'index.html',
        strength=strength,
        suggestions=suggestions
    )


if __name__ == '__main__':
    app.run(debug=True)

