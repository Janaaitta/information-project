

# import tkinter as tk
# from tkinter import filedialog, messagebox
# import pandas as pd
# import time
# from threading import Thread

# file_path = ""  # store selected CSV
# CHUNK_SIZE = 10000  # number of rows per chunk

# def select_file():
#     global file_path
#     file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
#     if file_path:
#         messagebox.showinfo("Info", "File selected!")

# def read_chunk(chunk_list, start_time):
#     # Simulate reading: count rows in this chunk
#     rows = len(chunk_list)
#     return rows

# def write_chunk(chunk_list):
#     # Simulate writing: copy chunk
#     dummy = chunk_list.copy()

# def process_csv():
#     if file_path == "":
#         messagebox.showerror("Error", "Select a CSV first!")
#         return

#     total_rows = 0

#     # Read CSV in chunks
#     start_read = time.perf_counter()
#     threads = []
#     for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):
#         t = Thread(target=read_chunk, args=(chunk,))
#         threads.append(t)
#         t.start()
#         total_rows += len(chunk)
#     for t in threads:
#         t.join()
#     end_read = time.perf_counter()
#     read_time = end_read - start_read

#     # Write simulation in chunks
#     start_write = time.perf_counter()
#     threads = []
#     for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):
#         t = Thread(target=write_chunk, args=(chunk,))
#         threads.append(t)
#         t.start()
#     for t in threads:
#         t.join()
#     end_write = time.perf_counter()
#     write_time = end_write - start_write

#     # Calculate IOPS
#     iops = total_rows / read_time if read_time > 0 else 0

#     messagebox.showinfo("Results",
#                         f"Rows: {total_rows}\n"
#                         f"Read time: {read_time:.4f}s\n"
#                         f"Write time: {write_time:.4f}s\n"
#                         f"IOPS: {iops:.2f}")

# # Tkinter window
# window = tk.Tk()
# window.title("CSV Read/Write Threads")
# window.geometry("400x250")

# tk.Button(window, text="Select CSV", command=select_file).pack(pady=20)
# tk.Button(window, text="Read & Write CSV", command=process_csv).pack(pady=20)

# window.mainloop()








# import tkinter as tk
# from tkinter import filedialog, messagebox
# import pandas as pd
# import time
# from threading import Thread

# file_path = ""
# CHUNK_SIZE = 10000

# def select_file():
#     global file_path
#     file_path = filedialog.askopenfilename(filetypes=[("CSV files","*.csv")])
#     if file_path:
#         messagebox.showinfo("Info", "File selected!")

# def read_write_csv():
#     if file_path == "":
#         messagebox.showerror("Error", "Select a CSV first!")
#         return

#     total_rows = 0
#     read_times = []
#     write_times = []

#     # Read CSV in chunks and measure read/write time
#     for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):
#         # Read simulation
#         start = time.perf_counter()
#         dummy_read = chunk.copy()
#         end = time.perf_counter()
#         read_times.append(end - start)

#         # Write simulation
#         start = time.perf_counter()
#         dummy_write = chunk.copy()
#         end = time.perf_counter()
#         write_times.append(end - start)

#         total_rows += len(chunk)

#     # Save stats in a DataFrame
#     stats_df = pd.DataFrame({
#         "Chunk": range(1, len(read_times)+1),
#         "ReadTime": read_times,
#         "WriteTime": write_times
#     })
#     stats_df["RAID0"] = stats_df["ReadTime"]  # For now, just placeholder
#     stats_df["RAID1"] = stats_df["ReadTime"] * 2  # simulate mirroring slower
#     stats_df["RAID5"] = stats_df["ReadTime"] * 1.5  # simulate parity overhead

#     # Compute average and variance
#     avg_read = stats_df["ReadTime"].mean()
#     var_read = stats_df["ReadTime"].var()

#     messagebox.showinfo("Stats",
#                         f"Total rows: {total_rows}\n"
#                         f"Average read time per chunk: {avg_read:.4f}s\n"
#                         f"Variance of read time: {var_read:.6f}")

