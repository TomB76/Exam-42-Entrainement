def py_room_scheduler(meetings: list[list[int]]) -> dict:
    if not meetings:
        return {"total_rooms": 0, "schedule": []}
    ordered = sorted(meetings, key=lambda meeting: (meeting[0], meeting[1]))
    rooms = []
    room_ends = []
    for start, end in ordered:
        placed = False
        for index, last_end in enumerate(room_ends):
            if last_end <= start:
                rooms[index].append([start, end])
                room_ends[index] = end
                placed = True
                break
        if not placed:
            rooms.append([[start, end]])
            room_ends.append(end)
    return {"total_rooms": len(rooms), "schedule": rooms}
