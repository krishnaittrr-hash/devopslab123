from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Home route – displays the registration form
@app.route('/', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        event = request.form.get('event')

        # Simple validation
        if not name or not email or not event:
            return render_template('register.html', message="All fields are required!")

        # Normally you’d save data to a database; here we just show a success message
        success_message = f"Thank you {name}! You’ve successfully registered for the {event}."
        return render_template('register.html', message=success_message)

    return render_template('register.html', message=None)

if __name__ == '__main__':
    app.run(debug=True)
