"""
ArrayLab — Dynamic Array Simulator
Run with: python main.py
Requires: Python 3.x and Tkinter.
"""

import tkinter as tk
from tkinter import messagebox


class DynamicArray:
    def __init__(self, initial_capacity=4):
        self.initial_capacity = max(1, initial_capacity)
        self.capacity = self.initial_capacity
        self.size = 0
        self.storage = [None] * self.capacity
        self.resize_count = 0
        self.history = []

    def values(self):
        return self.storage[:self.size]

    def _resize(self):
        old_capacity = self.capacity
        old_values = self.values()
        self.capacity *= 2
        self.storage = old_values + [None] * (self.capacity - self.size)
        self.resize_count += 1
        event = f"RESIZE: capacity {old_capacity} → {self.capacity}; copied {len(old_values)} element(s): {old_values}"
        self.history.append(event)
        return event

    def insert(self, index, value):
        if not isinstance(index, int) or not 0 <= index <= self.size:
            raise IndexError(f"Insert index must be between 0 and {self.size}.")
        events = []
        if self.size == self.capacity:
            events.append(self._resize())
        for i in range(self.size, index, -1):
            self.storage[i] = self.storage[i - 1]
        self.storage[index] = value
        self.size += 1
        event = f"INSERT: {value!r} at index {index}. Size={self.size}, capacity={self.capacity}."
        self.history.append(event)
        events.append(event)
        return events

    def delete(self, index):
        if not isinstance(index, int) or not 0 <= index < self.size:
            raise IndexError(f"Delete index must be between 0 and {self.size - 1}.")
        removed = self.storage[index]
        for i in range(index, self.size - 1):
            self.storage[i] = self.storage[i + 1]
        self.size -= 1
        self.storage[self.size] = None
        event = f"DELETE: removed {removed!r} from index {index}. Size={self.size}, capacity={self.capacity}."
        self.history.append(event)
        return event

    def search(self, value):
        for i in range(self.size):
            if self.storage[i] == value:
                return i
        return -1

    def reset(self):
        self.capacity = self.initial_capacity
        self.size = 0
        self.storage = [None] * self.capacity
        self.resize_count = 0
        self.history.clear()


