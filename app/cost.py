def booking_hours(start, end):
    """
    Calculate the duration of a room booking in hours.

    Return the difference between the ending and starting hour.
    Return 0 if the ending hour is equal to or before the starting hour.
    """
    if start <= end:
        return end - start
    else:
        return 0
    