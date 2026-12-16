from app.cost import booking_hours


def test_booking_hours_normal():
    assert booking_hours(10, 14) == 4


def test_booking_hours_boundary():
    assert booking_hours(10, 10) == 0


def test_booking_hours_odd():
    assert booking_hours(14, 10) == 0