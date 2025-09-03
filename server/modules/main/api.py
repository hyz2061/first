from flask import render_template, redirect, url_for, request
from flask_login import login_required, current_user, login_user
from flask import Blueprint
from response import StatusMessage, JsonResponse
from . import services
from extension import db, DEBUG

blueprint = Blueprint("v1", __name__, template_folder="templates", static_folder="static", url_prefix="/api/v1")

@blueprint.route("/tasks_of")
@login_required
def tasks_of():
    if not current_user.is_authenticated:
        return "没登录"
    return JsonResponse.create(StatusMessage.Success, services.getTaskListOfUser(current_user, True))


@blueprint.route("issue_task", methods=["POST"])
@login_required
def issue_task():
    if not current_user.is_authenticated:
        return JsonResponse.create(StatusMessage.Error, message="用户未登录")
    if request.method == "POST":
        title = request.form.get("title")
        profile = request.form.get("profile")
        requirement = request.form.get("requirement")
        deadline = request.form.get("deadline")
        reward = request.form.get("reward", type=int)
        mention = request.form.get("mention")
        
        if not services.isIdExisted(mention):
            return JsonResponse.create(StatusMessage.Error, message="用户不存在")
        if not (title and profile and requirement and deadline):
            return JsonResponse.create(StatusMessage.Error)
        if reward < 0:
            return JsonResponse.create(StatusMessage.Error)
        print("创建任务")
        services.create_task(title, profile, requirement, deadline, reward,
                             services.getUsersBy(id=mention)[0], services.getUsersBy(id=current_user.get_id())[0])
        return JsonResponse.create(StatusMessage.Success)

@blueprint.route("/search_users")
@login_required
def search_users():
    query = request.args.get('query', '')
    users = services.SearchUsersBy(nickname=query)
    return JsonResponse.create(StatusMessage.Success,[user.getJson() for user in users])

@blueprint.route("/get_task_info")
def getTaskInfo():
    ...