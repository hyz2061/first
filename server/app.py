from flask import Flask, Blueprint, jsonify
from flask_login import LoginManager
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
import json, enum, random
from flask import render_template, redirect, url_for, request

app = Flask(__name__)

CORS(app)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///emo_sys.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

music = Blueprint("music", url_prefix="/api/music", import_name=__name__)
feeling = Blueprint("feeling", url_prefix="/api/feeling", import_name=__name__)


class PressureLevel(enum.Enum):
    LOW = 1
    MIDDLE = 2
    HIGH = 3

class FeelingEmoji(enum.Enum):
    HAPPY = '🥰'
    FINE = '😊'
    BORING = '😐'
    UNHAPPY = '😟'
    COLLAPSE = '🥹'

def evalPressureLevelByPressure(pressure):
    if pressure < 30:
        return PressureLevel.LOW
    elif pressure < 60:
        return PressureLevel.MIDDLE
    else:
        return PressureLevel.HIGH

"模型"
class Feeling(db.Model):
    __tablename__ = "feeling"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True)
    description = db.Column(db.String(256))
    tag = db.Column(db.String(64))



class Letter(db.Model):
    __tablename__ = "letter"
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.String)

    def toDict(self):
        return {
            "id": self.id,
            "content": self.content
        }
    

class User(db.Model):
    __tablename__ = "user"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True)
    password = db.Column(db.String(64))
    email = db.Column(db.String(64))
    phone = db.Column(db.String(64))
    letter = db.relationship("Letter", backref="user", lazy=True)

    def __repr__(self):
        return "<User %r>" % self.name
    
    def check_password(self, password):
        return self.password == password
    
    def toDict(self):
        return {
            "id": self.id,
            "name": self.name,
            "password": self.password,
            "email": self.email,
            "phone": self.phone,
            "avatar": self.avatar,
            "letter": [letter.toDict() for letter in self.letter]
        }
    

    @staticmethod
    def create_user(name, password, email, phone):
        user = User(name=name, password=password, email=email, phone=phone)
        db.session.add(user)
        db.session.commit()

    def create_letter(self, content):
        letter = Letter(content=content, user_id=self.id)
        db.session.add(letter)
        db.session.commit()
        return letter
    
    def get_letters(self):
        return Letter.query.filter_by(user_id=self.id).all()
    
    def delete_letter(self, letter_id):
        letter = Letter.query.get(letter_id)
        if letter.user_id == self.id:
            db.session.delete(letter)
            db.session.commit()
            return True
        else:
            return False
@music.route("/get_info")
def getMusicInfo():
    with open("../public/music/music-info.json", "r", encoding="utf-8") as f:
        return json.loads(f.read())
@app.route("/map")
def map():  
    return render_template("test.html")


@feeling.route("/get_info")
def getFeelingInfo():
    return jsonify({
        "data": {
            # 心率, 血氧, 压力, 元气, 压力等级
            "heartRate": random.randint(80, 120),
            "bloodOxygen": random.randint(94, 100),
            "pressure": random.randint(50, 70),
            "feeling": random.randint(30, 100),
            "pressureLevel": evalPressureLevelByPressure(random.randint(50, 70)).value,
            "emoji": FeelingEmoji.FINE.value
        },
    })


app.register_blueprint(music)
app.register_blueprint(feeling)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=9999, host='0.0.0.0')