class ArrayLabApp:
    BG = "#0b1020"
    PANEL = "#141c30"
    PANEL2 = "#1b2740"
    TEXT = "#edf3ff"
    MUTED = "#a0aec5"
    TEAL = "#57d6b1"
    BLUE = "#78aaff"
    YELLOW = "#ffd166"
    RED = "#ff7b85"

    def __init__(self, root):
        self.root = root
        self.root.title("ArrayLab | Dynamic Array Simulator")
        self.root.geometry("1180x790")
        self.root.minsize(940, 680)
        self.array = DynamicArray(4)
        self._build()
        self._log("Welcome to ArrayLab. Insert elements to begin.")
        self.refresh()

    def _build(self):
        self.root.configure(bg=self.BG)
        header = tk.Frame(self.root, bg=self.BG, padx=24, pady=18)
        header.pack(fill="x")
        tk.Label(header, text="◈  ArrayLab", bg=self.BG, fg=self.TEAL,
                 font=("Segoe UI", 23, "bold")).pack(anchor="w")
        tk.Label(header, text="DYNAMIC ARRAY SIMULATOR  /  DATA STRUCTURES MINI PROJECT",
                 bg=self.BG, fg=self.MUTED, font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(4, 0))

        stats = tk.Frame(self.root, bg=self.BG, padx=24)
        stats.pack(fill="x")
        self.stat_size = self._stat(stats, "CURRENT SIZE", "0", self.TEAL)
        self.stat_capacity = self._stat(stats, "CAPACITY", "4", self.BLUE)
        self.stat_free = self._stat(stats, "FREE SLOTS", "4", self.YELLOW)
        self.stat_resizes = self._stat(stats, "RESIZE COUNT", "0", self.TEXT)

        body = tk.Frame(self.root, bg=self.BG, padx=24, pady=18)
        body.pack(fill="both", expand=True)
        controls = tk.Frame(body, bg=self.PANEL, padx=18, pady=18, width=275)
        controls.pack(side="left", fill="y", padx=(0, 16))
        controls.pack_propagate(False)
        tk.Label(controls, text="OPERATIONS", bg=self.PANEL, fg=self.TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", pady=(0, 14))
        self.value_entry = self._entry(controls, "Value (number or text)")
        self.index_entry = self._entry(controls, "Index (0-based)")
        self._button(controls, "＋  Insert at index", self.insert, self.TEAL)
        self._button(controls, "↳  Append to end", self.append, self.BLUE)
        self._button(controls, "−  Delete at index", self.delete, self.RED)
        self._button(controls, "⌕  Search value", self.search, self.YELLOW)
        self._button(controls, "▤  Display array", self.display, "#b7c5df")
        self._button(controls, "↻  Reset simulator", self.reset, "#c2a0ff")
        tk.Frame(controls, bg="#2b3852", height=1).pack(fill="x", pady=16)
        tk.Label(controls, text="GROWTH POLICY", bg=self.PANEL, fg=self.MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        tk.Label(controls, text="When full, capacity doubles.\n4 → 8 → 16 → 32 → ...",
                 bg=self.PANEL, fg=self.TEXT, justify="left",
                 font=("Consolas", 10), pady=8).pack(anchor="w")
        tk.Label(controls, text="Indexes start at 0.\nInsert accepts index = size.\nDelete requires an occupied index.",
                 bg=self.PANEL, fg=self.MUTED, justify="left",
                 font=("Segoe UI", 9), wraplength=235).pack(anchor="w", pady=(8, 0))

        right = tk.Frame(body, bg=self.BG)
        right.pack(side="left", fill="both", expand=True)
        visual = tk.Frame(right, bg=self.PANEL, padx=18, pady=18)
        visual.pack(fill="x")
        tk.Label(visual, text="MEMORY VISUALIZATION", bg=self.PANEL, fg=self.TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w")
        tk.Label(visual, text="Filled cells = stored elements     Empty cells = allocated unused capacity",
                 bg=self.PANEL, fg=self.MUTED, font=("Segoe UI", 9)).pack(anchor="w", pady=(5, 10))
        self.canvas = tk.Canvas(visual, height=220, bg=self.PANEL, highlightthickness=0)
        self.canvas.pack(fill="x")
        self.util_label = tk.Label(visual, text="Capacity utilization: 0%",
                                   bg=self.PANEL, fg=self.BLUE, font=("Segoe UI", 9, "bold"))
        self.util_label.pack(anchor="w", pady=(7, 0))

        lower = tk.Frame(right, bg=self.PANEL, padx=18, pady=16)
        lower.pack(fill="both", expand=True, pady=(14, 0))
        tk.Label(lower, text="OPERATION LOG", bg=self.PANEL, fg=self.TEXT,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w")
        self.status = tk.Label(lower, text="Ready.", bg=self.PANEL, fg=self.TEAL,
                               font=("Segoe UI", 10, "bold"), anchor="w",
                               justify="left", wraplength=760)
        self.status.pack(fill="x", pady=(8, 10))
        log_wrap = tk.Frame(lower, bg=self.PANEL)
        log_wrap.pack(fill="both", expand=True)
        self.log = tk.Text(log_wrap, bg="#090e1a", fg="#d6e2f5",
                           insertbackground=self.TEXT, relief="flat",
                           font=("Consolas", 9), wrap="word", height=10,
                           padx=10, pady=8, state="disabled")
        scrollbar = tk.Scrollbar(log_wrap, command=self.log.yview)
        self.log.configure(yscrollcommand=scrollbar.set)
        self.log.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        tk.Label(self.root, text="ArrayLab • Python + Tkinter • Educational simulation, not actual memory-address inspection",
                 bg=self.BG, fg="#73839e", font=("Segoe UI", 8), pady=8).pack(fill="x")
        self.root.bind("<Configure>", self._on_resize)

    def _stat(self, parent, title, value, color):
        frame = tk.Frame(parent, bg=self.PANEL, padx=15, pady=11)
        frame.pack(side="left", fill="x", expand=True, padx=(0, 9))
        tk.Label(frame, text=title, bg=self.PANEL, fg=self.MUTED,
                 font=("Segoe UI", 8, "bold")).pack(anchor="w")
        label = tk.Label(frame, text=value, bg=self.PANEL, fg=color,
                         font=("Segoe UI", 21, "bold"))
        label.pack(anchor="w", pady=(3, 0))
        return label

    def _entry(self, parent, label):
        tk.Label(parent, text=label, bg=self.PANEL, fg=self.MUTED,
                 font=("Segoe UI", 9)).pack(anchor="w", pady=(3, 5))
        entry = tk.Entry(parent, bg=self.PANEL2, fg=self.TEXT,
                         insertbackground=self.TEXT, relief="flat",
                         font=("Segoe UI", 11))
        entry.pack(fill="x", ipady=8, pady=(0, 12))
        return entry

    def _button(self, parent, label, command, color):
        tk.Button(parent, text=label, command=command, bg=color, fg="#0b1020",
                  activebackground=color, activeforeground="#0b1020",
                  relief="flat", bd=0, cursor="hand2",
                  font=("Segoe UI", 10, "bold"), pady=9).pack(fill="x", pady=4)

    @staticmethod
    def parse_value(raw):
        raw = raw.strip()
        if not raw:
            raise ValueError("Enter a value first.")
        try:
            if raw.lstrip("+-").isdigit():
                return int(raw)
            return float(raw)
        except ValueError:
            return raw

    def get_index(self):
        raw = self.index_entry.get().strip()
        if not raw:
            raise ValueError("Enter an index first.")
        try:
            return int(raw)
        except ValueError:
            raise ValueError("Index must be a whole number.")

    def insert(self):
        try:
            value = self.parse_value(self.value_entry.get())
            events = self.array.insert(self.get_index(), value)
            for event in events:
                self._log(event)
            self._set_status(events[-1], self.TEAL)
            self.refresh()
        except (ValueError, IndexError) as exc:
            messagebox.showerror("Cannot insert", str(exc))

    def append(self):
        try:
            value = self.parse_value(self.value_entry.get())
            events = self.array.insert(self.array.size, value)
            for event in events:
                self._log(event)
            self._set_status(events[-1], self.TEAL)
            self.refresh()
        except (ValueError, IndexError) as exc:
            messagebox.showerror("Cannot append", str(exc))

    def delete(self):
        try:
            event = self.array.delete(self.get_index())
            self._log(event)
            self._set_status(event, self.RED)
            self.refresh()
        except (ValueError, IndexError) as exc:
            messagebox.showerror("Cannot delete", str(exc))

    def search(self):
        try:
            value = self.parse_value(self.value_entry.get())
            index = self.array.search(value)
            if index == -1:
                message = f"SEARCH: {value!r} was not found."
                self._set_status(message, self.YELLOW)
            else:
                message = f"SEARCH: {value!r} found at index {index}."
                self._set_status(message, self.TEAL)
            self._log(message)
            self.refresh(highlight=index)
        except ValueError as exc:
            messagebox.showerror("Cannot search", str(exc))

    def display(self):
        message = f"ARRAY: {self.array.values()}"
        self._set_status(message, self.BLUE)
        self._log(message)
        self.refresh()

    def reset(self):
        if messagebox.askyesno("Reset simulator", "Clear all elements and reset capacity to 4?"):
            self.array.reset()
            self._set_status("Simulator reset. Size=0, capacity=4.", self.BLUE)
            self._log("RESET: cleared array; capacity restored to 4.")
            self.refresh()

    def _set_status(self, message, color):
        self.status.configure(text=message, fg=color)

    def _log(self, message):
        self.log.configure(state="normal")
        self.log.insert("end", "• " + message + "\n")
        self.log.see("end")
        self.log.configure(state="disabled")

    def refresh(self, highlight=-1):
        a = self.array
        self.stat_size.configure(text=str(a.size))
        self.stat_capacity.configure(text=str(a.capacity))
        self.stat_free.configure(text=str(a.capacity - a.size))
        self.stat_resizes.configure(text=str(a.resize_count))
        percent = a.size / a.capacity * 100 if a.capacity else 0
        self.util_label.configure(text=f"Capacity utilization: {percent:.0f}%")
        self._draw_cells(highlight)

    def _draw_cells(self, highlight=-1):
        c = self.canvas
        c.delete("all")
        c.update_idletasks()
        width = max(c.winfo_width(), 520)
        cap = self.array.capacity
        cols = min(cap, max(1, int((width - 24) // 76)))
        rows = (cap + cols - 1) // cols
        cell_w = min(68, (width - 30 - (cols - 1) * 9) / cols)
        cell_h, gap_x, gap_y = 57, 9, 22
        total_w = cols * cell_w + (cols - 1) * gap_x
        start_x, start_y = max(10, (width - total_w) / 2), 18
        for i in range(cap):
            row, col = divmod(i, cols)
            x1 = start_x + col * (cell_w + gap_x)
            y1 = start_y + row * (cell_h + gap_y)
            x2, y2 = x1 + cell_w, y1 + cell_h
            occupied = i < self.array.size
            if i == highlight:
                fill, outline = "#284b7d", self.BLUE
            elif occupied:
                fill, outline = "#16483e", self.TEAL
            else:
                fill, outline = self.PANEL2, "#3b4962"
            c.create_rectangle(x1, y1, x2, y2, fill=fill, outline=outline, width=2)
            value = str(self.array.storage[i]) if occupied else "·"
            c.create_text((x1 + x2) / 2, y1 + 23, text=value[:10],
                          fill=self.TEXT if occupied else "#71809a",
                          font=("Consolas", 11, "bold" if occupied else "normal"))
            c.create_text((x1 + x2) / 2, y2 + 10, text=f"[{i}]",
                          fill=self.MUTED, font=("Consolas", 8))
        c.configure(height=max(155, start_y + rows * (cell_h + gap_y) + 12))

    def _on_resize(self, event):
        if event.widget is self.root:
            self.root.after_idle(self.refresh)


def main():
    root = tk.Tk()
    ArrayLabApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
    