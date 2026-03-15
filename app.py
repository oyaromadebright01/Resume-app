from flask import Flask, request, render_template, jsonify, redirect, url_for, flash

app = Flask(__name__)
app.config['SECRET_KEY'] = 'replace-this-secret'

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/contact', methods=['POST'])
def api_contact():
    data = request.get_json(force=True, silent=True)
    if not data:
        return jsonify(success=False, error='Invalid JSON'), 400

    name = data.get('name', '').strip()
    email = data.get('email', '').strip()
    message = data.get('message', '').strip()

    if not name or not email or not message:
        return jsonify(success=False, error='All fields are required.'), 400

    print('Contact form submission (API):', {'name': name, 'email': email, 'message': message})
    return jsonify(success=True, message='Thanks! Your message has been received.')

@app.route('/submit', methods=['POST'])
def submit_contact():
    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    message = request.form.get('message', '').strip()

    if not name or not email or not message:
        flash('Please complete all fields correctly.', 'error')
        return redirect(url_for('index'))

    print('Contact form submission (form):', {'name': name, 'email': email, 'message': message})
    flash('Message sent! We will respond in one business day.', 'success')
    return redirect(url_for('index'))

@app.route('/about')
def about():
    return render_template('index.html', title='About | ProWeb')

@app.route('/services')
def services():
    return render_template('index.html', title='Services | ProWeb')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8000, debug=True)