#     # Show table in Tkinter
#     table_window = tk.Toplevel()
#     table_window.title("RAID Access Times")
#     for i, col in enumerate(stats_df.columns):
#         tk.Label(table_window, text=col, borderwidth=1, relief="solid", width=12).grid(row=0, column=i)
#     for r, row in stats_df.iterrows():
#         for c, value in enumerate(row):
#             tk.Label(table_window, text=f"{value:.4f}" if isinstance(value,float) else value, borderwidth=1, relief="solid", width=12).grid(row=r+1, column=c)

# # Tkinter main window
# window = tk.Tk()
# window.title("CSV Read/Write RAID Simulation")
# window.geometry("600x400")

# tk.Button(window, text="Select CSV", command=select_file).pack(pady=10)
# tk.Button(window, text="Read/Write & Show RAID Stats", command=read_write_csv).pack(pady=10)

# window.mainloop()











# import tkinter as tk
# from tkinter import filedialog, messagebox
# import pandas as pd
# import time

# file_path = ""
# CHUNK_SIZE = 10000

# # ------------------ Functions ------------------
# def select_file():
#     global file_path
#     file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
#     if file_path:
#         messagebox.showinfo("Info", "File selected!")

# def read_write_csv():
#     if file_path == "":
#         messagebox.showerror("Error", "Select a CSV first!")
#         return

#     total_rows = 0
#     read_times = []

#     # Read CSV in chunks
#     for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):
#         start = time.perf_counter()
#         _ = chunk.copy()
#         read_times.append(time.perf_counter() - start)
#         total_rows += len(chunk)

#     # Base DataFrame
#     stats_df = pd.DataFrame({
#         "Chunk": range(1, len(read_times) + 1),
#         "Base Read Time": read_times
#     })

#     # RAID simulations
#     if raid0_var.get():
#         stats_df["RAID 0"] = stats_df["Base Read Time"] * 0.8  # faster striping
#     if raid1_var.get():
#         stats_df["RAID 1"] = stats_df["Base Read Time"] * 2.0  # mirroring overhead
#     if raid5_var.get():
#         stats_df["RAID 5"] = stats_df["Base Read Time"] * 1.5  # parity cost

#     # Pandas statistics
#     avg_time = stats_df["Base Read Time"].mean()
#     var_time = stats_df["Base Read Time"].var()

#     messagebox.showinfo(
#         "Statistics",
#         f"Total rows processed: {total_rows}\n"
#         f"Average access time per 10,000 rows: {avg_time:.5f} s\n"
#         f"Variance: {var_time:.6f}"
#     )

#     show_table(stats_df)

# def show_table(df):
#     table_window = tk.Toplevel(window)
#     table_window.title("RAID Access Time Comparison")

#     # Header
#     for col, name in enumerate(df.columns):
#         tk.Label(
#             table_window, text=name, width=15,
#             borderwidth=1, relief="solid"
#         ).grid(row=0, column=col)

#     # Rows
#     for r, row in df.iterrows():
#         for c, value in enumerate(row):
#             text = f"{value:.5f}" if isinstance(value, float) else value
#             tk.Label(
#                 table_window, text=text, width=15,
#                 borderwidth=1, relief="solid"
#             ).grid(row=r + 1, column=c)

# # ------------------ GUI ------------------
# window = tk.Tk()
# window.title("CSV Read / Write RAID Simulation")
# window.geometry("650x450")

# # RAID checkbox variables
# raid0_var = tk.BooleanVar()
# raid1_var = tk.BooleanVar()
# raid5_var = tk.BooleanVar()

# tk.Button(window, text="Select CSV", command=select_file).pack(pady=10)

# tk.Label(window, text="Select RAID Configuration").pack(pady=5)
# tk.Checkbutton(window, text="RAID 0 (Striping)", variable=raid0_var).pack()
# tk.Checkbutton(window, text="RAID 1 (Mirroring)", variable=raid1_var).pack()
# tk.Checkbutton(window, text="RAID 5 (Parity)", variable=raid5_var).pack()

