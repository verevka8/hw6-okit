import base64
import json
from io import BytesIO
from typing import ClassVar

from javaobj import load


class OperationResponse:
    # Константы кодов
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: ClassVar["OperationResponse"]
    INCORRECT_SESSION_RESPONSE: ClassVar["OperationResponse"]
    CONNECTION_ERROR_RESPONSE: ClassVar["OperationResponse"]

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        code = str(self.code)
        body = self.body
        if body is None:
            return code
        if isinstance(body, str):
            return f"{code}|1|{body}"
        if isinstance(body, OperationResponse):
            return f"{code}|3|{body.to_result_string()}"
        # Режим 2 остается за Java-сериализацией ответов сервера.
        try:
            return f"{code}|4|{json.dumps(body)}"
        except (TypeError, ValueError) as exc:
            raise RuntimeError(f"Serialization error: {exc}") from exc

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        try:
            parts = string.split("|", 2)
            if len(parts) == 1:
                code = int(parts[0])
                if code >= 0:
                    return cls(code)
            elif len(parts) == 3:
                code, mode, body = parts
                return cls(int(code), cls._parse_body(int(mode), body))
        except (ValueError, RuntimeError):
            return cls(cls.UNDEFINED_ERROR, string)
        return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _parse_body(cls, mode: int, body: str) -> object:
        if mode == 1:
            return body
        if mode == 2:
            return cls._read_java_body(body)
        if mode == 3:
            return cls.from_string(body)
        if mode == 4:
            return json.loads(body)
        raise ValueError(f"Unknown response mode: {mode}")

    @staticmethod
    def _read_java_body(body: str) -> int | float:
        try:
            data = base64.b64decode(body, validate=True)
            java_obj = load(BytesIO(data))
            value = java_obj.value
        except Exception as exc:
            raise RuntimeError(f"Deserialization error: {exc}") from exc
        if isinstance(value, (int, float)):
            return value
        raise ValueError("Expected a numeric response from the Java server")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
