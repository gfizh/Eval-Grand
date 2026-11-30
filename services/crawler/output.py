from dataclasses import dataclass
from typing import (
    Optional
)

@dataclass
class PostComment:
    post_id: str
    text: str

@dataclass
class PostFrame:
    frame_bob: str
    context: Optional[str] = None

@dataclass
class PostData:
    thumbnail_frames: list[PostFrame] = None
    comments: Optional[list[PostComment]] = None

    @property
    def lack(self) -> list[str]: 
        result = []
        for k, v in self.__dict__.items():
            if v is None:
                result.append(k)
        return result          

@dataclass
class PostInformation:
    source: str
    url: str
    taken_at: str
    caption: str
    thumbnail_bob: str
    data: PostData = None
    metadata: Optional[dict] = None
    followed_tags: Optional[list[str]] = None
    looked_up = False

    def fill_followed_tags(self, returning=True) -> "PostData" | None:
        if self.caption is None:
            return self

        if self.followed_tags is None:
            self.followed_tags = []

        for word in (
            self.caption
                .replace("\n", " ")
                .strip()
                .split(" ")
        ):
            if word.startswith("#"):
                self.followed_tags.append(word)

        if returning:
            return self
