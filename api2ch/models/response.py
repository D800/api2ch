from pydantic import BaseModel, Field, RootModel, field_validator

from api2ch.models.auxiliary import Tag
from api2ch.models.base import Response
from api2ch.models.board import Board, BoardInfo, BoardInfoMini
from api2ch.models.post import Post
from api2ch.models.thread import Thread, ThreadWithStats


class ResponseThread(Response, BoardInfo):
    current_thread: str
    files_count: int
    is_board: int
    is_closed: int
    is_index: int
    max_num: int
    posts_count: int
    thread_first_image: str
    threads: list[Thread]
    title: str
    unique_posters: str

    @property
    def posts(self) -> list[Post]:
        return self.threads[0].posts


class ResponseThreads(Response):
    board: str
    threads: list[ThreadWithStats]

    def sorted_by_views(self, reverse: bool = True) -> list[ThreadWithStats]:
        return sorted(self.threads, key=lambda t: t.views, reverse=reverse)

    def sorted_by_posts_count(self, reverse: bool = True) -> list[ThreadWithStats]:
        return sorted(self.threads, key=lambda t: t.posts_count, reverse=reverse)

    def sorted_by_score(self, reverse: bool = True) -> list[ThreadWithStats]:
        return sorted(self.threads, key=lambda t: t.score, reverse=reverse)

    def sorted_by_creation(self, reverse: bool = True) -> list[ThreadWithStats]:
        return sorted(self.threads, key=lambda t: t.timestamp, reverse=reverse)


class ResponseCatalog(Response, BoardInfo):
    filter: str
    threads: list[Thread]


class ResponseCatalogByDate(Response, BoardInfo):
    filter: str
    threads: list[Thread]


class ResponsePage(Response, BoardInfo):
    board_speed: int
    current_page: int
    current_thread: int
    is_board: bool
    is_index: bool
    pages: list[int]
    threads: list[Thread]


class ResponseBoards(Response):
    boards: list[Board]
    global_boards: int
    global_posts: str
    global_speed: str
    is_index: int
    tags: list[Tag]
    type: int


class ResponseBoardsByTypes(Response):
    Adult: list[BoardInfoMini] = Field(alias='Взрослым')
    VideoGames: list[BoardInfoMini] = Field(alias='Игры')
    Politics: list[BoardInfoMini] = Field(alias='Политика')
    UserBoards: list[BoardInfoMini] = Field(alias='Пользовательские')
    Misc: list[BoardInfoMini] = Field(alias='Разное')
    Art: list[BoardInfoMini] = Field(alias='Творчество')
    Interests: list[BoardInfoMini] = Field(alias='Тематика')
    Technology: list[BoardInfoMini] = Field(alias='Техника и софт')
    JapaneseCulture: list[BoardInfoMini] = Field(alias='Японская культура')


class ResponseThreadPostsHelper(RootModel[list[Post]]):
    pass


class ResponseThreadPostsByNum(Response):
    posts: list[Post]

    @classmethod
    def model_validate(cls, obj, **kwargs):
        h = ResponseThreadPostsHelper.model_validate(obj, **kwargs)
        return cls(posts=h.root)


class ResponseThreadPostsByPost(Response):
    posts: list[Post]

    @classmethod
    def model_validate(cls, obj, **kwargs):
        h = ResponseThreadPostsHelper.model_validate(obj, **kwargs)
        return cls(posts=h.root)


class ResponseSinglePost(Response):
    post: Post | None = None

    @classmethod
    def model_validate(cls, obj, **kwargs):
        h = ResponseThreadPostsHelper.model_validate(obj, **kwargs)
        post = h.root[0] if h.root else None
        return cls(post=post)
