class DomainException(Exception):
    """Base domain exception"""


class NotFoundException(DomainException):
    pass


class ConflictException(DomainException):
    pass


class ValidationException(DomainException):
    pass
