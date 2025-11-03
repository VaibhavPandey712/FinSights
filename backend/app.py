from flask import Flask, jsonify, request
from routes.news import get_company_news
from routes.stock import get_stock_data
from routes.predict import predict_stock
from routes.chat import handle_chat

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify({"message": "FinSight Backend Running 🚀"})

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.json.get("message")
    return jsonify(handle_chat(user_input))

@app.route('/news/<company>')
def news(company):
    return jsonify(get_company_news(company))

@app.route('/stock/<company>')
def stock(company):
    return jsonify(get_stock_data(company))

@app.route('/predict/<company>')
def predict(company):
    return jsonify(predict_stock(company))

if __name__ == '__main__':
    app.run(debug=True)
