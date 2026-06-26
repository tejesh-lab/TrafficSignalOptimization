def congestion_probability(vehicle_count):
    if vehicle_count > 70:
        return 0.9
    elif vehicle_count > 40:
        return 0.6
    return 0.2
