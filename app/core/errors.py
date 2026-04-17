#собственные исключения приложения, которыми пользуются usecase и сервисы
class AppError(Exception):
    # база
    pass

class ConflictError(AppError):
    # занятость 
    pass

class UnauthorizedError(AppError):
    # ошибка авторизации 
    pass

class ForbiddenError(AppError):
    # запрет доступа 
    pass

class NotFoundError(AppError):
    # 404
    pass

class ExternalServiceError(AppError):
    # ошибка обращения
    pass