class TodoNotFoundError(Exception):
    pass


class TodoPermissionError(Exception):
    pass


class TodoInactiveError(Exception):
    pass


class TodoExpiredError(Exception):
    pass


class TodoAlreadyCompletedError(Exception):
    pass


class InvalidTodoConfigurationError(Exception):
    pass
