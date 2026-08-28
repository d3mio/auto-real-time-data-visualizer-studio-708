import tkinter as tk
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading
import time

class RealTimeVisualizer:
    def __init__(self, root):
        self.root = root
        self.root.title('Real-Time Data Visualizer Studio GUI #708')
        self.root.geometry('800x600')
        self.root.configure(bg='#2e2e2e')

        self.data_stream = []
        self.is_streaming = False

        self.create_widgets()

    def create_widgets(self):
        # Frame for controls
        control_frame = tk.Frame(self.root, bg='#2e2e2e')
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        # Start/Stop Stream Button
        self.stream_button = ttk.Button(control_frame, text='Start Stream', command=self.toggle_stream)
        self.stream_button.pack(side=tk.LEFT, padx=5)

        # Chart Frame
        chart_frame = tk.Frame(self.root, bg='#2e2e2e')
        chart_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)

        # Matplotlib Figure
        self.fig, self.ax = plt.subplots(figsize=(8, 4), facecolor='#2e2e2e')
        self.ax.set_facecolor('#2e2e2e')
        self.ax.tick_params(colors='white')
        self.line, = self.ax.plot([], [], color='#1f77b4')
        self.ax.set_xlabel('Time', color='white')
        self.ax.set_ylabel('Value', color='white')

        # Canvas for embedding matplotlib in tkinter
        self.canvas = FigureCanvasTkAgg(self.fig, master=chart_frame)
        self.canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

    def toggle_stream(self):
        if self.is_streaming:
            self.is_streaming = False
            self.stream_button.config(text='Start Stream')
        else:
            self.is_streaming = True
            self.stream_button.config(text='Stop Stream')
            threading.Thread(target=self.simulate_data_stream).start()

    def simulate_data_stream(self):
        while self.is_streaming:
            data_point = time.time() % 100
            self.data_stream.append(data_point)
            if len(self.data_stream) > 50:
                self.data_stream.pop(0)
            self.update_chart()
            time.sleep(0.1)

    def update_chart(self):
        self.line.set_data(range(len(self.data_stream)), self.data_stream)
        self.ax.relim()
        self.ax.autoscale_view()
        self.canvas.draw()

if __name__ == '__main__':
    root = tk.Tk()
    app = RealTimeVisualizer(root)
    root.mainloop()