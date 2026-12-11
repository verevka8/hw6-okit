from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def withdraw(self, amount: float) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        res = storage.withdraw(self.login, session, amount)
        if res.code == OperationResponse.INCORRECT_SESSION:
            return OperationResponse.INCORRECT_SESSION_RESPONSE
        if res.code == OperationResponse.NO_MONEY and isinstance(res.body, float):
            return OperationResponse(OperationResponse.NO_MONEY, res.body)
        return self._money_response(res)

    def deposit(self, amount: float) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        return self._money_response(storage.deposit(self.login, session, amount))

    def get_balance(self) -> OperationResponse:
        storage, session = self.storage, self.active_session
        if storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        res = storage.get_balance(self.login, session)
        if res.code == OperationResponse.INCORRECT_SESSION:
            return OperationResponse(OperationResponse.INCORRECT_SESSION)
        return self._money_response(res)

    @staticmethod
    def _money_response(res: OperationResponse) -> OperationResponse:
        if res.code == OperationResponse.CONNECTION_ERROR:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if res.code == OperationResponse.NOT_LOGGED:
            return OperationResponse.NOT_LOGGED_RESPONSE
        if res.code == OperationResponse.UNDEFINED_ERROR:
            return res
        if res.code == OperationResponse.SUCCEED and isinstance(res.body, float):
            return OperationResponse(OperationResponse.SUCCEED, res.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, res)

    def init_data_storage(self, accounts_data: IAccountDataSource | None) -> None:
        self.storage = accounts_data
