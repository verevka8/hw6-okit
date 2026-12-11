# Фактическая часть отчета

## Black

`python -m black --check --diff src`

Код возврата **123**

    --- src/ru/hse/IAuthorizationSource.py	2026-12-11 19:13:29.084415+00:00
    +++ src/ru/hse/IAuthorizationSource.py	2026-12-11 19:13:57.587386+00:00
    @@ -16,6 +16,6 @@
         def logout(self, login: str, active_session: int) -> OperationResponse:
             pass
 
         @abstractmethod
         def ping(self, host: str, retry_count: int) -> bool:
    -        pass
    \ No newline at end of file
    +        pass
    would reformat src/ru/hse/IAuthorizationSource.py
    --- src/ru/hse/IAccountDataSource.py	2026-12-11 19:13:29.084348+00:00
    +++ src/ru/hse/IAccountDataSource.py	2026-12-11 19:13:57.591183+00:00
    @@ -12,6 +12,6 @@
         def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
             pass
 
         @abstractmethod
         def get_balance(self, login: str, session: int) -> OperationResponse:
    -        pass
    \ No newline at end of file
    +        pass
    would reformat src/ru/hse/IAccountDataSource.py
    --- src/ru/hse/OperationException.py	2026-12-11 19:13:29.084483+00:00
    +++ src/ru/hse/OperationException.py	2026-12-11 19:13:57.597734+00:00
    @@ -4,6 +4,6 @@
 
         def to_result_string(self):
             return self.response.to_result_string()
 
         def __str__(self):
    -        return str(self.response)
    \ No newline at end of file
    +        return str(self.response)
    would reformat src/ru/hse/OperationException.py
    --- src/ru/hse/OperationResponse.py	2026-12-11 19:13:29.084563+00:00
    +++ src/ru/hse/OperationResponse.py	2026-12-11 19:13:57.613367+00:00
    @@ -51,22 +51,24 @@
                 else:
                     sb += "|2|" + self._response_to_string(self.body)
             return sb
 
         @classmethod
    -    def from_string(cls, string: str) -> 'OperationResponse':
    +    def from_string(cls, string: str) -> "OperationResponse":
             ind = string.find("|")
             try:
                 if ind > -1:
                     code = int(string[:ind])
    -                string = string[ind+1:]
    +                string = string[ind + 1 :]
                     ind = string.find("|")
                     mode = int(string[:ind])
                     if mode == 1:
    -                    return OperationResponse(code, string[ind+1:])
    +                    return OperationResponse(code, string[ind + 1 :])
                     elif mode == 2:
    -                    return OperationResponse(code, cls._response_from_string(string[ind+1:]))
    +                    return OperationResponse(
    +                        code, cls._response_from_string(string[ind + 1 :])
    +                    )
                     elif mode == 3:
                         return OperationResponse(code, cls.from_string(string[ind + 1 :]))
                     elif False:
                         return 42
 
    @@ -90,11 +92,11 @@
                 cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
                 cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
                 cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
                 cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
                 cls.NULL_ARGUMENT: "Null argument is prohibited",
    -            cls.CONNECTION_ERROR: "No connection to server"
    +            cls.CONNECTION_ERROR: "No connection to server",
             }
             return messages.get(code, f"CODE_{code}")
 
         def __str__(self) -> str:
             sb = self.code_to_error_message(self.code)
    @@ -105,11 +107,11 @@
 
         @staticmethod
         def _response_to_string(obj: Any) -> str:
             try:
                 serialized = pickle.dumps(obj)
    -            return base64.b64encode(serialized).decode('utf-8')
    +            return base64.b64encode(serialized).decode("utf-8")
             except Exception as e:
                 raise RuntimeError(f"Serialization error: {e}")
 
         def helper_function():
             main_answer = 42
    @@ -124,17 +126,38 @@
                 java_obj = load(file_like)
                 return java_obj.value
             except Exception as e:
                 raise RuntimeError(f"Deserialization error: {e}")
 
    +
     # Инициализация статических экземпляров после определения класса
    -OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
    -OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
    -OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
    -OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
    -OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
    +OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(
    +    OperationResponse.ALREADY_LOGGED, None
    +)
    +OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(
    +    OperationResponse.NO_USER_INCORRECT_PASSWORD, None
    +)
    +OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(
    +    OperationResponse.UNDEFINED_ERROR, None
    +)
    +OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(
    +    OperationResponse.NOT_LOGGED, None
    +)
    +OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    +    OperationResponse.INCORRECT_SESSION, None
    +)
     OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
    -OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
    -OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
    -OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
    -OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
    -OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
    \ No newline at end of file
    +OperationResponse.NO_MONEY_RESPONSE = OperationResponse(
    +    OperationResponse.NO_MONEY, None
    +)
    +OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(
    +    OperationResponse.ENCODING_ERROR, None
    +)
    +OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
    +    OperationResponse.ALREADY_INITIATED, None
    +)
    +OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
    +    OperationResponse.NULL_ARGUMENT, None
    +)
    +OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    +    OperationResponse.CONNECTION_ERROR, None
    +)
    would reformat src/ru/hse/OperationResponse.py
    --- src/ru/hse/Account.py	2026-12-11 19:13:29.083664+00:00
    +++ src/ru/hse/Account.py	2026-12-11 19:13:57.624383+00:00
    @@ -86,6 +86,6 @@
                     return OperationResponse(OperationResponse.SUCCEED, response.body)
 
             return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
 
         def init_data_storage(self, accounts_data):
    -        self.storage = accounts_data
    \ No newline at end of file
    +        self.storage = accounts_data
    would reformat src/ru/hse/Account.py
    --- src/ru/hse/client/Client.py	2026-12-11 19:13:29.084079+00:00
    +++ src/ru/hse/client/Client.py	2026-12-11 19:13:57.627847+00:00
    @@ -24,11 +24,11 @@
                 for oe in exs:
                     if oe.response.code in [
                         OperationResponse.NULL_ARGUMENT,
                         OperationResponse.ALREADY_INITIATED,
                         OperationResponse.UNDEFINED_ERROR,
    -                    OperationResponse.CONNECTION_ERROR
    +                    OperationResponse.CONNECTION_ERROR,
                     ]:
                         raise oe
                     else:
                         print(oe)
             return account
    @@ -42,11 +42,11 @@
                     if oe.response.code in [
                         OperationResponse.NULL_ARGUMENT,
                         OperationResponse.UNDEFINED_ERROR,
                         OperationResponse.CONNECTION_ERROR,
                         OperationResponse.ALREADY_LOGGED,
    -                    OperationResponse.NO_USER_INCORRECT_PASSWORD
    +                    OperationResponse.NO_USER_INCORRECT_PASSWORD,
                     ]:
                         raise oe
                     else:
                         print(oe)
             return account
    @@ -60,11 +60,11 @@
                     if oe.response.code in [
                         OperationResponse.UNDEFINED_ERROR,
                         OperationResponse.NULL_ARGUMENT,
                         OperationResponse.NOT_LOGGED,
                         OperationResponse.INCORRECT_SESSION,
    -                    OperationResponse.CONNECTION_ERROR
    +                    OperationResponse.CONNECTION_ERROR,
                     ]:
                         raise oe
                     else:
                         print(oe)
             return result
    @@ -76,28 +76,28 @@
                 return response.body
             if response.code == OperationResponse.INCORRECT_RESPONSE:
                 print(response)
             else:
                 raise OperationException(response)
    -        return float('nan')
    +        return float("nan")
 
         @staticmethod
         def withdraw(account, amount):
             response = account.withdraw(amount)
             if response.code == OperationResponse.SUCCEED:
                 return response.body
             if response.code == OperationResponse.INCORRECT_RESPONSE:
                 print(response)
             else:
                 raise OperationException(response)
    -        return float('nan')
    +        return float("nan")
 
         @staticmethod
         def deposit(account, amount):
             response = account.deposit(amount)
             if response.code == OperationResponse.SUCCEED:
                 return response.body
             if response.code == OperationResponse.INCORRECT_RESPONSE:
                 print(response)
             else:
                 raise OperationException(response)
    -        return float('nan')
    \ No newline at end of file
    +        return float("nan")
    would reformat src/ru/hse/client/Client.py
    --- src/ru/hse/client/ApiClient.py	2026-12-11 19:13:29.084005+00:00
    +++ src/ru/hse/client/ApiClient.py	2026-12-11 19:13:57.638588+00:00
    @@ -7,46 +7,38 @@
     from ru.hse.IAccountDataSource import IAccountDataSource
     from ru.hse.IAuthorizationSource import IAuthorizationSource
     from ru.hse.OperationResponse import OperationResponse
 
 
    -class ApiClient (IAccountDataSource, IAuthorizationSource):
    +class ApiClient(IAccountDataSource, IAuthorizationSource):
         def __init__(self, url):
             self.connection_uri = url
 
         def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
             # Формируем JSON-тело запроса (используем словарь для гарантии корректности)
    -        json_body = {
    -            "login": login,
    -            "session": session,
    -            "amount": balance
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": session, "amount": balance}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
                     f"{self.connection_uri}/account/withdraw",
                     json=json_body,
    -                headers=headers
    +                headers=headers,
                 )
                 response.raise_for_status()
                 if timeout == -999:
                     import time
    +
                     time.sleep("5")
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
    -
         def deposit(self, login, session, amount):
    -        json_body = {
    -            "login": login,
    -            "session": session,
    -            "amount": amount
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": session, "amount": amount}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
                     f"{self.connection_uri}/account/deposit",
                     json=json_body,
                     headers=headers,
    @@ -58,79 +50,71 @@
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
         def get_balance(self, login, session):
    -        json_body = {
    -            "login": login,
    -            "session": session
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": session}
    +        headers = {"Content-Type": "application/json"}
             try:
    -            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
    +            response = requests.post(
    +                f"{self.connection_uri}/account/balance",
    +                json=json_body,
    +                headers=headers,
    +            )
                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
         def register(self, login: str, password: str) -> OperationResponse:
             data = {"login": login, "password": password}
    -        headers = {'Content-Type': 'application/json'}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
    -                f"{self.connection_uri}/register",
    -                json=data,
    -                headers=headers
    +                f"{self.connection_uri}/register", json=data, headers=headers
                 )
                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
         def ping_server(self, host: str):
             return subprocess.Popen(f"ping -1 {host}", shell=True)
    -    
    +
         def ping(self, host: str, retry_count: int) -> bool:
             proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
             return proc.wait() == 0
 
         def login(self, login: str, password: str) -> OperationResponse:
             data = {"login": login, "password": password}
    -        headers = {'Content-Type': 'application/json'}
    +        headers = {"Content-Type": "application/json"}
 
             try:
                 response = requests.post(
    -                f"{self.connection_uri}/login",
    -                json=data,
    -                headers=headers
    +                f"{self.connection_uri}/login", json=data, headers=headers
                 )
 
                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
                 return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
 
         def logout(self, login, active_session):
    -        json_body = {
    -            "login": login,
    -            "session": active_session
    -        }
    -        headers = {'Content-Type': 'application/json'}
    +        json_body = {"login": login, "session": active_session}
    +        headers = {"Content-Type": "application/json"}
             try:
                 response = requests.post(
    -                f"{self.connection_uri}/account/logout",
    -                json=json_body,
    -                headers=headers
    +                f"{self.connection_uri}/account/logout", json=json_body, headers=headers
                 )
 
                 response.raise_for_status()
                 return OperationResponse.from_string(response.text)
             except requests.ConnectionError as ce:
                 return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
             except Exception as e:
    -            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
    \ No newline at end of file
    +            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(e))
    would reformat src/ru/hse/client/ApiClient.py
    error: cannot format src/ru/hse/client/AccountManager.py: cannot use --safe with this file; failed to parse source file AST: unindent does not match any outer indentation level (<unknown>, line 117)
    This could be caused by running Black with an older Python version that does not support new syntax used in your source file.

    Oh no! 💥 💔 💥
    7 files would be reformatted, 3 files would be left unchanged, 1 file would fail to reformat.

