"""SRA-2: Search available study rooms by date, time and group size."""
from datetime import datetime

ROOMS = [
    {"name": "Room A1", "seats": 2},
    {"name": "Room B2", "seats": 4},
    {"name": "Group Room C3", "seats": 8},
]

# Existing bookings: (room name, start, end)
BOOKINGS = []


def is_free(room, start, end):
    for name, b_start, b_end in BOOKINGS:
        if name == room["name"] and start < b_end and b_start < end:
            return False
    return True


def search_rooms(start, end, group_size):
    result = [r for r in ROOMS if r["seats"] >= group_size and is_free(r, start, end)]
    if not result:
        print("No rooms available for this time")
    return result


if __name__ == "__main__":
    s = datetime(2026, 12, 15, 10, 0)
    e = datetime(2026, 12, 15, 12, 0)
    for room in search_rooms(s, e, 3):
        print(room["name"])
