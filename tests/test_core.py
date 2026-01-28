import unittest
from datetime import datetime, timedelta

from fleet_game.core import (
    Conductor,
    DoorStatus,
    FleetManager,
    TimetableEntry,
    TrainSet,
)


class FleetManagerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.manager = FleetManager()
        self.train = TrainSet(identifier="M8-001", model="M8")
        self.conductor = Conductor(name="Ava", strictness=8, reliability=7, experience=6)
        self.manager.add_train(self.train)
        self.manager.add_conductor(self.conductor)
        self.manager.assign_conductor("M8-001", "Ava")
        now = datetime(2024, 1, 1, 8, 0)
        self.entry = TimetableEntry(
            train_id="M8-001",
            departure_time=now + timedelta(minutes=5),
            platform="1",
            destination="Harbor",
        )
        self.manager.schedule_departure(self.entry)
        self.manager.assign_train_to_entry("M8-001", self.entry)

    def test_buzz_requires_closed_doors(self) -> None:
        current_time = self.entry.departure_time
        result = self.manager.buzz_departure(self.entry, current_time)
        self.assertFalse(result)
        self.assertEqual(self.train.door_status, DoorStatus.OPEN)

    def test_buzz_requires_schedule_time(self) -> None:
        self.manager.close_doors("M8-001")
        early_time = self.entry.departure_time - timedelta(minutes=2)
        result = self.manager.buzz_departure(self.entry, early_time)
        self.assertFalse(result)

    def test_buzz_departure_success(self) -> None:
        self.manager.close_doors("M8-001")
        current_time = self.entry.departure_time
        result = self.manager.buzz_departure(self.entry, current_time)
        self.assertTrue(result)
        self.assertEqual(self.entry.departed_at, current_time)


if __name__ == "__main__":
    unittest.main()
