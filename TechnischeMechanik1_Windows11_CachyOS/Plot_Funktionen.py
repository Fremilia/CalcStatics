import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
from matplotlib.figure import Figure
style.use("dark_background")

def Rges_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Winkel_Einzelkräfte, Farbe_Hintergrund, Farbe_Vordergrund):
    Figur = Figure(figsize=(2.0, 2.0), dpi=100, facecolor=Farbe_Hintergrund, layout="constrained")
    axes = Figur.add_subplot(111)
    axes.set_facecolor(Farbe_Hintergrund)
    lim = (abs(Rx) + abs(Ry)) or 1


    # Gesamtplot
    Rges_Plot_X_Anteil = [0, Rx]
    Rges_Plot_Y_Anteil = [0, Ry]
    Winkel_Text_Gesamtkraft = np.degrees(np.arctan2(Ry, Rx))
    if Rx < 0:
        Winkel_Text_Gesamtkraft += 180
    axes.plot(Rges_Plot_X_Anteil, Rges_Plot_Y_Anteil, color="blueviolet", linewidth=2,
                 label=f"Resultierende Gesamt = {abs(Rges)}N\nWinkel zur X-Achse = {Winkel_Resultierende}°")
    axes.axhline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    axes.axvline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    axes.set_xlabel("X →", color=Farbe_Vordergrund)
    axes.set_ylabel("Y →", color=Farbe_Vordergrund)
    axes.set_xticks([])
    axes.set_yticks([])
    axes.set_aspect("equal", adjustable="box")
    axes.legend(fontsize="small")
    axes.set_xlim(-lim, lim)
    axes.set_ylim(-lim, lim)
    if Rges != 0:
        if Winkel_Resultierende < 5:
            axes.annotate("", xy=(Rx * 0.99, Ry * 0.99), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="blueviolet", mutation_scale=25, shrinkA=0, shrinkB=0))
        else:
            axes.annotate("", xy=(Rx*1.1, Ry*1.1), xytext=(0, 0),
                         arrowprops=dict(arrowstyle="-|>", color="blueviolet", mutation_scale=25, shrinkA=0, shrinkB=0))
        axes.text(Rx / 2.05, Ry / 2.05, "R gesamt", color="blueviolet", fontsize=10, va="bottom", ha="center",
                     rotation=Winkel_Text_Gesamtkraft, rotation_mode="anchor")
    return Figur

def RyRx_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Winkel_Einzelkräfte, Farbe_Hintergrund, Farbe_Vordergrund):
    Figur = Figure(figsize=(2.0, 2.0), dpi=100, facecolor=Farbe_Hintergrund, layout="constrained")
    axes = Figur.add_subplot(111)
    axes.set_facecolor(Farbe_Hintergrund)
    lim = (abs(Rx) + abs(Ry)) or 1


    if Rx != 0:
        axes.plot([0, Rx], [0, 0], color="blueviolet", linewidth=2, label=f"Rx: {round(abs(Rx), 2)}N")
        axes.annotate("", xy=(Rx*1.1, 0), xytext=(0, 0),
                         arrowprops=dict(arrowstyle="-|>", color="blueviolet", mutation_scale=30, shrinkA=0, shrinkB=0))
        axes.text(Rx / 2, 0, "Rx", color="blueviolet", fontsize=12, va="bottom", ha="center")
    if Ry != 0:
        axes.plot([0, 0], [0, Ry], color="blueviolet", linewidth=2, label=f"Ry: {round(abs(Ry), 2)}N")
        axes.annotate("", xy=(0, Ry*1.1), xytext=(0, 0),
                         arrowprops=dict(arrowstyle="-|>", color="blueviolet", mutation_scale=30, shrinkA=0, shrinkB=0))
        axes.text(0.03 * lim, Ry / 2, "Ry", color="blueviolet", fontsize=12, va="center", ha="left")
    axes.axhline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    axes.axvline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    axes.set_xlim(-lim, lim)
    axes.set_ylim(-lim, lim)
    axes.set_aspect("equal", adjustable="box")
    axes.set_xlabel("X →", color=Farbe_Vordergrund)
    axes.set_ylabel("Y →", color=Farbe_Vordergrund)
    axes.set_xticks([])
    axes.set_yticks([])
    if Rx != 0 or Ry != 0:
        axes.legend(fontsize="small")
    return Figur