## Flake8

`python -m flake8 --extend-ignore=CCR001 src`

Код возврата **1**

    src/ru/hse/Account.py:1:1: F401 'string' imported but unused
    src/ru/hse/Account.py:15:13: F821 undefined name 'random'
    src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters)
    src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters)
    src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters)
    src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters)
    src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters)
    src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters)
    src/ru/hse/Account.py:91:37: W292 no newline at end of file
    src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters)
    src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters)
    src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file
    src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file
    src/ru/hse/OperationException.py:9:34: W292 no newline at end of file
    src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused
    src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused
    src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused
    src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused
    src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters)
    src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters)
    src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':'
    src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters)
    src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1
    src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters)
    src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters)
    src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters)
    src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters)
    src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters)
    src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters)
    src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters)
    src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters)
    src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters)
    src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters)
    src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters)
    src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file
    src/ru/hse/client/AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level
    src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused
    src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused
    src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters)
    src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters)
    src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout'
    src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2)
    src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters)
    src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace
    src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters)
    src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file
    src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters)
    src/ru/hse/client/Client.py:103:28: W292 no newline at end of file

## Когнитивная сложность

`python -m flake8 --select=CCR001 --max-cognitive-complexity=7 src`

