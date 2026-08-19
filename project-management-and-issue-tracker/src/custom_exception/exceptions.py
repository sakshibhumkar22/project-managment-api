class AppException(Exception):
    def __init__(self, status_code:int, details: str):
        self.status_code=status_code
        self.details=details


class UserAlreadyExists(AppException):
    pass

class EmailAlreadyExists(AppException):
    pass

class UserNotFound(AppException):
    pass


class OrganizationAlreadyExists(AppException):
    pass

class OrganizationNotfound(AppException):
    pass

class OrganizationMemberNotFound(AppException):
    pass

class OrganizationMemberAlreadyExists(AppException):
    pass

class WorkspaceAlreadyExists(AppException):
    pass

class WorkspaceDoesNotExists(AppException):
    pass

class ProjectAlreadyExists(AppException):
    pass

class ProjectNotFound(AppException):
    pass

class ProjectMemberNotFound(AppException):
    pass

class ProjectMemberAlreadyExists(AppException):
    pass

class BoardNotFound(AppException):
    pass

class BoardAlraedyExists(AppException):
    pass

class BoardColumnNotFound(AppException):
    pass

class BoardColumnAlreadyExists(AppException):
    pass

class SprintNotFound(AppException):
    pass

class SprintAlreadyExists(AppException):
    pass

class LabelNotFound(AppException):
    pass

class LabelAlreadyExists(AppException):
    pass

class IssueNotFound(AppException):
    pass

class IssueLinkAlreadyExists(AppException):
    pass

class IssueLinkNotFound(AppException):
    pass

class CommentNotFound(AppException):
    pass




