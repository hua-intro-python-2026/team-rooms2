from app.groups import hours_per_room


def test_hours_per_room_multiple_bookings():
    bookings = [
        {"room": "A12", "day": "Mon", "start": 10, "end": 12},
        {"room": "A12", "day": "Tue", "start": 9, "end": 11},
        {"room": "B04", "day": "Mon", "start": 14, "end": 17},
    ]
    assert hours_per_room(bookings) == {"A12": 4, "B04": 3}


def test_hours_per_room_empty_list():
    assert hours_per_room([]) == {}


def test_hours_per_room_does_not_mutate_input():
    bookings = [{"room": "A12", "day": "Mon", "start": 10, "end": 12}]
    snapshot = [b.copy() for b in bookings]
    hours_per_room(bookings)
    assert bookings == snapshot
    