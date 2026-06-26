import tkintiter as tk
from tkinter import messagebox, scrolledtext
import time

from optimization_engine import optimize_traffic
from traffic_gui import TrafficGUI
from knowledge_representation import TrafficGraph


def optimize():
    try:
        traffic = {

            "North": int(north_entry.get()),
            "South": int(south_entry.get()),
            "East": int(east_entry.get()),
            "West": int(west_entry.get())
        }

    except ValueError:
        messagebox.showerror(
            "Error",
            "Please enter valid numbers"
        )
        return

    start_time = time.perf_counter()

    timings, green_road, reasoning = optimize_traffic(
        traffic
    )

    end_time = time.perf_counter()

    runtime = end_time - start_time

    gui.draw_junction(
        traffic,
        green_road
    )

    graph = TrafficGraph().display_graph()

    result = ""

    result += "===== SIGNAL TIMINGS =====\n\n"

    for road, sec in timings.items():
        result += f"{road}: {sec} sec\n"

    result += f"\nGREEN SIGNAL : {green_road}\n\n"

    result += "===== KNOWLEDGE REPRESENTATION =====\n\n"

    result += str(graph)

    result += "\n\n"

    result += "===== PERFORMANCE ANALYSIS =====\n\n"

    result += f"Runtime : {runtime:.8f} sec\n"
    result += "Nodes Expanded : 4\n"
    result += "Memory Complexity : O(n)\n"

    result += "\n"

    result += "===== REASONING TRACE =====\n\n"

    for item in reasoning:
        result += item + "\n"

    output_text.delete("1.0", tk.END)
    output_text.insert(tk.END, result)


# ------------------------
# MAIN WINDOW
# ------------------------

root = tk.Tk()

root.title(
    "Traffic Signal Optimization Using AI"
)

root.geometry("1100x950")

# ------------------------
# INPUT FRAME
# ------------------------

frame = tk.Frame(root)

frame.pack(pady=10)

tk.Label(
    frame,
    text="North Vehicles"
).grid(row=0, column=0)

north_entry = tk.Entry(frame)

north_entry.grid(row=0, column=1)

tk.Label(
    frame,
    text="South Vehicles"
).grid(row=1, column=0)

south_entry = tk.Entry(frame)

south_entry.grid(row=1, column=1)

tk.Label(
    frame,
    text="East Vehicles"
).grid(row=2, column=0)

east_entry = tk.Entry(frame)

east_entry.grid(row=2, column=1)

tk.Label(
    frame,
    text="West Vehicles"
).grid(row=3, column=0)

west_entry = tk.Entry(frame)

west_entry.grid(row=3, column=1)

tk.Button(
    frame,
    text="Optimize Signal",
    command=optimize,
    width=20
).grid(
    row=4,
    column=0,
    columnspan=2,
    pady=10
)

# ------------------------
# TRAFFIC VISUALIZATION
# ------------------------

gui = TrafficGUI(root)

# ------------------------
# OUTPUT AREA
# ------------------------

output_text = scrolledtext.ScrolledText(
    root,
    width=100,
    height=15,
    font=("Consolas", 10)
)

output_text.pack(
    pady=10,
    padx=10,
    fill="both",
    expand=True
)

root.mainloop()