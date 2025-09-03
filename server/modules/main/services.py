from .models import UserModel, TaskModel
from response import StatusMessage, JsonResponse
from uuid import uuid4
import re

MAIL_ADDRESS_PATTERN = '^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

def create_task(title, profile, requirement, deadline, reward, user, issued_by):
    newTask = TaskModel.create_task(title, profile, requirement, deadline, reward, user, issued_by)

def create_user(email, password):
    "新增用户"
    if UserModel.query.filter_by(security_email=email).first():
        return JsonResponse.create(StatusMessage.UserExisted)
    
    uuid = uuid4().hex
    UserModel.create_user(email, password, uuid, uuid)

def verityMailAddressIllegality(address):
    "验证邮箱地址合法性"
    # return True
    return bool(re.fullmatch(MAIL_ADDRESS_PATTERN, address or ""))

def isCertainValueExisted(**kwargs):
    "抽取验证字段值唯一性的函数公共部分代码"
    res = UserModel.query.filter_by(**kwargs)

    return res.count() != 0

def isSecurityMailExisted(email):
    "验证安全邮箱是否被占用"
    print('\n\n\n', email)
    return isCertainValueExisted(security_email=email)

def isUsernameExisted(username):
    "验证用户名是否被占用"
    return isCertainValueExisted(username=username)

def isIdExisted(id):
    "验证Id是否被占用"
    return isCertainValueExisted(id=id)

def verifySecurityMailAndPassword(mail, password):
    "验证安全邮箱和密码对不对的上"
    user = UserModel.find_by_security_mail(mail)
    if not user:
        return False
    if password != user.password:
        return False
    return True

def isStrengthOfPasswordQulified(password):
    #TODO 这里的逻辑需要调整
    return True

def verifyPasswordIllegality(password):
    #TODO 逻辑需调整
    return True

def getTaskListOfUser(user: UserModel, jsonify=False):
    if jsonify:
        return [task.getJson() for task in user.tasks]
    return UserModel.tasks
def getIssuedListOfUser(user: UserModel, jsonify=False):
    if jsonify:
        return [task.getJson() for task in user.issued]
    return UserModel.issued


def getUsersBy(**kwargs):
    return UserModel.query.filter_by(**kwargs)

def getAllUsers(jsonify=False):
    if jsonify:
        return [user.getJson() for user in UserModel.query.all()]
    return UserModel.query.all()

def getUserByEmail(email):
    return UserModel.find_by_security_mail(email)

def getAllTasks(jsonify=False):
    if jsonify:
        return [task.getJson() for task in TaskModel.query.all()]
    return TaskModel.query.all()

def SearchXxxBy(Xxx, **kwargs):
    query = Xxx.query
    for key, value in kwargs.items():
        query = query.filter(getattr(Xxx, key).like(f'%{value}%'))
    return query.all()

def SearchUsersBy(**kwargs):
    return SearchXxxBy(UserModel, **kwargs)

def SearchTaskBy(**kwargs):
    return SearchXxxBy(TaskModel, **kwargs)

def getXxxsBy(Xxx, **kwargs):
    return Xxx.query.filter_by(**kwargs)

def getTasksBy(**kwargs):
    return getXxxsBy(TaskModel, **kwargs)