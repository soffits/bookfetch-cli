from __future__ import annotations

from collections.abc import Mapping

from ..common import Account, MissingConfigError
from ..net import Http

ANONYMOUS = "anonymous"


class OpenSource:

    name = ""
    limits = "no account quota"

    def __init__(self, http: Http | None = None, account: Account | None = None):
        self.account = account
        self.http = http or self.make_http()
        self.downloads_left = None
        self.downloads_note = "no download quota"

    def make_http(self) -> Http:
        raise NotImplementedError

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None):
        return cls()

    @classmethod
    def from_account(cls, account: Account, config, browser: bool = True):
        if account.name != ANONYMOUS:
            raise MissingConfigError(f"{account.label}: {cls.name} has no accounts; it works without one")
        return cls(account=account)

    def quota(self) -> dict:
        return {"account": "none needed", "limits": self.limits}

    def close(self) -> None:
        pass


def no_account(env: Mapping[str, str] | None = None) -> Account | None:
    return None


def limit_rows(rows: list[dict], limit: int) -> list[dict]:
    return rows[: max(limit, 0)]
