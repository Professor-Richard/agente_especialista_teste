from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

from utils.chatbot_engine import get_response


@app.route('/')
def home():
    return render_template('index.html')


@app.route('/chat', methods=['POST'])
def chat():

    user_message = request.json['message']

    message = user_message.lower()

    # Regras simples

    if 'senha' in message:
        category = 'senha'

    elif 'wifi' in message:
        category = 'wifi'

    elif 'link' in message:
        category = 'phishing'

    elif 'arquivo' in message:
        category = 'malware'

    else:
        category = 'phishing'

    response = get_response(category)

    return jsonify({
        'response': response
    })


if __name__ == '__main__':
    app.run(debug=True)