Код возврата **1**

    src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7)
    src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7)
    src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7)
    src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7)

## Pyrefly

`python -m pyrefly check --config pyrefly.toml`

Код возврата **1**

     INFO Checking project configured at `pyrefly.toml`
    ERROR Could not find name `random` [unknown-name]
      --> src/ru/hse/Account.py:15:13
       |
    15 |         r = random.Random(hash(login))
       |             ^^^^^^
    ERROR Cannot set item in `list[None]` [unsupported-operation]
      --> src/ru/hse/Account.py:17:13
       |
    17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
       |             ^^^^^^^^^^^^^^^^^^^^
      No matching overload found for function `list.__setitem__` called with arguments: (int, str)
      Possible overloads:
        (key: SupportsIndex, value: None, /) -> None [closest match]
        (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
      Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
    ERROR Expected a callable, got `str` [not-callable]
       --> src/ru/hse/OperationResponse.py:103:20
        |
    103 |             return sb()
        |                    ^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:42:13
       |
    42 |             self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
       |             ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:48:17
       |
    48 |                 self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_INITIATED)))
       |                 ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `call_register` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:52:24
       |
    52 |             response = self.call_register(login, hashed)
       |                        ^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:63:25
       |
    63 |                         self.register_exception(OperationException(response))
       |                         ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:65:25
       |
    65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                         ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
      --> src/ru/hse/client/AccountManager.py:65:106
       |
    65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                                                                                                          ^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:70:13
       |
    70 |             self.register_exception(OperationException(OperationResponse(code=OperationResponse.NULL_ARGUMENT)))
       |             ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:76:17
       |
    76 | ...   self.register_exception(OperationException(OperationResponse(code=OperationResponse.ALREADY_LOGGED, body=active_account.active...
       |       ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `call_login` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:80:24
       |
    80 |             response = self.call_login(login, hashed)
       |                        ^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:92:25
       |
    92 |                         self.register_exception(OperationException(response))
       |                         ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute]
      --> src/ru/hse/client/AccountManager.py:94:25
       |
    94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                         ^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
      --> src/ru/hse/client/AccountManager.py:94:106
       |
    94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                                                                                                          ^^^^^^^^
    ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
      --> src/ru/hse/client/AccountManager.py:97:55
       |
    97 | def call_register(self, login: str, password: str) -> OperationResponse:
       |                                                       ^^^^^^^^^^^^^^^^^
    ERROR Parse error: unindent does not match any outer indentation level [parse-error]
       --> src/ru/hse/client/AccountManager.py:117:1
        |
    117 |     def call_login(self, login: str, password: str) -> OperationResponse:
        | ^^^^
    ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
       --> src/ru/hse/client/AccountManager.py:117:56
        |
    117 |     def call_login(self, login: str, password: str) -> OperationResponse:
        |                                                        ^^^^^^^^^^^^^^^^^
    ERROR Parse error: unindent does not match any outer indentation level [parse-error]
       --> src/ru/hse/client/AccountManager.py:138:1
        |
    138 |     def call_logout(self, account: Account) -> OperationResponse:
        | ^^^^
    ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return]
       --> src/ru/hse/client/AccountManager.py:138:48
        |
    138 |     def call_logout(self, account: Account) -> OperationResponse:
        |                                                ^^^^^^^^^^^^^^^^^
    ERROR Parse error: unindent does not match any outer indentation level [parse-error]
       --> src/ru/hse/client/AccountManager.py:153:5
        |
    153 |     def logout(self, account: Account) -> bool:
        |     ^
    ERROR Function declared to return `bool`, but one or more paths are missing an explicit `return` [bad-return]
       --> src/ru/hse/client/AccountManager.py:153:43
        |
    153 |     def logout(self, account: Account) -> bool:
        |                                           ^^^^
    ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
       --> src/ru/hse/client/AccountManager.py:174:63
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
       --> src/ru/hse/client/AccountManager.py:174:64
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                                ^^^^
    ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
       --> src/ru/hse/client/AccountManager.py:174:107
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                                                                           ^^^^
    ERROR Parse error: unindent does not match any outer indentation level [parse-error]
       --> src/ru/hse/client/AccountManager.py:177:1
        |
    177 |     def register_exception(self, exception: OperationException):
        | ^^^^
    ERROR Parse error: unindent does not match any outer indentation level [parse-error]
       --> src/ru/hse/client/AccountManager.py:181:5
        |
    181 |     def get_exceptions(self) -> Collection[OperationException]:
        |     ^
    ERROR Parse error: Expected dedent, found end of file [parse-error]
       --> src/ru/hse/client/AccountManager.py:184:1
        |
    184 |
        | ^
    ERROR Could not find name `timeout` [unknown-name]
      --> src/ru/hse/client/ApiClient.py:31:16
       |
    31 |             if timeout == -999:
       |                ^^^^^^^
    ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
      --> src/ru/hse/client/ApiClient.py:33:28
       |
    33 |                 time.sleep("5")
       |                            ^^^
      Protocol `SupportsIndex` requires attribute `__index__`
    ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
      --> src/ru/hse/client/ApiClient.py:41:9
       |
    41 |     def deposit(self, login, session, amount):
       |         ^^^^^^^
      Got parameter name `amount`, expected `balance`
    ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
      --> src/ru/hse/client/Client.py:20:20
       |
    20 |         size = len(self.account_manager.get_exceptions())
       |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
      --> src/ru/hse/client/Client.py:23:19
       |
    23 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
      --> src/ru/hse/client/Client.py:37:20
       |
    37 |         size = len(self.account_manager.get_exceptions())
       |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
      --> src/ru/hse/client/Client.py:40:19
       |
    40 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
      --> src/ru/hse/client/Client.py:55:20
       |
    55 |         size = len(self.account_manager.get_exceptions())
       |                    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `logout` [missing-attribute]
      --> src/ru/hse/client/Client.py:56:18
       |
    56 |         result = self.account_manager.logout(account)
       |                  ^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute]
      --> src/ru/hse/client/Client.py:58:19
       |
    58 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
     INFO 38 errors (4 warnings not shown, use `--min-severity=warn` to see them)

