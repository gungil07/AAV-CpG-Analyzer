import tkinter as tk
from tkinter import scrolledtext
import matplotlib.pyplot as plt
import os

from analyzer import *

os.makedirs("figures", exist_ok=True)


def analyze():
    raw = text_box.get("1.0", tk.END)
    seq = clean_sequence(raw)

    length = len(seq)

    if length == 0:
        return

    gc = gc_content(seq)
    cpg = cpg_count(seq)
    cpg_kb = cpg_density(seq)
    oe = obs_exp(seq)
    score = aav_score(seq)

    # TEXT OUTPUT
    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END,
f"""
Length      : {length}
GC%         : {gc:.2f}
CpG count   : {cpg}
CpG/kb      : {cpg_kb:.2f}
Obs/Exp     : {oe:.2f}
Score       : {score}/100
""")

    # FIGURE OUTPUT
    labels = ["GC%", "CpG/kb", "Obs/Exp", "Score"]
    values = [gc, cpg_kb, oe*10, score]  # scaled for visualization

    plt.figure()
    plt.bar(labels, values)
    plt.title("AAV Sequence Profile")
    plt.ylabel("Value (scaled)")
    plt.tight_layout()

    plt.savefig("figures/profile.png", dpi=300)
    plt.close()


# GUI
root = tk.Tk()
root.title("AAV CpG Analyzer")

text_box = scrolledtext.ScrolledText(root, width=80, height=20)
text_box.pack()

btn = tk.Button(root, text="Analyze", command=analyze)
btn.pack()

result_box = scrolledtext.ScrolledText(root, width=80, height=10)
result_box.pack()

root.mainloop()