# tk.Button(
#     window,
#     text="Read CSV & Show RAID Stats",
#     command=read_write_csv
# ).pack(pady=15)

# window.mainloop()









import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import time

file_path = ""
CHUNK_SIZE = 10000
LOG_FILE = "raid_performance.csv"

# ------------------ Functions ------------------
def select_file():
    global file_path
    file_path = filedialog.askopenfilename(filetypes=[("CSV files", "*.csv")])
    if file_path:
        messagebox.showinfo("Info", "CSV file selected!")

def read_write_csv():
    if file_path == "":
        messagebox.showerror("Error", "Select a CSV first!")
        return

    read_times = []
    write_times = []
    total_rows = 0

    # Read CSV in chunks
    for chunk in pd.read_csv(file_path, chunksize=CHUNK_SIZE):
        start = time.perf_counter()
        _ = chunk.copy()
        read_times.append(time.perf_counter() - start)

        start = time.perf_counter()
        _ = chunk.copy()
        write_times.append(time.perf_counter() - start)

        total_rows += len(chunk)

    avg_read = sum(read_times) / len(read_times)
    avg_write = sum(write_times) / len(write_times)

    logs = []

    # RAID calculations
    if raid0_var.get():
        read = avg_read * 0.8
        write = avg_write * 0.8
        iops = CHUNK_SIZE / (read + write)
        logs.append(["RAID 0", read, write, iops])

    if raid1_var.get():
        read = avg_read * 2
        write = avg_write * 2
        iops = CHUNK_SIZE / (read + write)
        logs.append(["RAID 1", read, write, iops])

    if raid5_var.get():
        read = avg_read * 1.5
        write = avg_write * 1.5
        iops = CHUNK_SIZE / (read + write)
        logs.append(["RAID 5", read, write, iops])

    # Save logs to CSV
    log_df = pd.DataFrame(
        logs,
        columns=["RAID Type", "Read Time", "Write Time", "Total IOPS"]
    )
    log_df.to_csv(LOG_FILE, index=False)

    messagebox.showinfo(
        "Stats",
        f"Total rows: {total_rows}\n"
        f"Logs exported to {LOG_FILE}"
    )

    show_table(log_df, "RAID Performance Table")

def show_table(df, title):
    table_window = tk.Toplevel(window)
    table_window.title(title)

    for col, name in enumerate(df.columns):
        tk.Label(
            table_window, text=name, width=16,
            borderwidth=1, relief="solid"
        ).grid(row=0, column=col)

    for r, row in df.iterrows():
        for c, value in enumerate(row):
            text = f"{value:.5f}" if isinstance(value, float) else value
            tk.Label(
                table_window, text=text, width=16,
                borderwidth=1, relief="solid"
            ).grid(row=r + 1, column=c)

def load_logs():
    try:
        df = pd.read_csv(LOG_FILE)
        show_table(df, "Loaded RAID Performance Logs")
    except Exception:
        messagebox.showerror("Error", "No log file found. Run simulation first.")

# ------------------ GUI ------------------
window = tk.Tk()
window.title("CSV Read/Write RAID Simulation")
window.geometry("650x450")

raid0_var = tk.BooleanVar()
raid1_var = tk.BooleanVar()
raid5_var = tk.BooleanVar()

tk.Button(window, text="Select CSV", command=select_file).pack(pady=10)

tk.Label(window, text="Select RAID Configuration").pack(pady=5)
tk.Checkbutton(window, text="RAID 0 (Striping)", variable=raid0_var).pack()
tk.Checkbutton(window, text="RAID 1 (Mirroring)", variable=raid1_var).pack()
tk.Checkbutton(window, text="RAID 5 (Parity)", variable=raid5_var).pack()

tk.Button(
    window,
    text="Run RAID Simulation & Export Logs",
    command=read_write_csv
).pack(pady=10)

tk.Button(
    window,
    text="Load RAID Performance Logs",
    command=load_logs
).pack(pady=5)

window.mainloop()


