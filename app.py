# app.py
from flask import Flask, render_template, request

# Initialize the Flask application
app = Flask(__name__)

# Route for the home page
@app.route('/')
def index():
    # This function will render the index.html template
    return render_template('index.html')

# Route to handle the contact form submission
@app.route('/submit_form', methods=['POST'])
def submit_form():
    # Check if the request method is POST
    if request.method == 'POST':
        # Get the form data
        name = request.form['name']
        email = request.form['email']
        message = request.form['message']
        
        # For this example, we'll just print the data to the console.
        # In a real application, you would email this data or save it to a database.
        print(f"New contact form submission:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Message: {message}")
        
        # You can render a 'thank you' page or redirect back to the home page
        return render_template('thank_you.html', user_name=name)

# This allows you to run the app directly from the command line
if __name__ == '__main__':
    app.run(debug=True)
