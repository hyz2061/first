from flask import Flask
from extension import db, login_manager
import secrets
from flask_cors import CORS
app = Flask(__name__)
CORS(app, origins=["http://localhost:5173"])

Hostname = "localhost"
Port = 3306
Username = "root"
Password = "$D:s9whilenhua+e"
Datebase = "flask_learn"

Url = f"sqlite:///emo_sys.db"

app.config["SQLALCHEMY_DATABASE_URI"] = Url
app.secret_key = secrets.token_hex(16)  # 生成一个32字符长的随机字符串

db.init_app(app)
login_manager.init_app(app)

from modules import main
app.register_blueprint(main.blueprint)
app.register_blueprint(main.api)


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run("0.0.0.0", debug=True, port=80)

