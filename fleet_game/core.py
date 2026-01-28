from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timedelta
from enum import Enum
from random import Random
from typing import Dict, List, Optional


class DoorStatus(str, Enum):
    OPEN = "open"
    CLOSED = "closed"


class TrainState(str, Enum):
    READY = "ready"
    DELAYED = "delayed"
    DEPARTED = "departed"


@dataclass
class Conductor:
    name: str
    strictness: int  # 1-10
    reliability: int  # 1-10
    experience: int  # 1-10


@dataclass
class TrainSet:
    identifier: str
    model: str
    mechanical_health: int = 100
    door_status: DoorStatus = DoorStatus.OPEN
    assigned_conductor: Optional[Conductor] = None
    state: TrainState = TrainState.READY
    mechanical_issue: Optional[str] = None


@dataclass
class TimetableEntry:
    train_id: str
    departure_time: datetime
    platform: str
    destination: str
    assigned_train: Optional[TrainSet] = None
    departed_at: Optional[datetime] = None


@dataclass
class EventLog:
    timestamp: datetime
    message: str


@dataclass
class FleetManager:
    rng: Random = field(default_factory=Random)
    trains: Dict[str, TrainSet] = field(default_factory=dict)
    conductors: Dict[str, Conductor] = field(default_factory=dict)
    timetable: List[TimetableEntry] = field(default_factory=list)
    logs: List[EventLog] = field(default_factory=list)

    def log(self, message: str, timestamp: Optional[datetime] = None) -> None:
        entry = EventLog(timestamp=timestamp or datetime.now(), message=message)
        self.logs.append(entry)

    def add_train(self, train: TrainSet) -> None:
        self.trains[train.identifier] = train
        self.log(f"Train {train.identifier} ({train.model}) added to fleet.")

    def add_conductor(self, conductor: Conductor) -> None:
        self.conductors[conductor.name] = conductor
        self.log(f"Conductor {conductor.name} added to roster.")

    def schedule_departure(self, entry: TimetableEntry) -> None:
        self.timetable.append(entry)
        self.log(
            f"Scheduled {entry.train_id} to {entry.destination} at "
            f"{entry.departure_time.isoformat()} on platform {entry.platform}."
        )

    def assign_conductor(self, train_id: str, conductor_name: str) -> None:
        train = self.trains[train_id]
        conductor = self.conductors[conductor_name]
        train.assigned_conductor = conductor
        self.log(f"Assigned conductor {conductor.name} to train {train_id}.")

    def assign_train_to_entry(self, train_id: str, entry: TimetableEntry) -> None:
        train = self.trains[train_id]
        entry.assigned_train = train
        self.log(f"Assigned train {train_id} to timetable entry for {entry.destination}.")

    def close_doors(self, train_id: str, timestamp: Optional[datetime] = None) -> None:
        train = self.trains[train_id]
        train.door_status = DoorStatus.CLOSED
        self.log(f"Doors closed for train {train_id}.", timestamp=timestamp)

    def open_doors(self, train_id: str, timestamp: Optional[datetime] = None) -> None:
        train = self.trains[train_id]
        train.door_status = DoorStatus.OPEN
        self.log(f"Doors opened for train {train_id}.", timestamp=timestamp)

    def evaluate_mechanical_issue(self, train: TrainSet) -> None:
        if train.mechanical_issue:
            return
        wear_roll = self.rng.randint(1, 100)
        if wear_roll > train.mechanical_health:
            train.mechanical_issue = "Brake system warning"
            train.state = TrainState.DELAYED
            self.log(f"Mechanical issue on {train.identifier}: {train.mechanical_issue}.")

    def buzz_departure(self, entry: TimetableEntry, current_time: datetime) -> bool:
        train = entry.assigned_train
        if train is None:
            self.log(f"No train assigned to {entry.destination}; cannot depart.", timestamp=current_time)
            return False
        if train.door_status != DoorStatus.CLOSED:
            self.log(
                f"Buzz failed for {train.identifier}: doors are {train.door_status.value}.",
                timestamp=current_time,
            )
            return False
        if current_time < entry.departure_time:
            self.log(
                f"Buzz denied for {train.identifier}: ahead of schedule.",
                timestamp=current_time,
            )
            return False
        self.evaluate_mechanical_issue(train)
        if train.state == TrainState.DELAYED:
            self.log(
                f"Departure held for {train.identifier} due to {train.mechanical_issue}.",
                timestamp=current_time,
            )
            return False
        train.state = TrainState.DEPARTED
        entry.departed_at = current_time
        self.log(
            f"Train {train.identifier} departed for {entry.destination}.",
            timestamp=current_time,
        )
        return True

    def get_departure_window(self, current_time: datetime) -> List[TimetableEntry]:
        window_start = current_time - timedelta(minutes=5)
        window_end = current_time + timedelta(minutes=10)
        return [
            entry
            for entry in self.timetable
            if window_start <= entry.departure_time <= window_end
        ]


def build_sample_manager(seed: int = 42) -> FleetManager:
    manager = FleetManager(rng=Random(seed))
    manager.add_train(TrainSet(identifier="M8-201", model="M8"))
    manager.add_train(TrainSet(identifier="M3A-115", model="M3A"))
    manager.add_train(TrainSet(identifier="M7A-040", model="M7A"))

    manager.add_conductor(Conductor(name="Aria", strictness=9, reliability=8, experience=7))
    manager.add_conductor(Conductor(name="Malik", strictness=6, reliability=9, experience=8))
    manager.add_conductor(Conductor(name="Santos", strictness=7, reliability=7, experience=9))

    now = datetime.now().replace(second=0, microsecond=0)
    manager.schedule_departure(
        TimetableEntry(
            train_id="M8-201",
            departure_time=now + timedelta(minutes=3),
            platform="1",
            destination="Harbor Line",
        )
    )
    manager.schedule_departure(
        TimetableEntry(
            train_id="M3A-115",
            departure_time=now + timedelta(minutes=8),
            platform="2",
            destination="Riverside",
        )
    )
    manager.schedule_departure(
        TimetableEntry(
            train_id="M7A-040",
            departure_time=now + timedelta(minutes=12),
            platform="4",
            destination="Central",
        )
    )

    for entry in manager.timetable:
        manager.assign_train_to_entry(entry.train_id, entry)

    manager.assign_conductor("M8-201", "Aria")
    manager.assign_conductor("M3A-115", "Malik")
    manager.assign_conductor("M7A-040", "Santos")

    return manager
