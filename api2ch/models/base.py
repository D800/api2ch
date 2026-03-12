from typing import Any

from pydantic import BaseModel, ConfigDict


class Base(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra='allow',
        use_enum_values=True,
    )

    api: Any | None = None


class Response(Base):
    request: 'Request' | None = None


class Request(Base):
    __returning__ = Response

    def url(self, base: str) -> str:
        raise NotImplementedError

    def do(self, api=None) -> __returning__:
        api = api or self.api
        return api.request(self)

    async def do_async(self, api=None) -> __returning__:
        api = api or self.api
        return await api.request(self)


Response.model_rebuild()
