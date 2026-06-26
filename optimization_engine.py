from heuristics import get_priority_road
from bayesian import congestion_probability
from csp_solver import allocate_green_time

def optimize_traffic(traffic):
    """Integrates heuristics, Bayesian risk assessment, and CSP timing."""
    if not all(isinstance(v, (int, float)) for v in traffic.values()):
        raise ValueError("Invalid vehicle counts provided.")
        
    priority = get_priority_road(traffic)
    timings = allocate_green_time(traffic)
    
    reasoning = []
    for road, vehicles in traffic.items():
        prob = congestion_probability(vehicles)
        status = "High" if prob > 0.6 else "Moderate" if prob > 0.3 else "Low"
        reasoning.append(f"{road}: Density={vehicles}, Risk={status} (Prob: {prob})")
        
    return timings, priority, reasoning