#1
#import logging
#from flask import Flask, jsonify

#app = Flask(__name__)

# Налаштування логування
#ogging.basicConfig(level=logging.INFO)

#@app.route('/error', methods=['GET'])
#def error():
#    logging.error("Сталася помилка в маршруті /error")
#   return jsonify({"error": "Something went wrong"}), 500
#2
#import logging
#from flask import Flask, request, jsonify

#app = Flask(__name__)
#logging.basicConfig(level=logging.INFO)


#@app.route('/user', methods=['POST'])
#def user():
#    data = request.get_json()
#    if not data or "username" not in data:
#        logging.warning("Спроба входу без username")
#        return jsonify({"error": "Username is required"}), 400

#    logging.info(f"Користувач {data['username']} успішно авторизований")
#    return jsonify({"message": f"Hello, {data['username']}!"}), 200
#3-4
#from flask import Flask, request, jsonify

#app = Flask(__name__)

#@app.route('/login', methods=['POST'])
#def login():
#    data = request.get_json()
#    if data.get("username") == "admin" and data.get("password") == "secret":
#        return jsonify({"message": "Login successful"}), 200
#    return jsonify({"message": "Invalid credentials"}), 401

#if __name__ == '__main__':
#    app.run(debug=True)