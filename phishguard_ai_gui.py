
import tkinter as tk
from tkinter import messagebox
import joblib
import ipaddress
from urllib.parse import urlparse

# Load trained AI model
model = joblib.load("phishing_model.pkl")


# Extract the same features used during training
def extract_features(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""

    try:
        ipaddress.ip_address(domain)
        has_ip = 1
    except ValueError:
        has_ip = 0

    features = [
        len(url),
        url.count("."),
        url.count("-"),
        url.count("@"),
        1 if parsed.scheme == "https" else 0,
        has_ip,
        sum(word in url.lower() for word in
            ["login", "verify", "password",
             "banking", "account", "free"]),
        max(0, len(domain.split(".")) - 2)
    ]

    return features


# Scan URL using AI
def scan_url():

    url = entry.get().strip()

    if not url:
        messagebox.showwarning(
            "Warning", "Please enter a URL!"
        )
        return

    features = extract_features(url)

    prediction = model.predict([features])[0]

    if prediction == 1:
        result_label.config(
            text="AI RESULT: POTENTIAL PHISHING",
            fg="#EF4444"
        )
    else:
        result_label.config(
            text="AI RESULT: LEGITIMATE CLASSIFICATION",
            fg="#22C55E"
        )

    note_label.config(
        text="Experimental prediction only. "
             "Not a guarantee of website safety."
    )


def clear_url():

    entry.delete(0, tk.END)

    result_label.config(
        text="Enter a URL to scan",
        fg="#38BDF8"
    )

    note_label.config(text="")


# Create GUI
root = tk.Tk()

root.title("PhishGuard AI Scanner")
root.geometry("600x450")
root.configure(bg="#101827")

title = tk.Label(
    root,
    text="PHISHGUARD AI",
    font=("Arial", 26, "bold"),
    fg="#38BDF8",
    bg="#101827"
)

title.pack(pady=25)

subtitle = tk.Label(
    root,
    text="MACHINE LEARNING PHISHING DETECTOR",
    font=("Arial", 11),
    fg="white",
    bg="#101827"
)

subtitle.pack()

entry = tk.Entry(
    root,
    font=("Arial", 13),
    width=45
)

entry.pack(pady=30)

button_frame = tk.Frame(root, bg="#101827")
button_frame.pack()

scan_button = tk.Button(
    button_frame,
    text="SCAN WITH AI",
    command=scan_url,
    bg="#0284C7",
    fg="white",
    font=("Arial", 11, "bold"),
    width=15
)

scan_button.pack(side=tk.LEFT, padx=8)

clear_button = tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_url,
    bg="#475569",
    fg="white",
    font=("Arial", 11, "bold"),
    width=10
)

clear_button.pack(side=tk.LEFT, padx=8)

result_label = tk.Label(
    root,
    text="Enter a URL to scan",
    font=("Arial", 14, "bold"),
    fg="#38BDF8",
    bg="#101827"
)

result_label.pack(pady=35)

note_label = tk.Label(
    root,
    text="",
    font=("Arial", 9),
    fg="#94A3B8",
    bg="#101827",
    wraplength=500
)

note_label.pack()

footer = tk.Label(
    root,
    text="PhishGuard | AI + Cybersecurity",
    fg="#94A3B8",
    bg="#101827"
)

footer.pack(side=tk.BOTTOM, pady=15)

root.mainloop()
