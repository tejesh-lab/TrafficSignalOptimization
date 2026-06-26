import tkinter as tk

class TrafficGUI:
    def __init__(self, root):
        self.canvas = tk.Canvas(root, width=700, height=700, bg="white")
        self.canvas.pack()

    def draw_junction(self, traffic, green_road):
        self.canvas.delete("all")
        self.canvas.create_rectangle(300,0,400,700,fill="gray")
        self.canvas.create_rectangle(0,300,700,400,fill="gray")
        self.canvas.create_rectangle(300,300,400,400,fill="yellow")

        signal = {r:"red" for r in ["North","South","East","West"]}
        signal[green_road] = "green"

        self.canvas.create_rectangle(420,170,440,240,fill="black")
        self.canvas.create_oval(422,180,438,196,fill=signal["North"])

        self.canvas.create_rectangle(260,450,280,520,fill="black")
        self.canvas.create_oval(262,460,278,476,fill=signal["South"])

        self.canvas.create_rectangle(450,420,520,440,fill="black")
        self.canvas.create_oval(460,422,476,438,fill=signal["East"])

        self.canvas.create_rectangle(170,260,240,280,fill="black")
        self.canvas.create_oval(180,262,196,278,fill=signal["West"])

        for i in range(min(traffic["North"]//5,15)):
            self.canvas.create_rectangle(330,20+i*18,370,35+i*18,fill="blue")
        for i in range(min(traffic["South"]//5,15)):
            self.canvas.create_rectangle(330,660-i*18,370,645-i*18,fill="orange")
        for i in range(min(traffic["East"]//5,15)):
            self.canvas.create_rectangle(660-i*18,330,645-i*18,370,fill="purple")
        for i in range(min(traffic["West"]//5,15)):
            self.canvas.create_rectangle(20+i*18,330,35+i*18,370,fill="cyan")
