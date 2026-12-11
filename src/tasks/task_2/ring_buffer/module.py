#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from dataclasses import dataclass, field
from typing import Generic, TypeVar

T = TypeVar("T")


@dataclass
class RingBuffer(Generic[T]):
    capacity: int
    _items: list[T] = field(default_factory=list, init=False)
    _start: int = field(default=0, init=False, repr=False)

    def __post_init__(self) -> None:
        if self.capacity <= 0:
            raise ValueError("Размер буфера должен быть положительным")

    def add(self, item: T) -> None:
        if len(self._items) < self.capacity:
            self._items.append(item)
        else:
            self._items[self._start] = item
            self._start = (self._start + 1) % self.capacity

    def get_items(self) -> list[T]:
        return self._items[self._start :] + self._items[: self._start]

    def __len__(self) -> int:
        return len(self._items)

    def __str__(self) -> str:
        return str(self.get_items())
