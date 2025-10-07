from typing import Any, Hashable


class Cache:

    def __init__(self) -> None:
        self.storage = dict()

    def __contains__(self, key: Hashable) -> bool:
        return key in self.storage

    def put(self, key: Hashable, value: Any) -> None:
        self.storage[key] = value

    def get(self, key: Hashable) -> Any:
        return self.storage[key]

    def delete(self, key: Hashable) -> None:
        if key in self:
            del self.storage[key]


session_cache = Cache()
