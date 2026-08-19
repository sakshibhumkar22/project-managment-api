from enum import Enum 

class OrganizationMemberRole(str, Enum):
    OWNER="OWNER"
    ADMIN="ADMIN"
    MEMBER="MEMBER"
    VIEWER="VIEWER"


class ProjectMemberRole(str, Enum):
    PROJECT_ADMIN="PROJECT_ADMIN"
    DEVELOPER="user=Depends(required_roles(['PROJECT_ADMIN']))"
    TESTER="TESTER"
    REPORTER="REPORTER"
    VIEWER="VIEWER"


class ProjectTypeEnum(str, Enum):
    SOFTWARE="SOFTWARE"
    BUSINESS="BUSINESS"
    SERVICE_DESK="SERVICE_DESK"


class VisiblityEnum(str, Enum):
    PRIVATE="PRIVATE"
    INTERNAL="INTERNAL"
    PUBLIC="PUBLIC"


class IssueTypeEnum(str, Enum):
    EPIC="EPIC"
    STORY="STORY"
    TASK="TASK"
    BUG="BUG"
    SUB_TASK="SUB_TASK"

class PriorityLevel(str, Enum):
    CRITICAL="CRITICAL"
    HIGH="HIGH"
    MEDIUM="MEDIUM"
    LOW="LOW"

class StatusEnum(str, Enum):
    TO_DO="TO_DO"
    IN_PROGRESS="IN_PROGRESS"
    CODE_REVIEW="CODE_REVIEW"
    TESTING="TESTING"
    DONE="DONE"


class BoardType(str,Enum):
    SCRUM="SCRUM"
    KANBAN="KANBAN"

class IssueLink(str, Enum):
     BLOCKS="BLOCKS"
     IS_BLOCKED_BY="IS_BLOCKED_BY"
     DUPLICATES="DUPLICATES"
     RELATES_TO="RELATES_TO"
     