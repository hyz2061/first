class StatusMessage:
    """响应状态码和响应消息"""
    #! 基本
    Success = (200, "成功")
    Error = (400, "错误")
    IllegalCharacter = (400, "非法字符")

    #! 注册
    #* 用户名
    UsernameNotAlphaAndNumber = (400, "用户名只能包含英文, 数字")
    UsernameHasBeenOccupied = (400, "用户名已存在")
    UsernameIsInvalid = (400, "无效用户名")
    #* 安全邮箱
    SecurityEmailHasBeenOccupied = (400, "安全邮箱已占用")
    MailAddressFormatIsIllegal = (400, "邮箱地址格式不合法")
    MailAddressIsNotExisted = (400, "邮箱不存在")
    MailAddressIsEmpty = (400, "邮箱地址是空的")
    MailAddressHasBeenOccupied = (400, "邮箱地址已占用")
    #* 密码
    PasswordFormatInvalid = (400, "密码格式无效")
    PasswordTooWeak = (400, "密码强度太弱")
    PasswordIsEmpty = (400, "密码是空的")
    PasswordIsNotMatch = (400, "密码错误")

    #* 注册
    RegisterSucceed = (200, "注册成功")

    #* 登录
    SignInSucceed = (200, "登录成功")
class JsonResponse:

    @staticmethod
    def success(data={}):
        return JsonResponse.create(True, StatusMessage.Success, data)
    
    @staticmethod
    def error(data={}):
        return JsonResponse.create(False, StatusMessage.Error, data)

    @staticmethod
    def create(status, data={}, message=None):
        return {
            "code": status[0],
            "message": message or status[1],
            "data": data
        }