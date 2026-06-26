from constants import MIN_GREEN
from constants import MAX_GREEN
from constants import TOTAL_CYCLE_TIME


def allocate_green_time(traffic):

    total_vehicles = sum(
        traffic.values()
    )

    if total_vehicles == 0:

        return {
            "North": 15,
            "South": 15,
            "East": 15,
            "West": 15
        }

    timings = {}

    for road, vehicles in traffic.items():

        green = int(
            (vehicles / total_vehicles)
            * TOTAL_CYCLE_TIME
        )

        green = max(
            MIN_GREEN,
            green
        )

        green = min(
            MAX_GREEN,
            green
        )

        timings[road] = green

    return timings