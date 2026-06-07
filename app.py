import tkinter as tk
from tkinter import scrolledtext
import re
import os
import matplotlib.pyplot as plt

from analyzer import *

os.makedirs("figures", exist_ok=True)
os.makedirs("results", exist_ok=True)


# ----------------------------
# MAIN ANALYZE FUNCTION
# ----------------------------
def analyze():

    title = title_entry.get().strip()
    raw_seq = text_box.get("1.0", tk.END)

    if title == "":
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, "ERROR: Title is empty")
        return

    # clean sequence
    seq = re.sub(r"[^ATGCRYSWKMBDHVN]", "", raw_seq.upper())

    length = len(seq)

    if length == 0:
        result_box.delete("1.0", tk.END)
        result_box.insert(tk.END, "ERROR: No valid sequence")
        return

    # analysis
    gc = gc_content(seq)
    cpg = cpg_count(seq)
    cpg_kb = cpg_density(seq)
    oe = obs_exp(seq)
    

    # ---------------- GUI OUTPUT ----------------
    result_text = f"""
========================
Title      : {title}

Length     : {length} bp
GC%        : {gc:.2f}
CpG count  : {cpg}
CpG/kb     : {cpg_kb:.2f}
Obs/Exp    : {oe:.2f}
========================
Reference Guide

GC%
  <35      : Low GC
  35–45    : Moderately low
  45–60    : Typical optimized range
  60–70    : High GC
  >70      : Very high GC

CpG/kb
  <5       : Very low
  5–15     : Low
  15–30    : Moderate
  30–50    : High
  >50      : Very high

Obs/Exp
  <0.3     : Strong CpG depletion
  0.3–0.6  : Moderate depletion
  0.6–1.0  : Near expected frequency
  >1.0     : CpG enriched

Note:
Guidelines are provided for comparative interpretation only.
"""

    result_box.delete("1.0", tk.END)
    result_box.insert(tk.END, result_text)

    # ---------------- FILE SAVE ----------------

    safe_title = re.sub(r"[^a-zA-Z0-9_]", "_", title)

    # TXT SAVE
    with open(f"results/{safe_title}.txt", "w") as f:
        f.write(result_text)

    # FIGURE SAVE
    labels = ["GC%", "CpG/kb", "Obs/Exp"]
    values = [gc, cpg_kb, oe * 100]  # Scale Obs/Exp for better visualization]

    plt.figure()
    plt.bar(labels, values)
    plt.title(f"CpG Analysis of {title}")
    plt.tight_layout()

    plt.savefig(f"figures/{safe_title}.png", dpi=300)
    plt.close()


# ----------------------------
# GUI
# ----------------------------
root = tk.Tk()
root.title("AAV CpG Analyzer v0.2 (Single Mode)")

# Title input
tk.Label(root, text="Title").pack()
title_entry = tk.Entry(root, width=50)
title_entry.pack()

# Sequence input
tk.Label(root, text="Sequence").pack()
text_box = scrolledtext.ScrolledText(root, width=80, height=20)
text_box.pack()

# Button
btn = tk.Button(root, text="Analyze & Save", command=analyze)
btn.pack()

# Output
result_box = scrolledtext.ScrolledText(root, width=80, height=10)
result_box.pack()

root.mainloop()