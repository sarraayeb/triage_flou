import tkinter as tk
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from skfuzzy import control as ctrl
from modules.fuzzy_model import build_fuzzy_system
from modules.rules import build_rules

class TriageGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Triage Médical Flou")

        self.v = build_fuzzy_system()
        self.ctrl = ctrl.ControlSystem(build_rules(self.v))
        self.sim = ctrl.ControlSystemSimulation(self.ctrl)

        self.entries = {}
        fields = [
            ('temperature', 'Température (°C)', '00.0'),
            ('heart_rate', 'Fréquence cardiaque (bpm)', '0'),
            ('respiratory_rate', 'Fréquence respiratoire (/min)', '0'),
            ('spo2', 'SpO2 (%)', '0'),
            ('systolic_bp', 'Pression systolique (mmHg)', '0'),
            ('pain_score', 'Douleur (0-10)', '0'),
            ('gcs_total', 'GCS (3-15)', '3'),
        ]

        for i, (key, label, default) in enumerate(fields):
            tk.Label(root, text=label).grid(row=i, column=0, sticky='w', padx=5, pady=2)
            entry = tk.Entry(root, width=10)
            entry.insert(0, default)
            entry.grid(row=i, column=1, padx=5, pady=2)
            self.entries[key] = entry

        tk.Button(root, text="Calculer", command=self.compute)\
            .grid(row=7, column=0, columnspan=2, pady=10)

        self.result_label = tk.Label(root, text="", font=('Arial', 14, 'bold'))
        self.result_label.grid(row=8, column=0, columnspan=2)

        self.fig, self.ax = plt.subplots(figsize=(6, 3))
        self.canvas = FigureCanvasTkAgg(self.fig, master=root)
        self.canvas.get_tk_widget().grid(row=9, column=0, columnspan=2, padx=5, pady=5)
        self.canvas.draw()

    def compute(self):
        try:
            for k, entry in self.entries.items():
                self.sim.input[k] = float(entry.get())
        except ValueError:
            self.result_label.config(text="nombres non valides")
            return

        try:
            self.sim.compute()
            g = self.sim.output['gravite']
        except Exception:
            self.result_label.config(text="valeurs hors limites")
            return

        if g < 25:   label = 'Faible'
        elif g < 55: label = 'Modérée'
        elif g < 80: label = 'Élevée'
        else:        label = 'Critique'

        self.result_label.config(text=f"Gravité : {label} ({g:.1f}/100)")

        self.ax.clear()
        v = self.v['gravite']
        for term in v.terms.values():
            self.ax.plot(v.universe, term.mf, label=term.label)
        self.ax.axvline(g, color='red', linestyle='--', label=f'Résultat = {g:.1f}')
        self.ax.set_xlabel('Gravité')
        self.ax.set_ylabel("Degré d'appartenance")
        self.ax.legend()
        self.canvas.draw()