from extension import db, login_manager
from flask_login import UserMixin
import uuid, datetime, enum

class TaskStatus(enum.Enum):
    PENDING = "待处理"
    IN_PROGRESS = "进行中"
    COMPLETED = "已完成"
    CANCELED = "已取消"
    CLOSED = "已关闭"

class AvatarModel(db.Model):
    __tablename__ = "avatars"
    id = db.Column(db.String(36), primary_key=True)
    filepath = db.Column(db.String(128), nullable=False)



PASSWORD_MAX_LENGTH = 36
PASSWORD_MIN_LENGTH = 8

user_task = db.Table("user_task",
                    db.Column("user_id", db.String(36), db.ForeignKey('users.id'), primary_key=True),
                    db.Column("task_id", db.String(36), db.ForeignKey('tasks.id'), primary_key=True))

issueby_task = db.Table("issueby_task",
                    db.Column("issueby_id", db.String(36), db.ForeignKey('users.id'), primary_key=True),
                    db.Column("task_id", db.String(36), db.ForeignKey('tasks.id'), primary_key=True))

class UserModel(db.Model, UserMixin):
    __tablename__ = "users"
    id = db.Column(db.String(36), primary_key=True)
    username = db.Column(db.String(36), nullable=False, unique=True)
    "用户名 (具有唯一性)"
    nickname = db.Column(db.String(36), nullable=False, unique=False)
    "昵称 (不具有唯一性)"
    security_email = db.Column(db.String(80), nullable=False, unique=True)
    "安全邮箱 (具有唯一性)"

    gender = db.Column(db.Integer, nullable=True)
    "性别 (男为1, 女为0)"
    
    age = db.Column(db.Integer, nullable=True)
    "年龄"
    profile = db.Column(db.String(120), nullable=True)
    "用户简介"

    password = db.Column(db.String(80))

    
    
    
    tasks = db.relationship('TaskModel', secondary=user_task, backref=db.backref('users', lazy='dynamic'), lazy='dynamic')
    issued = db.relationship('TaskModel', secondary=issueby_task, backref=db.backref('issued_by', lazy='dynamic'), lazy='dynamic')

    def getJson(self):
        return {
            "id": self.id,
            "username": self.username,
            "nickname": self.nickname,
            "age": self.age,
            "gender": self.gender,
            "email": self.security_email,
            "profile": self.profile
        }

    @login_manager.user_loader
    def user_loader(user_id):
        user = UserModel.query.filter_by(id=user_id).one()
        if user:
            return user
        return None
    
    @staticmethod
    def create_user(security_email, password, username, nickname):
        new_user = UserModel()
        new_user.id = uuid.uuid4()
        new_user.security_email = security_email
        new_user.username = username
        new_user.nickname = nickname
        new_user.password = password

        avatar = AvatarModel()
        avatar.id = id
        avatar.filepath = "DEFAULT_AVATAR.jpg"
        db.session.add(avatar)
        db.session.commit()

        db.session.add(new_user)
        db.session.commit()
    
    def get_avatar_path(self):
        avatar = AvatarModel.query.filter_by(id=self.id)
        if not avatar:
            return "DEFAULT_AVATAR.jpg"
    
        return avatar.one().filepath

    @staticmethod
    def find_by_security_mail(mail):
        return UserModel.query.filter_by(security_email=mail).one()

    def __repr__(self):
        return f"<User ({self.id}, {self.security_email}, {self.username}, {self.nickname}>"
    
    def __str__(self):
        return repr(self)

class TaskModel(db.Model):
    __tablename__ = "tasks"
    id = db.Column(db.String(80), primary_key=True)
    title = db.Column(db.String(80))
    profile = db.Column(db.String(120),)
    requirement = db.Column(db.String(120))
    create_time = db.Column(db.DateTime, nullable=False)
    deadline = db.Column(db.DateTime, nullable=True)
    reward = db.Column(db.Integer, nullable=True, default=0)
    status = db.Column(db.Enum(TaskStatus), nullable=True)
    progress = db.Column(db.String(80), nullable=True)

    def __repr__(self):
        return f"<Task ({self.users})>"
    
    def __str__(self):
        return repr(self)
    
    def getJson(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.profile,
            "requirement": self.requirement,
            "create_date": self.create_time,
            "deadline": self.deadline,
            "associated_users": [user.id for user in self.users],
            "reward": self.reward,
            "status": self.status,
            "issued_by": [user.id for user in self.issued_by],
            "progress": self.progress
        }

    @staticmethod
    def create_task(title=None, profile=None, requirement=None, deadline=None, reward=None,progress=None, user:UserModel=None, issued_by:UserMixin=None):
        new_task = TaskModel()
        new_task.id = uuid.uuid4()
        new_task.title = title
        new_task.create_time = datetime.datetime.now()
        new_task.deadline = deadline
        new_task.requirement = requirement or "无"
        new_task.profile = profile or "无"
        new_task.reward = reward or 0
        new_task.progress = progress
        new_task.users.append(user)
        new_task.issued_by.append(issued_by)

        db.session.add(new_task)
        db.session.commit()
    
    @staticmethod
    def find_by_id(id):
        return TaskModel.query.filter_by(id=id).one()


    
