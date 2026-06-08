from enum import Enum

class UserTitle(Enum):
    Mr = "Mr"
    Ms = "Ms"
    Dr = "Dr"
    Mrs = "Mrs"

class UserRole(Enum):
    ADMIN = "ADMIN"
    SUPERADMIN = "SUPERADMIN"
    USER = "USER"
    CANDIDATE = "CANDIDATE"
    DIPLOMATE = "DIPLOMATE"

ROLE_HIERARCHY = {
    "SUPERADMIN" : 1,
    "ADMIN" : 2,
    "USER" : 3,
    "CANDIDATE" : 4,
    "DIPLOMATE" : 5
}

class UserExaminationStatus(Enum):
    PENDING = "PENDING"
    SCHEDULED = "SCHEDULED"
    COMPLETED = "COMPLETED"

class ExaminationType(Enum):
    ASSESSMENT = "ASSESSMENT"
    REASSESSMENT = "REASSESSMENT"

class MocStatus(Enum):
    ACTIVE = "ACTIVE"
    WITHDRAWN = "WITHDRAWN"
    INCOMPLETE = "INCOMPLETE"
    PUNCTUAL = "PUNCTUAL"
    DELAYED = "DELAYED"
    DANGEROUSLY_DELAYED = "DANGEROUSLY_DELAYED"

class CycleStatus(Enum):
    ACTIVE = "ACTIVE"
    INCOMPLETE = "INCOMPLETE"
    PUNCTUAL = "PUNCTUAL"
    DELAYED = "DELAYED"
    DANGEROUSLY_DELAYED = "DANGEROUSLY_DELAYED"

class CertificationStatus(Enum):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    LOST = "LOST"

class ProcessStatus(Enum):
    INCOMPLETE = "INCOMPLETE"
    COMPLETED = "COMPLETED"

class PaymentStatus(Enum):
    COMPLETED = "COMPLETED"
    PENDING = "PENDING"
    REFUNDED = "REFUNDED"