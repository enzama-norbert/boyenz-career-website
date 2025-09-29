from flask import Flask, render_template, request, jsonify
import logging

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')


@app.route('/experience')
def experience():
    return render_template('experience.html')


@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        try:
            data = request.get_json()

            # Validate required fields
            if not data or not all(
                    data.get(field) for field in ['name', 'email', 'message']):
                return jsonify({
                    'success': False,
                    'error': 'Missing required fields'
                }), 400

            # Log the contact form submission (in a real app, you'd send an email or save to database)
            app.logger.info(
                f"Contact form submission from {data['name']} ({data['email']})"
            )
            app.logger.info(f"Subject: {data.get('subject', 'No subject')}")
            app.logger.info(f"Message: {data['message']}")

            return jsonify({
                'success': True,
                'message': 'Thank you for your message!'
            })

        except Exception as e:
            app.logger.error(f"Error processing contact form: {str(e)}")
            return jsonify({'success': False, 'error': 'Server error'}), 500

    return render_template('contact.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
