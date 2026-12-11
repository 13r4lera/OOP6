#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import pytest

from tasks.task_1.catalog.module import Catalog
from tasks.task_1.track.module import Track


def test_track_creation() -> None:
    track = Track("Song 2", "Blur", 121)

    assert track.title == "Song 2"
    assert track.artist == "Blur"
    assert track.duration == 121


def test_track_str() -> None:
    track = Track("Song 2", "Blur", 121)

    assert str(track) == "Blur - Song 2 (2:01)"


@pytest.mark.parametrize(
    "title, artist, duration",
    [
        ("", "Blur", 121),
        ("Song 2", "", 121),
        ("Song 2", "Blur", 0),
    ],
)
def test_invalid_track(title: str, artist: str, duration: int) -> None:
    with pytest.raises(ValueError):
        Track(title, artist, duration)


def test_catalog_add() -> None:
    catalog = Catalog()
    track = Track("Song 2", "Blur", 121)

    catalog.add(track)

    assert catalog.tracks == [track]


def test_short_tracks() -> None:
    catalog = Catalog()

    short = Track("Short", "Artist", 179)
    boundary = Track("Boundary", "Artist", 180)
    long = Track("Long", "Artist", 200)

    catalog.add(short)
    catalog.add(boundary)
    catalog.add(long)

    assert catalog.short_tracks() == [short]


def test_independent_catalogs() -> None:
    first = Catalog()
    second = Catalog()

    first.add(Track("Song 2", "Blur", 121))

    assert len(first.tracks) == 1
    assert second.tracks == []
