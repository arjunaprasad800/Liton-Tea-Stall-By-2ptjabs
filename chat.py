from flask import Flask, request, jsonify, render_template
import nltk
from nltk import word_tokenize
import spacy
app = Flask(__name__)
nltk.download('punkt')

dep_parser = nlp.get_pipe("parser")

def chat_container(response):
    response= fetch_response(chat_container)
    return {"response": response}
    def chat_box(user_input):
        user_input="Type your message..."
        
        if user_input == response:
            return jsonify({"response": "Hello! How can I assist you today?"})
        elif user_input == "The order status":
            return jsonify({"response": "Your order is being processed and will be delivered soon."})
        else:
            return jsonify({"response": "I'm sorry, I didn't understand that. Could you please rephrase?"})
@app.route('/')
def render_template():
    return render_template('index.html')
@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get('message')
    response = chat_box(user_input)
    return jsonify(response)
    return dep_parser

if __name__ == '__main__':
    app.run(debug=True)