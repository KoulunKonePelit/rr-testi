from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "Palvelin on päällä!"

@app.route('/api/config/v2', methods=['GET'])
def get_config():
    return jsonify({
        "Play.BaseAddress": "https://" + os.environ.get('RENDER_EXTERNAL_HOSTNAME'),
        "Images.BaseAddress": "https://" + os.environ.get('RENDER_EXTERNAL_HOSTNAME')
    })

@app.route('/api/versioncheck/v3', methods=['GET'])
def version_check():
    return jsonify({"ValidVersion": True})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host='0.0.0.0', port=port)

