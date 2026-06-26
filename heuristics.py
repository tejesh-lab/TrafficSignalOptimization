def get_priority_road(traffic):
    return max(traffic, key=traffic.get)
