import tkinter as tk
from tkinter import scrolledtext
import json
import threading
import time
from lego_parts_engine import generate_best_parts


LOADING_MESSAGES = [
    "Carefully choosing parts...",
    "Designing your idea...",
    "Building from scratch..."
]


# ✅ Always assume small
def detect_size(text):
    return "small"


def generate():
    user_input = input_box.get("1.0", tk.END).strip()
    size = detect_size(user_input)

    loading = True

    def animate():
        i = 0

        def update():
            nonlocal i
            if not loading:
                return

            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, LOADING_MESSAGES[i % len(LOADING_MESSAGES)])

            i += 1
            root.after(700, update)

        update()

    def run_generation():
        nonlocal loading

        try:
            # 🔥 Generate result
            data = generate_best_parts(user_input, size)
        except Exception as e:
            loading = False
            output_box.delete("1.0", tk.END)
            output_box.insert(tk.END, f"❌ SYSTEM ERROR:\n{str(e)}")
            return

        loading = False
        output_box.delete("1.0", tk.END)

        if not data:
            output_box.insert(tk.END, "❌ Generation failed: no data returned")
            return

        if "error" in data:
            output_box.insert(tk.END, f"❌ {data['error']}\n\n")

            if "validation" in data:
                output_box.insert(tk.END, "=== VALIDATION ===\n")
                output_box.insert(tk.END, json.dumps(data["validation"], indent=2))

            return

        if "instructions" not in data or "parts" not in data:
            output_box.insert(tk.END, "❌ Generation incomplete output")
            return

        # 🔥 Clean header (small UX improvement)
        output_box.insert(tk.END, "LEGO Build Generator\n\n")

        # 🔥 Final build JSON
        output_box.insert(tk.END, "=== FINAL BUILD ===\n\n")
        output_box.insert(tk.END, json.dumps(data, indent=2))

        # 🔥 Validation
        output_box.insert(tk.END, "\n\n=== VALIDATION ===\n")
        output_box.insert(tk.END, json.dumps(data.get("validation", []), indent=2))

        # 🔥 Total pieces
        output_box.insert(
            tk.END,
            f"\n\n=== TOTAL PIECES ===\n{data.get('total_pieces', 0)}\n"
        )

        # 🔥 Instructions
        instructions = data.get("instructions") or []

        output_box.insert(tk.END, "\n\n=== INSTRUCTIONS ===\n")

        for step in instructions:
            output_box.insert(
                tk.END,
                f"\nStep {step.get('step')}: {step.get('title')}\n"
            )
            output_box.insert(
                tk.END,
                f"{step.get('description')}\n"
            )

            placements = step.get("placements", [])
            if placements:
                output_box.insert(tk.END, "Parts:\n")
                for p in placements:
                    output_box.insert(
                        tk.END,
                        f"  - {p.get('part_type')} x{p.get('quantity')}\n"
                    )

    animate()
    threading.Thread(target=run_generation).start()


def copy_output():
    root.clipboard_clear()
    root.clipboard_append(output_box.get("1.0", tk.END))


root = tk.Tk()
root.title("LEGO Generator")
root.geometry("800x700")

tk.Label(root, text="Enter Prompt").pack()

input_box = scrolledtext.ScrolledText(root, height=5)
input_box.pack(fill=tk.BOTH, padx=10, pady=5)

tk.Button(root, text="Generate", command=generate).pack(pady=5)

tk.Label(root, text="Output").pack()

output_box = scrolledtext.ScrolledText(root, height=25)
output_box.pack(fill=tk.BOTH, padx=10, pady=5)

tk.Button(root, text="Copy Output", command=copy_output).pack(pady=5)

root.mainloop()