def Einzelkraefte_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Winkel_Einzelkräfte, Farbe_Hintergrund, Farbe_Vordergrund):
    Figur = Figure(figsize=(2.0, 2.0), dpi=100, facecolor=Farbe_Hintergrund, layout="constrained")
    axes = Figur.add_subplot(111)
    axes.set_facecolor(Farbe_Hintergrund)
    lim = (abs(Rx) + abs(Ry)) or 1
    lim_k = max(max(abs(x) for x in Kräfte_X_Liste), max(abs(y) for y in Kräfte_Y_Liste), 1) * 1.15

    for i in range (0, len(Kräfte_X_Liste)):
        Einzelkraft_Plot_X_Anteil = [0, Kräfte_X_Liste[i]]
        Einzelkraft_Plot_Y_Anteil = [0, Kräfte_Y_Liste[i]]
        Daten_Einzelkraft_für_Legende = f"Kraft {i+1} = {round(np.sqrt((Kräfte_X_Liste[i])**2+(Kräfte_Y_Liste[i])**2), 2)}N\nWinkel zur X-Achse = {Winkel_Einzelkräfte[i]}°"
        axes.plot(Einzelkraft_Plot_X_Anteil,  Einzelkraft_Plot_Y_Anteil, color="blueviolet", linewidth=2, label=Daten_Einzelkraft_für_Legende)
        Rotation_Text_Einzelkraft = np.degrees(np.arctan2(Kräfte_Y_Liste[i], Kräfte_X_Liste[i]))
        if Kräfte_X_Liste[i] < 0:
            Rotation_Text_Einzelkraft += 180
        axes.text(Kräfte_X_Liste[i]/2, Kräfte_Y_Liste[i]/2, f"Kraft {i+1}", color="blueviolet", fontsize=8, ha="center", va="bottom", rotation=Rotation_Text_Einzelkraft , rotation_mode="anchor")
        axes.annotate("", xy=(Kräfte_X_Liste[i]*1.1, Kräfte_Y_Liste[i]*1.1), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="blueviolet", mutation_scale=30, shrinkA=0, shrinkB=0))
    axes.axhline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    axes.axvline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    axes.set_xlabel("X →", color=Farbe_Vordergrund)
    axes.set_ylabel("Y →", color=Farbe_Vordergrund)
    axes.set_xticks([])
    axes.set_yticks([])
    axes.set_xlim(-lim_k, lim_k)
    axes.set_ylim(-lim_k, lim_k)
    axes.set_aspect("equal", adjustable="box")
    axes.legend(fontsize="small")
    return Figur

def Einzelkraft_Plot(Temp_Liste_Kräfte, Farbe_Hintergrund, Farbe_Vordergrund):
    Figur = Figure(figsize=(2.2, 2.2), dpi=100, facecolor=Farbe_Hintergrund, layout="constrained")
    ax = Figur.add_subplot(111)
    ax.set_facecolor(Farbe_Hintergrund)
    ax.plot([0, Temp_Liste_Kräfte[2]], [0, Temp_Liste_Kräfte[3]], color="blueviolet")
    ax.axhline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    ax.axvline(0, color=Farbe_Vordergrund, linewidth=1, alpha=0.7)
    ax.annotate("", xy=(Temp_Liste_Kräfte[2], Temp_Liste_Kräfte[3]), xytext=(0, 0), arrowprops=dict(arrowstyle="-|>", color="blueviolet", mutation_scale=30, shrinkA=0, shrinkB=0))
    lim = (abs(Temp_Liste_Kräfte[2]) + abs(Temp_Liste_Kräfte[3])) or 1
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xlim(-lim, lim)
    ax.set_ylim(-lim, lim)
    ax.set_aspect("equal")
    ax.set_xlabel("X →", color=Farbe_Vordergrund)
    ax.set_ylabel("Y →", color=Farbe_Vordergrund)
    return Figur
