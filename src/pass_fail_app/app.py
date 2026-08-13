import tkinter as tk
from tkinter import ttk, messagebox

import joblib
import pandas as pd
import seaborn as sns
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from .paths import DATA_FILE, MODEL_FILE, HISTORY_FILE, PASS_MARK

sns.set_style("darkgrid")


def _load_dataset():
    if not DATA_FILE.exists():
        raise FileNotFoundError("Dataset not found. Run the pipeline first.")
    return pd.read_csv(DATA_FILE)


def _load_model():
    if not MODEL_FILE.exists():
        raise FileNotFoundError("Model not found. Run the pipeline first.")
    return joblib.load(MODEL_FILE)


def _load_history():
    if HISTORY_FILE.exists():
        return pd.read_csv(HISTORY_FILE)
    return pd.DataFrame(columns=["Name", "Marks", "Result"])


dataset = _load_dataset()
model = _load_model()
history_df = _load_history()


class PassFailApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Pass/Fail Analysis")
        self.root.geometry("1100x650")
        self.root.minsize(950, 600)

        self._build_layout()
        self._draw_dataset_charts()
        self._draw_history_chart()
        self._refresh_history_table()

    def _build_layout(self):
        left = ttk.Frame(self.root, padding=15)
        left.pack(side="left", fill="y")

        ttk.Label(left, text="Student Pass/Fail Analysis",
                  font=("Segoe UI", 16, "bold")).pack(pady=(0, 15))

        form = ttk.Frame(left)
        form.pack(fill="x", pady=5)

        ttk.Label(form, text="Student Name:").grid(row=0, column=0, sticky="w", pady=5)
        self.name_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.name_var, width=25).grid(row=0, column=1, pady=5)

        ttk.Label(form, text="Marks (0-100):").grid(row=1, column=0, sticky="w", pady=5)
        self.marks_var = tk.StringVar()
        ttk.Entry(form, textvariable=self.marks_var, width=25).grid(row=1, column=1, pady=5)

        btn_frame = ttk.Frame(left)
        btn_frame.pack(fill="x", pady=10)
        ttk.Button(btn_frame, text="Predict", command=self.predict).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Clear", command=self.clear_form).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Clear History", command=self.clear_history).pack(side="left", padx=5)

        self.result_label = tk.Label(
            left, text="Enter marks and click Predict",
            font=("Segoe UI", 14, "bold"), fg="black",
            width=28, height=2, relief="ridge", bg="#eeeeee"
        )
        self.result_label.pack(pady=15)

        self.confidence_label = ttk.Label(left, text="", font=("Segoe UI", 10))
        self.confidence_label.pack()

        ttk.Label(left, text="Your Entries", font=("Segoe UI", 12, "bold")).pack(pady=(20, 5))

        columns = ("Name", "Marks", "Result")
        self.tree = ttk.Treeview(left, columns=columns, show="headings", height=12)
        for col in columns:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=90, anchor="center")
        self.tree.pack(fill="both", expand=True)

        right = ttk.Frame(self.root, padding=10)
        right.pack(side="right", fill="both", expand=True)

        self.notebook = ttk.Notebook(right)
        self.notebook.pack(fill="both", expand=True)

        self.tab_dataset_dist = ttk.Frame(self.notebook)
        self.tab_dataset_hist = ttk.Frame(self.notebook)
        self.tab_history = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_dataset_dist, text="Dataset: Pass/Fail Split")
        self.notebook.add(self.tab_dataset_hist, text="Dataset: Marks Distribution")
        self.notebook.add(self.tab_history, text="Your Entries: Pass/Fail Split")

    def _draw_dataset_charts(self):
        fig1, ax1 = plt.subplots(figsize=(5.5, 4.5))
        counts = dataset["Result"].value_counts()
        colors = ["#4CAF50" if r == "Pass" else "#F44336" for r in counts.index]
        ax1.pie(counts.values, labels=counts.index, autopct="%1.1f%%",
                colors=colors, startangle=90, textprops={"fontsize": 11})
        ax1.set_title(f"Pass/Fail Distribution (n={len(dataset)} students)")
        fig1.tight_layout()
        canvas1 = FigureCanvasTkAgg(fig1, master=self.tab_dataset_dist)
        canvas1.draw()
        canvas1.get_tk_widget().pack(fill="both", expand=True)

        fig2, ax2 = plt.subplots(figsize=(6.5, 4.5))
        sns.histplot(data=dataset, x="Marks", hue="Result", bins=25,
                     palette={"Pass": "#4CAF50", "Fail": "#F44336"},
                     multiple="stack", ax=ax2)
        ax2.axvline(PASS_MARK, color="black", linestyle="--", linewidth=1.5,
                    label=f"Pass mark = {PASS_MARK}")
        ax2.set_title("Marks Distribution Across Dataset")
        ax2.legend()
        fig2.tight_layout()
        canvas2 = FigureCanvasTkAgg(fig2, master=self.tab_dataset_hist)
        canvas2.draw()
        canvas2.get_tk_widget().pack(fill="both", expand=True)

    def _draw_history_chart(self):
        for widget in self.tab_history.winfo_children():
            widget.destroy()

        fig3, ax3 = plt.subplots(figsize=(5.5, 4.5))
        if len(history_df) == 0:
            ax3.text(0.5, 0.5, "No entries yet.\nPredict a student to see stats here.",
                      ha="center", va="center", fontsize=12)
            ax3.axis("off")
        else:
            counts = history_df["Result"].value_counts()
            colors = ["#4CAF50" if r == "Pass" else "#F44336" for r in counts.index]
            ax3.bar(counts.index, counts.values, color=colors)
            ax3.set_title(f"Your Entries: Pass/Fail Count (n={len(history_df)})")
            ax3.set_ylabel("Number of Students")
            for i, v in enumerate(counts.values):
                ax3.text(i, v + 0.05, str(v), ha="center", fontweight="bold")
        fig3.tight_layout()
        canvas3 = FigureCanvasTkAgg(fig3, master=self.tab_history)
        canvas3.draw()
        canvas3.get_tk_widget().pack(fill="both", expand=True)

    def predict(self):
        name = self.name_var.get().strip() or "Unnamed"
        marks_text = self.marks_var.get().strip()

        try:
            marks = float(marks_text)
        except ValueError:
            messagebox.showerror("Invalid input", "Please enter numeric marks (0-100).")
            return

        if marks < 0 or marks > 100:
            messagebox.showerror("Invalid input", "Marks must be between 0 and 100.")
            return

        pred = model.predict([[marks]])[0]
        proba = model.predict_proba([[marks]])[0]
        classes = list(model.classes_)
        confidence = proba[classes.index(pred)] * 100

        if pred == "Pass":
            self.result_label.config(text=f"PASS ✅  ({marks} marks)", bg="#4CAF50", fg="white")
        else:
            self.result_label.config(text=f"FAIL ❌  ({marks} marks)", bg="#F44336", fg="white")

        self.confidence_label.config(text=f"Model confidence: {confidence:.1f}%")

        global history_df
        new_row = pd.DataFrame([{"Name": name, "Marks": marks, "Result": pred}])
        history_df = pd.concat([history_df, new_row], ignore_index=True)
        HISTORY_FILE.parent.mkdir(parents=True, exist_ok=True)
        history_df.to_csv(HISTORY_FILE, index=False)

        self._refresh_history_table()
        self._draw_history_chart()

    def clear_form(self):
        self.name_var.set("")
        self.marks_var.set("")
        self.result_label.config(text="Enter marks and click Predict", bg="#eeeeee", fg="black")
        self.confidence_label.config(text="")

    def clear_history(self):
        if not messagebox.askyesno("Confirm", "Clear all entries in history?"):
            return
        global history_df
        history_df = pd.DataFrame(columns=["Name", "Marks", "Result"])
        if HISTORY_FILE.exists():
            HISTORY_FILE.unlink()
        self._refresh_history_table()
        self._draw_history_chart()

    def _refresh_history_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for _, row in history_df.iterrows():
            self.tree.insert("", "end", values=(row["Name"], row["Marks"], row["Result"]))


def main():
    root = tk.Tk()
    app = PassFailApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
