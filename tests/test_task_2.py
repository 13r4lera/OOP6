#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_2.ring_buffer.module import RingBuffer


def test_add() -> None:
    buffer = RingBuffer[int](3)

    buffer.add(10)
    buffer.add(20)

    assert buffer.get_items() == [10, 20]
    assert len(buffer) == 2


def test_overflow() -> None:
    buffer = RingBuffer[int](3)

    for number in [10, 20, 30, 40]:
        buffer.add(number)

    assert buffer.get_items() == [20, 30, 40]
    assert len(buffer) == 3


def test_multiple_overflows() -> None:
    buffer = RingBuffer[int](3)

    for number in range(10):
        buffer.add(number)

    assert buffer.get_items() == [7, 8, 9]


def test_strings() -> None:
    buffer = RingBuffer[str](2)

    buffer.add("Python")
    buffer.add("Java")
    buffer.add("C++")

    assert buffer.get_items() == ["Java", "C++"]


def test_capacity_one() -> None:
    buffer = RingBuffer[int](1)

    buffer.add(10)
    buffer.add(20)

    assert buffer.get_items() == [20]


@pytest.mark.parametrize("capacity", [0, -1])
def test_invalid_capacity(capacity: int) -> None:
    with pytest.raises(ValueError):
        RingBuffer[int](capacity)


def test_independent_buffers() -> None:
    first = RingBuffer[int](3)
    second = RingBuffer[int](3)

    first.add(10)

    assert first.get_items() == [10]
    assert second.get_items() == []


def test_empty_buffer() -> None:
    buffer = RingBuffer[int](3)

    assert len(buffer) == 0
    assert buffer.get_items() == []
    assert str(buffer) == "[]"
