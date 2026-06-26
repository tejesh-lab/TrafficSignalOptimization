class TrafficGraph:

    def __init__(self):

        self.graph = {
            "North": ["Center"],
            "South": ["Center"],
            "East": ["Center"],
            "West": ["Center"],
            "Center": ["North", "South", "East", "West"]
        }

    def display_graph(self):
        return self.graph