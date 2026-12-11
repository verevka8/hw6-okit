from collections import deque
from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ):
        self.server_auth_data: IAuthorizationSource | None = None
        self.server_accounts_data: IAccountDataSource | None = None
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if self.server_auth_data or self.server_accounts_data:
            raise OperationException(
                OperationResponse(OperationResponse.ALREADY_INITIATED)
            )
        if not auth_source or not data_source:
            raise OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def register(self, login: str | None, password: str | None) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            res = OperationResponse(OperationResponse.NULL_ARGUMENT)
            self.register_exception(OperationException(res))
            return None

        with self.accounts_lock:
            if login in self.active_accounts:
                res = OperationResponse(OperationResponse.ALREADY_INITIATED)
                self.register_exception(OperationException(res))
                return None
            res = self.call_register(login, encoded)
            return self._finish_auth(
                login,
                res,
                (
                    OperationResponse.CONNECTION_ERROR,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.INCORRECT_RESPONSE,
                    OperationResponse.ALREADY_LOGGED,
                ),
            )

    def login(self, login: str | None, password: str | None) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            res = OperationResponse(OperationResponse.NULL_ARGUMENT)
            self.register_exception(OperationException(res))
            return None

        with self.accounts_lock:
            active_account = self.active_accounts.get(login)
            if active_account is not None:
                res = OperationResponse(
                    OperationResponse.ALREADY_LOGGED, active_account.active_session
                )
                self.register_exception(OperationException(res))
                return None
            res = self.call_login(login, encoded)
            return self._finish_auth(
                login,
                res,
                (
                    OperationResponse.CONNECTION_ERROR,
                    OperationResponse.UNDEFINED_ERROR,
                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                    OperationResponse.INCORRECT_RESPONSE,
                    OperationResponse.ALREADY_LOGGED,
                ),
            )

    def _finish_auth(
        self, login: str, res: OperationResponse, error_codes: tuple[int, ...]
    ) -> Account | None:
        if res.code == OperationResponse.SUCCEED and isinstance(res.body, Account):
            self.active_accounts[login] = res.body
            return res.body
        if res.code not in error_codes:
            res = OperationResponse(OperationResponse.INCORRECT_RESPONSE, res)
        self.register_exception(OperationException(res))
        return None

    def _account_response(self, login: str, session: int) -> OperationResponse:
        account = Account(login)
        account.active_session = session
        account.init_data_storage(self.server_accounts_data)
        return OperationResponse(OperationResponse.SUCCEED, account)

    def call_register(self, login: str, password: str) -> OperationResponse:
        source = self.server_auth_data
        if source is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        res = source.register(login, password)
        if res.code in (
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.ALREADY_INITIATED,
        ):
            return res
        if res.code == OperationResponse.SUCCEED and isinstance(res.body, int):
            return self._account_response(login, res.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, res)

    def call_login(self, login: str, password: str) -> OperationResponse:
        source = self.server_auth_data
        if source is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        res = source.login(login, password)
        if res.code in (
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NO_USER_INCORRECT_PASSWORD,
            OperationResponse.ALREADY_LOGGED,
        ):
            return res
        if res.code == OperationResponse.SUCCEED and isinstance(res.body, int):
            return self._account_response(login, res.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, res)

    def call_logout(self, account: Account) -> OperationResponse:
        source = self.server_auth_data
        if source is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        session = account.get_active_session()
        if session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        res = source.logout(account.get_login(), session)
        if res.code in (
            OperationResponse.SUCCEED,
            OperationResponse.CONNECTION_ERROR,
            OperationResponse.UNDEFINED_ERROR,
            OperationResponse.NOT_LOGGED,
            OperationResponse.INCORRECT_SESSION,
        ):
            return res
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, res)

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            res = OperationResponse(OperationResponse.NULL_ARGUMENT)
            self.register_exception(OperationException(res))
            return False

        login = account.get_login()
        with self.accounts_lock:
            active_account = self.active_accounts.get(login)
            if active_account is None:
                self.register_exception(
                    OperationException(OperationResponse.NOT_LOGGED_RESPONSE)
                )
                return False
            res = self.call_logout(active_account)
            if res.code == OperationResponse.SUCCEED:
                del self.active_accounts[login]
                return True
            self.register_exception(OperationException(res))
            return False

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
