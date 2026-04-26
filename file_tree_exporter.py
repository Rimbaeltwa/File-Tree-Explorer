import os
import csv
import tkinter as tk
from tkinter import filedialog, messagebox
from pathlib import Path

APP_TITLE = "File Tree Exporter"


def scan_tree(root_path: str):
    root = Path(root_path)
    rows = []
    for current_dir, dirnames, filenames in os.walk(root):
        current = Path(current_dir)
        rel_dir = current.relative_to(root) if current != root else Path(".")

        for d in sorted(dirnames, key=str.lower):
            p = current / d
            rows.append({
                "type": "folder",
                "name": p.name,
                "extension": "",
                "relative_path": str((rel_dir / d)).replace("\\", "/"),
                "full_path": str(p),
            })

        for f in sorted(filenames, key=str.lower):
            p = current / f
            rows.append({
                "type": "file",
                "name": p.name,
                "extension": p.suffix,
                "relative_path": str((rel_dir / f)).replace("\\", "/"),
                "full_path": str(p),
            })
    return rows


def export_txt(rows, output_path):
    with open(output_path, "w", encoding="utf-8") as f:
        for r in rows:
            f.write(f"[{r['type']}] {r['relative_path']}")
            if r["extension"]:
                f.write(f" | extension: {r['extension']}")
            f.write("\n")


def export_csv(rows, output_path):
    with open(output_path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["type", "name", "extension", "relative_path", "full_path"])
        writer.writeheader()
        writer.writerows(rows)


class App:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_TITLE)
        self.root.geometry("640x260")
        self.root.resizable(False, False)

        self.path_var = tk.StringVar()
        self.format_var = tk.StringVar(value="both")

        tk.Label(root, text="Klasör yolu:", font=("Segoe UI", 10)).pack(anchor="w", padx=16, pady=(16, 4))

        row = tk.Frame(root)
        row.pack(fill="x", padx=16)
        tk.Entry(row, textvariable=self.path_var, font=("Segoe UI", 10)).pack(side="left", fill="x", expand=True)
        tk.Button(row, text="Klasör seç", command=self.choose_folder).pack(side="left", padx=(8, 0))

        fmt = tk.LabelFrame(root, text="Çıktı formatı", padx=10, pady=6)
        fmt.pack(fill="x", padx=16, pady=14)
        tk.Radiobutton(fmt, text="TXT", variable=self.format_var, value="txt").pack(side="left", padx=8)
        tk.Radiobutton(fmt, text="CSV", variable=self.format_var, value="csv").pack(side="left", padx=8)
        tk.Radiobutton(fmt, text="İkisi de", variable=self.format_var, value="both").pack(side="left", padx=8)

        tk.Button(root, text="Dosya listesini çıkar", height=2, command=self.run_export).pack(fill="x", padx=16, pady=(4, 8))
        tk.Label(root, text="Seçilen klasörün altındaki tüm klasörleri ve dosyaları listeler.", fg="#555").pack(anchor="w", padx=16)

    def choose_folder(self):
        folder = filedialog.askdirectory(title="Klasör seç")
        if folder:
            self.path_var.set(folder)

    def run_export(self):
        folder = self.path_var.get().strip().strip('"')
        if not folder or not os.path.isdir(folder):
            messagebox.showerror(APP_TITLE, "Geçerli bir klasör yolu gir veya klasör seç.")
            return

        rows = scan_tree(folder)
        root_path = Path(folder)
        default_base = f"{root_path.name}_file_tree"
        out_dir = filedialog.askdirectory(title="Çıktıların kaydedileceği klasörü seç")
        if not out_dir:
            return

        made = []
        try:
            if self.format_var.get() in ("txt", "both"):
                txt_path = Path(out_dir) / f"{default_base}.txt"
                export_txt(rows, txt_path)
                made.append(str(txt_path))
            if self.format_var.get() in ("csv", "both"):
                csv_path = Path(out_dir) / f"{default_base}.csv"
                export_csv(rows, csv_path)
                made.append(str(csv_path))
        except Exception as e:
            messagebox.showerror(APP_TITLE, f"Çıktı oluşturulamadı:\n{e}")
            return

        messagebox.showinfo(APP_TITLE, "Tamamlandı. Oluşturulan dosyalar:\n\n" + "\n".join(made))


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