## Vulture

`python -m vulture src`

Код возврата **3**

    src/ru/hse/client/AccountManager.py:117: unindent does not match any outer indentation level at "def call_login(self, login: str, password: str) -> OperationResponse:"
    src/ru/hse/Account.py:2: unused import 'Optional' (90% confidence)
    src/ru/hse/Account.py:8: unused class 'Account' (60% confidence)
    src/ru/hse/Account.py:19: unused method 'get_login' (60% confidence)
    src/ru/hse/Account.py:22: unused method 'get_active_session' (60% confidence)
    src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
    src/ru/hse/Account.py:90: unused method 'init_data_storage' (60% confidence)
    src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
    src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
    src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
    src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
    src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
    src/ru/hse/OperationResponse.py:3: unused import 'Optional' (90% confidence)
    src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
    src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
    src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
    src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
    src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
    src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
    src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
    src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)

## Bandit

`python -m bandit -r src`

Код возврата **1**

    [main]	INFO	profile include tests: None
    [main]	INFO	profile exclude tests: None
    [main]	INFO	cli include tests: None
    [main]	INFO	cli exclude tests: None
    [main]	INFO	running on Python 3.13.9
    Run started:2026-12-11 19:13:58.459758+00:00

    Test results:
    >> Issue: [B311:blacklist] Standard pseudo-random generators are not suitable for security/cryptographic purposes.
       Severity: Low   Confidence: High
       CWE: CWE-330 (https://cwe.mitre.org/data/definitions/330.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_calls.html#b311-random
       Location: src/ru/hse/Account.py:15:12
    14	
    15	        r = random.Random(hash(login))
    16	        for i in range(len(self._private_key)):

    --------------------------------------------------
    >> Issue: [B403:blacklist] Consider possible security implications associated with pickle module.
       Severity: Low   Confidence: High
       CWE: CWE-502 (https://cwe.mitre.org/data/definitions/502.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_imports.html#b403-import-pickle
       Location: src/ru/hse/OperationResponse.py:2:0
    1	import base64
    2	import pickle
    3	from typing import Any, Optional, Union

    --------------------------------------------------
    >> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
       Severity: Low   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/blacklists/blacklist_imports.html#b404-import-subprocess
       Location: src/ru/hse/client/ApiClient.py:4:0
    3	
    4	import subprocess
    5	import requests

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:25:23
    24	        try:
    25	            response = requests.post(
    26	                f"{self.connection_uri}/account/withdraw",
    27	                json=json_body,
    28	                headers=headers
    29	            )
    30	            response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B501:request_with_no_cert_validation] Call to requests with verify=False disabling SSL certificate checks, security issue.
       Severity: High   Confidence: High
       CWE: CWE-295 (https://cwe.mitre.org/data/definitions/295.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b501_request_with_no_cert_validation.html
       Location: src/ru/hse/client/ApiClient.py:53:23
    52	                headers=headers,
    53	                verify=False,
    54	            )
    55	            response.raise_for_status()
    56	            return OperationResponse.from_string(response.text)
    57	        except requests.ConnectionError as ce:
    58	            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(ce))
    59	        except Exception as e:

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:49:23
    48	        try:
    49	            response = requests.post(
    50	                f"{self.connection_uri}/account/deposit",
    51	                json=json_body,
    52	                headers=headers,
    53	                verify=False,
    54	            )
    55	            response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:69:23
    68	        try:
    69	            response = requests.post(f"{self.connection_uri}/account/balance", json=json_body, headers=headers)
    70	            response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:81:23
    80	        try:
    81	            response = requests.post(
    82	                f"{self.connection_uri}/register",
    83	                json=data,
    84	                headers=headers
    85	            )
    86	            response.raise_for_status()

    --------------------------------------------------
    >> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
       Severity: High   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b602_subprocess_popen_with_shell_equals_true.html
       Location: src/ru/hse/client/ApiClient.py:94:15
    93	    def ping_server(self, host: str):
    94	        return subprocess.Popen(f"ping -1 {host}", shell=True)
    95	    

    --------------------------------------------------
    >> Issue: [B602:subprocess_popen_with_shell_equals_true] subprocess call with shell=True identified, security issue.
       Severity: High   Confidence: High
       CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b602_subprocess_popen_with_shell_equals_true.html
       Location: src/ru/hse/client/ApiClient.py:97:15
    96	    def ping(self, host: str, retry_count: int) -> bool:
    97	        proc = subprocess.Popen(f"ping -c 1 {host}", shell=True)
    98	        return proc.wait() == 0

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:105:23
    104	        try:
    105	            response = requests.post(
    106	                f"{self.connection_uri}/login",
    107	                json=data,
    108	                headers=headers
    109	            )
    110	

    --------------------------------------------------
    >> Issue: [B113:request_without_timeout] Call to requests without timeout
       Severity: Medium   Confidence: Low
       CWE: CWE-400 (https://cwe.mitre.org/data/definitions/400.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b113_request_without_timeout.html
       Location: src/ru/hse/client/ApiClient.py:125:23
    124	        try:
    125	            response = requests.post(
    126	                f"{self.connection_uri}/account/logout",
    127	                json=json_body,
    128	                headers=headers
    129	            )
    130	

    --------------------------------------------------

    Code scanned:
    	Total lines of code: 607
    	Total lines skipped (#nosec): 0
    	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

    Run metrics:
    	Total issues (by severity):
    		Undefined: 0
    		Low: 3
    		Medium: 6
    		High: 3
    	Total issues (by confidence):
    		Undefined: 0
    		Low: 6
    		Medium: 0
    		High: 6
    Files skipped (1):
    	src/ru/hse/client/AccountManager.py (syntax error while parsing AST from file)

## Pytest

`python -m pytest -q`

Код возврата **2**


    ==================================== ERRORS ====================================
    ________ ERROR collecting tests/ru/hse/client/TestServerClientSystem.py ________
    ../venv/lib/python3.13/site-packages/_pytest/python.py:520: in importtestmodule
        mod = import_path(
    ../venv/lib/python3.13/site-packages/_pytest/pathlib.py:584: in import_path
        importlib.import_module(module_name)
    /Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/importlib/__init__.py:88: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
    <frozen importlib._bootstrap>:1387: in _gcd_import
        ???
    <frozen importlib._bootstrap>:1360: in _find_and_load
        ???
    <frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
        ???
    <frozen importlib._bootstrap>:935: in _load_unlocked
        ???
    ../venv/lib/python3.13/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
        exec(co, module.__dict__)
    tests/ru/hse/client/TestServerClientSystem.py:9: in <module>
        from ru.hse.client.Client import Client
    src/ru/hse/client/Client.py:3: in <module>
        from ru.hse.client.AccountManager import AccountManager
    E     File "src/ru/hse/client/AccountManager.py", line 117
    E       def call_login(self, login: str, password: str) -> OperationResponse:
    E                                                                            ^
    E   IndentationError: unindent does not match any outer indentation level
    ___ ERROR collecting tests/ru/hse/client/TestServerlessAccountManagerAuth.py ___
    ../venv/lib/python3.13/site-packages/_pytest/python.py:520: in importtestmodule
        mod = import_path(
    ../venv/lib/python3.13/site-packages/_pytest/pathlib.py:584: in import_path
        importlib.import_module(module_name)
    /Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/importlib/__init__.py:88: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
    <frozen importlib._bootstrap>:1387: in _gcd_import
        ???
    <frozen importlib._bootstrap>:1360: in _find_and_load
        ???
    <frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
        ???
    <frozen importlib._bootstrap>:935: in _load_unlocked
        ???
    ../venv/lib/python3.13/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
        exec(co, module.__dict__)
    tests/ru/hse/client/TestServerlessAccountManagerAuth.py:6: in <module>
        from ru.hse.client.AccountManager import AccountManager
    E     File "src/ru/hse/client/AccountManager.py", line 117
    E       def call_login(self, login: str, password: str) -> OperationResponse:
    E                                                                            ^
    E   IndentationError: unindent does not match any outer indentation level
    _ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationAuth.py __
    ../venv/lib/python3.13/site-packages/_pytest/python.py:520: in importtestmodule
        mod = import_path(
    ../venv/lib/python3.13/site-packages/_pytest/pathlib.py:584: in import_path
        importlib.import_module(module_name)
    /Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/importlib/__init__.py:88: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
    <frozen importlib._bootstrap>:1387: in _gcd_import
        ???
    <frozen importlib._bootstrap>:1360: in _find_and_load
        ???
    <frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
        ???
    <frozen importlib._bootstrap>:935: in _load_unlocked
        ???
    ../venv/lib/python3.13/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
        exec(co, module.__dict__)
    tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:8: in <module>
        from ru.hse.client.AccountManager import AccountManager
    E     File "src/ru/hse/client/AccountManager.py", line 117
    E       def call_login(self, login: str, password: str) -> OperationResponse:
    E                                                                            ^
    E   IndentationError: unindent does not match any outer indentation level
    _ ERROR collecting tests/ru/hse/client/TestServerlessClientIntegrationData.py __
    ../venv/lib/python3.13/site-packages/_pytest/python.py:520: in importtestmodule
        mod = import_path(
    ../venv/lib/python3.13/site-packages/_pytest/pathlib.py:584: in import_path
        importlib.import_module(module_name)
    /Library/Frameworks/Python.framework/Versions/3.13/lib/python3.13/importlib/__init__.py:88: in import_module
        return _bootstrap._gcd_import(name[level:], package, level)
    <frozen importlib._bootstrap>:1387: in _gcd_import
        ???
    <frozen importlib._bootstrap>:1360: in _find_and_load
        ???
    <frozen importlib._bootstrap>:1331: in _find_and_load_unlocked
        ???
    <frozen importlib._bootstrap>:935: in _load_unlocked
        ???
    ../venv/lib/python3.13/site-packages/_pytest/assertion/rewrite.py:178: in exec_module
        exec(co, module.__dict__)
    tests/ru/hse/client/TestServerlessClientIntegrationData.py:6: in <module>
        from ru.hse.client.Client import Client
    src/ru/hse/client/Client.py:3: in <module>
        from ru.hse.client.AccountManager import AccountManager
    E     File "src/ru/hse/client/AccountManager.py", line 117
    E       def call_login(self, login: str, password: str) -> OperationResponse:
    E                                                                            ^
    E   IndentationError: unindent does not match any outer indentation level
    =========================== short test summary info ============================
    ERROR tests/ru/hse/client/TestServerClientSystem.py
    ERROR tests/ru/hse/client/TestServerlessAccountManagerAuth.py
    ERROR tests/ru/hse/client/TestServerlessClientIntegrationAuth.py
    ERROR tests/ru/hse/client/TestServerlessClientIntegrationData.py
    !!!!!!!!!!!!!!!!!!! Interrupted: 4 errors during collection !!!!!!!!!!!!!!!!!!!!
    4 errors in 0.16s

# Дополнительный прогон после исправления одного отступа

В копии исходников добавлен только отступ перед `call_register`. Так инструменты смогли разобрать `AccountManager.py` и показать замечания, за которыми раньше стояла синтаксическая ошибка

## Flake8

`python -m flake8 --extend-ignore=CCR001 src/ru/hse/client/AccountManager.py`

Код возврата **1**

    src/ru/hse/client/AccountManager.py:1:1: F401 'atexit' imported but unused
    src/ru/hse/client/AccountManager.py:2:1: F401 'threading' imported but unused
    src/ru/hse/client/AccountManager.py:4:1: F401 'collections' imported but unused
    src/ru/hse/client/AccountManager.py:5:1: F401 'typing.Dict' imported but unused
    src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3
    src/ru/hse/client/AccountManager.py:19:80: E501 line too long (93 > 79 characters)
    src/ru/hse/client/AccountManager.py:32:80: E501 line too long (87 > 79 characters)
    src/ru/hse/client/AccountManager.py:34:80: E501 line too long (97 > 79 characters)
    src/ru/hse/client/AccountManager.py:36:80: E501 line too long (93 > 79 characters)
    src/ru/hse/client/AccountManager.py:42:80: E501 line too long (112 > 79 characters)
    src/ru/hse/client/AccountManager.py:48:80: E501 line too long (120 > 79 characters)
    src/ru/hse/client/AccountManager.py:65:80: E501 line too long (115 > 79 characters)
    src/ru/hse/client/AccountManager.py:70:80: E501 line too long (112 > 79 characters)
    src/ru/hse/client/AccountManager.py:76:80: E501 line too long (153 > 79 characters)
    src/ru/hse/client/AccountManager.py:88:59: E225 missing whitespace around operator
    src/ru/hse/client/AccountManager.py:94:80: E501 line too long (115 > 79 characters)
    src/ru/hse/client/AccountManager.py:102:80: E501 line too long (82 > 79 characters)
    src/ru/hse/client/AccountManager.py:106:80: E501 line too long (86 > 79 characters)
    src/ru/hse/client/AccountManager.py:114:80: E501 line too long (102 > 79 characters)
    src/ru/hse/client/AccountManager.py:115:80: E501 line too long (90 > 79 characters)
    src/ru/hse/client/AccountManager.py:126:80: E501 line too long (86 > 79 characters)
    src/ru/hse/client/AccountManager.py:135:80: E501 line too long (102 > 79 characters)
    src/ru/hse/client/AccountManager.py:136:80: E501 line too long (90 > 79 characters)
    src/ru/hse/client/AccountManager.py:142:80: E501 line too long (98 > 79 characters)
    src/ru/hse/client/AccountManager.py:151:80: E501 line too long (98 > 79 characters)
    src/ru/hse/client/AccountManager.py:155:80: E501 line too long (112 > 79 characters)
    src/ru/hse/client/AccountManager.py:159:80: E501 line too long (109 > 79 characters)
    src/ru/hse/client/AccountManager.py:174:80: E501 line too long (121 > 79 characters)
    src/ru/hse/client/AccountManager.py:183:80: E501 line too long (84 > 79 characters)

## Когнитивная сложность

`python -m flake8 --select=CCR001 --max-cognitive-complexity=7 src/ru/hse/client/AccountManager.py`

Код возврата **0**

    (нет вывода)

## Pyrefly

`python -m pyrefly check --config pyrefly.toml --min-severity=warn`

Код возврата **1**

     INFO Checking project configured at `pyrefly.toml`
    ERROR Could not find name `random` [unknown-name]
      --> src/ru/hse/Account.py:15:13
       |
    15 |         r = random.Random(hash(login))
       |             ^^^^^^
    ERROR Cannot set item in `list[None]` [unsupported-operation]
      --> src/ru/hse/Account.py:17:13
       |
    17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
       |             ^^^^^^^^^^^^^^^^^^^^
      No matching overload found for function `list.__setitem__` called with arguments: (int, str)
      Possible overloads:
        (key: SupportsIndex, value: None, /) -> None [closest match]
        (key: slice[SupportsIndex | None, SupportsIndex | None, SupportsIndex | None], value: Iterable[None], /) -> None
      Argument `str` is not assignable to parameter `value` with type `None` in function `list.__setitem__`
     WARN This code is unreachable [unreachable]
      --> src/ru/hse/Account.py:60:13
       |
    60 |             return 42
       |             ^^^^^^^^^
     WARN This code is unreachable [unreachable]
      --> src/ru/hse/OperationResponse.py:71:21
       |
    71 |                     return 42
       |                     ^^^^^^^^^
    ERROR Expected a callable, got `str` [not-callable]
       --> src/ru/hse/OperationResponse.py:103:20
        |
    103 |             return sb()
        |                    ^^
     WARN This code is unreachable [unreachable]
       --> src/ru/hse/OperationResponse.py:117:9
        |
    117 |         print("Answer to the main question is 42.")
        |         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
      --> src/ru/hse/client/AccountManager.py:52:50
       |
    52 |             response = self.call_register(login, hashed)
       |                                                  ^^^^^^
      The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
    ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
      --> src/ru/hse/client/AccountManager.py:65:106
       |
    65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                                                                                                          ^^^^^^^^
    ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
      --> src/ru/hse/client/AccountManager.py:80:47
       |
    80 |             response = self.call_login(login, hashed)
       |                                               ^^^^^^
      The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
    ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
      --> src/ru/hse/client/AccountManager.py:94:106
       |
    94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
       |                                                                                                          ^^^^^^^^
    ERROR Argument `Unknown | None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
       --> src/ru/hse/client/AccountManager.py:142:70
        |
    142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
        |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      The declared type does not allow `None`. Consider narrowing the value with an `is not None` check.
    ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
       --> src/ru/hse/client/AccountManager.py:174:63
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
       --> src/ru/hse/client/AccountManager.py:174:64
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                                ^^^^
    ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
       --> src/ru/hse/client/AccountManager.py:174:107
        |
    174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
        |                                                                                                           ^^^^
    ERROR Could not find name `timeout` [unknown-name]
      --> src/ru/hse/client/ApiClient.py:31:16
       |
    31 |             if timeout == -999:
       |                ^^^^^^^
    ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex | float` in function `time.sleep` [bad-argument-type]
      --> src/ru/hse/client/ApiClient.py:33:28
       |
    33 |                 time.sleep("5")
       |                            ^^^
      Protocol `SupportsIndex` requires attribute `__index__`
    ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name]
      --> src/ru/hse/client/ApiClient.py:41:9
       |
    41 |     def deposit(self, login, session, amount):
       |         ^^^^^^^
      Got parameter name `amount`, expected `balance`
    ERROR Cannot index into `Collection[OperationException]` [bad-index]
      --> src/ru/hse/client/Client.py:23:19
       |
    23 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      Object of class `Collection` has no attribute `__getitem__`
    ERROR Cannot index into `Collection[OperationException]` [bad-index]
      --> src/ru/hse/client/Client.py:40:19
       |
    40 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      Object of class `Collection` has no attribute `__getitem__`
    ERROR Cannot index into `Collection[OperationException]` [bad-index]
      --> src/ru/hse/client/Client.py:58:19
       |
    58 |             exs = self.account_manager.get_exceptions()[size:]
       |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      Object of class `Collection` has no attribute `__getitem__`
     INFO 20 diagnostics

## Vulture

`python -m vulture src`

Код возврата **3**

    src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence)
    src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence)
    src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence)
    src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence)
    src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence)
    src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence)
    src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence)
    src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
    src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence)
    src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence)
    src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence)
    src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence)
    src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence)
    src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence)
    src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence)
    src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence)
    src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence)
    src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence)
    src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence)

