#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from dataclasses import dataclass


@dataclass(frozen=True)
class Track:
    title: str
    artist: str
    duration: int

    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError("Название не должно быть пустым")

        if not self.artist.strip():
            raise ValueError("Исполнитель не должен быть пустым")

        if self.duration <= 0:
            raise ValueError("Длительность должна быть положительной")

    def __str__(self) -> str:
        minutes, seconds = divmod(self.duration, 60)

        return f"{self.artist} - {self.title} ({minutes}:{seconds:02d})"
