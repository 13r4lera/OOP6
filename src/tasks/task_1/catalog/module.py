#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from dataclasses import dataclass, field

from tasks.task_1.track.module import Track


@dataclass
class Catalog:
    tracks: list[Track] = field(default_factory=list)

    def add(self, track: Track) -> None:
        self.tracks.append(track)

    def short_tracks(self) -> list[Track]:
        return [track for track in self.tracks if track.duration < 180]
