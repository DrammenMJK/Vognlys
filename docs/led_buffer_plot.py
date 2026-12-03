"""Time for a buffer capacitor to fall from 20 V to 10 V while feeding N parallel LED branches.

Each branch is an LED (forward voltage VF) with its own series resistor, sized for
the chosen current at full supply voltage. The load acts as R/N in series with VF:

    V(t) = VF + (V0 - VF) * exp(-t / tau),  tau = C * R / N,  R = (V0 - VF) / I
    t_end = tau * ln((V0 - VF) / (V_END - VF))
"""
import math

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, NullFormatter

V0 = 20.0
V_END = 10.0
VF = 2.5
TARGET_S = 0.1

LED_COUNTS = (3, 5, 10)
CAPACITORS_UF = (100, 220, 470, 1000, 2200, 4700)  # E3 series
CURRENT_MA = np.linspace(1, 10, 200)
Y_TICKS_S = (0.01, 0.02, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 20)

# Ordinal blue ramp, light to dark: larger capacitor = darker line.
COLORS = ("#86b6ef", "#5598e7", "#2a78d6", "#256abf", "#184f95", "#0d366b")


def drop_time_s(capacitance_uf, led_count, current_ma):
    resistance = (V0 - VF) / (current_ma / 1000)
    tau = capacitance_uf * 1e-6 * resistance / led_count
    return tau * math.log((V0 - VF) / (V_END - VF))


fig, axes = plt.subplots(1, len(LED_COUNTS), figsize=(15, 5.5), sharey=True)
for ax, leds in zip(axes, LED_COUNTS):
    for cap, color in zip(CAPACITORS_UF, COLORS):
        ax.plot(CURRENT_MA, drop_time_s(cap, leds, CURRENT_MA), color=color, lw=2, label=f"{cap} µF")
    ax.axhline(TARGET_S, color="#52514e", lw=1, ls="--")
    ax.text(10, TARGET_S * 1.08, f"{TARGET_S} s target", ha="right", color="#52514e", fontsize=9)
    ax.set_yscale("log")
    ax.set_yticks(Y_TICKS_S)
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}"))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.set_title(f"{leds} LEDs", color="#0b0b0b")
    ax.set_xlabel("Current per LED (mA)", color="#52514e")
    ax.grid(True, which="both", color="#e6e5e0", lw=0.6)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)

axes[0].set_ylabel(f"Time from {V0:.0f} V to {V_END:.0f} V (s)", color="#52514e")
axes[-1].legend(title="Capacitor", frameon=False, loc="upper right")
fig.suptitle(f"Buffer capacitor hold-up time (Vf = {VF} V)", color="#0b0b0b")
fig.tight_layout()
fig.savefig("led_buffer_plot.png", dpi=120)
print("Saved led_buffer_plot.png")