## Bandit

`python -m bandit src/ru/hse/client/AccountManager.py`

Код возврата **1**

    [main]	INFO	profile include tests: None
    [main]	INFO	profile exclude tests: None
    [main]	INFO	cli include tests: None
    [main]	INFO	cli exclude tests: None
    [main]	INFO	running on Python 3.13.9
    Run started:2026-12-11 19:13:59.110634+00:00

    Test results:
    >> Issue: [B107:hardcoded_password_default] Possible hardcoded password: ''
       Severity: Low   Confidence: Medium
       CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b107_hardcoded_password_default.html
       Location: ./src/ru/hse/client/AccountManager.py:29:4
    28	    @staticmethod
    29	    def get_encoded_password(password: str = "") -> Optional[str]:
    30	        return f"encoded_{password}" if password else None
    31	

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
       Location: ./src/ru/hse/client/AccountManager.py:98:8
    97	    def call_register(self, login: str, password: str) -> OperationResponse:
    98	        assert self.server_auth_data is not None
    99	        response = self.server_auth_data.register(login, password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
       Location: ./src/ru/hse/client/AccountManager.py:118:8
    117	    def call_login(self, login: str, password: str) -> OperationResponse:
    118	        assert self.server_auth_data is not None
    119	        response = self.server_auth_data.login(login, password)

    --------------------------------------------------
    >> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
       Severity: Low   Confidence: High
       CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
       More Info: https://bandit.readthedocs.io/en/1.9.2/plugins/b101_assert_used.html
       Location: ./src/ru/hse/client/AccountManager.py:139:8
    138	    def call_logout(self, account: Account) -> OperationResponse:
    139	        assert self.server_auth_data is not None
    140	        if not account.get_active_session():

    --------------------------------------------------

    Code scanned:
    	Total lines of code: 165
    	Total lines skipped (#nosec): 0
    	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

    Run metrics:
    	Total issues (by severity):
    		Undefined: 0
    		Low: 4
    		Medium: 0
    		High: 0
    	Total issues (by confidence):
    		Undefined: 0
    		Low: 0
    		Medium: 1
    		High: 3
    Files skipped (0):
