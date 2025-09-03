from flask import render_template, redirect, url_for, request
from flask_login import login_required, current_user, login_user, logout_user
from flask import Blueprint, make_response
from response import StatusMessage, JsonResponse
from . import services
from extension import db, DEBUG


def enable_cors(f):
    def wrapper(*args, **kwargs):
        # 执行路由函数
        resp = make_response(f(*args, **kwargs))

        # 添加 CORS 头
        resp.headers['Access-Control-Allow-Origin'] = 'http://localhost:5173'
        resp.headers['Access-Control-Allow-Methods'] = 'POST'
        resp.headers['Access-Control-Allow-Headers'] = 'Content-Type, Authorization'

        return resp

    # 保持原始函数的元数据
    wrapper.__name__ = f.__name__
    return wrapper


blueprint = Blueprint("main", __name__, template_folder="templates", static_folder="static", url_prefix="/")

@blueprint.route("/forget_password")
def foget_password():
    return render_template("forget_password.html")

@blueprint.route("/sign_out")
@login_required
def sign_out():
    logout_user()
    return JsonResponse.create(StatusMessage.Success)

@blueprint.route("/sign_in", methods=["POST"])
@enable_cors
def sign_in():
    if request.method == "POST":
        security_mail = request.form.get("email")
        
        # #* 验证邮箱合法性
        # if not services.verityMailAddressIllegality(security_mail):
        #     return JsonResponse.create(StatusMessage.MailAddressFormatIsIllegal)
        
        #* 验证邮箱存在性
        if not services.isSecurityMailExisted(security_mail):
            return JsonResponse.create(StatusMessage.MailAddressIsNotExisted)
        
        #* 检验密码
        password = request.form.get("password")
        if not password:
            return JsonResponse.create(StatusMessage.PasswordIsEmpty)

        #* 验证密码合法性
        if not services.verifySecurityMailAndPassword(security_mail, password):
            return JsonResponse.create(StatusMessage.PasswordIsNotMatch)
        
        remember = request.form.get("remember", type=bool)
        


        login_user(services.UserModel.find_by_security_mail(security_mail), remember=remember)
        return JsonResponse.create(StatusMessage.Success)

@blueprint.route("/sign_up", methods=["POST"])
def sign_up():
    if request.method == "GET":
        return render_template("sign_up.html")
    if request.method == "POST":
        security_mail = request.form.get("email")
        # 邮箱地址为空
        if not security_mail:
            return JsonResponse.create(StatusMessage.MailAddressIsEmpty)
        
        # 邮箱格式不合法
        if not services.verityMailAddressIllegality(security_mail):
            return JsonResponse.create(StatusMessage.MailAddressFormatIsIllegal)

        # 邮箱被占用了
        if services.isSecurityMailExisted(security_mail):
            return JsonResponse.create(StatusMessage.MailAddressHasBeenOccupied)
        
        password = request.form.get("password")

        # 密码是空的
        if not password:
            return JsonResponse.create(StatusMessage.PasswordIsEmpty)
        
        # 密码格式不合法
        if not services.verifyPasswordIllegality(password):
            return JsonResponse.create(StatusMessage.PasswordFormatInvalid)
        
        # 密码强度太弱
        if not services.isStrengthOfPasswordQulified(password):
            return JsonResponse.create(StatusMessage.PasswordTooWeak)
        
        services.create_user(security_mail, password)
        # return redirect(url_for("auth.sign_in"))
        return JsonResponse.create(StatusMessage.RegisterSucceed)

@blueprint.route("/issue_succeed")
@login_required
def issue_succeed():
    return render_template("issue_succeed.html")

@blueprint.route("/me")
@login_required
def about_me():
    user = services.getUsersBy(id=current_user.get_id())[0]
    return render_template("me.html", user=user)

if DEBUG:
    @blueprint.route("/all_users")
    def all_users():
        return JsonResponse.create(StatusMessage.Success, [user.getJson() for user in services.getAllUsers()])
    
    @blueprint.route("/all_tasks_of", methods=["GET", "POST"])
    def all_task_of():
        if request.method == "GET":
            return JsonResponse.create(StatusMessage.Success, [task.getJson() for task in services.getAllTasks()])

        if request.method == "POST":
            email = request.form.get("email")
            if not email:
                return JsonResponse.create(StatusMessage.PasswordIsEmpty)
            if not services.isSecurityMailExisted(email):
                return JsonResponse.create(StatusMessage.MailAddressIsNotExisted)
            return JsonResponse.create(StatusMessage.Success, [task.getJson() for task in services.getTaskListOfUser(services.getUserByEmail(email))])


@blueprint.route("/progress")
@login_required
def task_progress():
    user = services.getUsersBy(id=current_user.get_id())[0]
    return render_template("apply_progress.html", user=user)

@blueprint.route("/tasks_list")
@login_required
def task_list():
    user = services.getUsersBy(id=current_user.get_id())[0]
    tasks = services.getTaskListOfUser(user, True)
    return render_template("task_list.html", task_list=tasks, user=user)



@blueprint.route("/get_task_detail/<task_id>")
def get_task_detail(task_id):
    if not task_id:
        return "task id呢?"
    task = services.getTasksBy(id=task_id)
    if not task:
        return "没有这个任务"
    
    return ""