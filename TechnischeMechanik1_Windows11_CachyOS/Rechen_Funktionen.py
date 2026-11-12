import numpy as np
import matplotlib.pyplot as plt
import matplotlib.style as style
import numpy.linalg
import tkinter as tk
from tkinter import messagebox
import sys
style.use("dark_background")


# 2. Rechenfunktionen

def Richtung_zu_Vorzeichen(Richtung):
    Dict_Richtungen = {"++": [1, 1], "--": [-1, -1], "+-": [1, -1], "-+": [-1, 1]}
    return Dict_Richtungen[Richtung]

def Kraft_Zerlegen(Kraft, Winkel_zu_X, Richtung):
    Kraft_X_Richtung_Anteil, Kraft_Y_Richtung_Anteil = Richtung_zu_Vorzeichen(Richtung)
    if Winkel_zu_X == 0:
        Kraft_X_Anteil, Kraft_Y_Anteil = Kraft*Kraft_X_Richtung_Anteil, 0
    elif Winkel_zu_X == 90:
        Kraft_X_Anteil, Kraft_Y_Anteil = 0, Kraft*Kraft_Y_Richtung_Anteil
    else:
        Kraft_X_Anteil, Kraft_Y_Anteil = Kraft*Kraft_X_Richtung_Anteil*np.cos(np.radians(Winkel_zu_X)), Kraft*Kraft_Y_Richtung_Anteil*np.sin(np.radians(Winkel_zu_X))
    return Kraft_X_Anteil, Kraft_Y_Anteil

def Berechnung_Resultierende(Kräfte_X_Liste, Kräfte_Y_Liste):
    Rx = round(sum(Kräfte_X_Liste), 2)
    Ry = round(sum(Kräfte_Y_Liste), 2)
    Rges = round(float(np.sqrt(Rx**2 + Ry**2)), 2)
    if Rges == 0:
        Winkel_Resultierende = 0
    elif Rx != 0:
        Winkel_Resultierende = np.round(abs(float(np.degrees(np.arctan(Ry/Rx)))), 2)
    else:
        Winkel_Resultierende = 90
    return Rx, Ry, Rges, Winkel_Resultierende

def Eine_Unbekannte_Lösen(Richtung_Unbekannte, X_Gesamt, Y_Gesamt, Winkel_Unbekannte):
    Richtung_Unbekannte_X, Richtung_Unbekannte_Y = Richtung_zu_Vorzeichen(Richtung_Unbekannte)
    if Winkel_Unbekannte != 90 and Winkel_Unbekannte != 0:
        Unbekannte_X_Anteil, Unbekannte_Y_Anteil = Richtung_Unbekannte_X*np.cos(np.radians(Winkel_Unbekannte)), Richtung_Unbekannte_Y*np.sin(np.radians(Winkel_Unbekannte))
    elif Winkel_Unbekannte == 90:
        Unbekannte_X_Anteil, Unbekannte_Y_Anteil = 0, Richtung_Unbekannte_Y*np.sin(np.radians(Winkel_Unbekannte))
    elif Winkel_Unbekannte == 0:
        Unbekannte_X_Anteil, Unbekannte_Y_Anteil = Richtung_Unbekannte_X*np.cos(np.radians(Winkel_Unbekannte)), 0

    if abs(Unbekannte_X_Anteil) > 1e-12:
        Ergebnis = ((-1)*X_Gesamt) / Unbekannte_X_Anteil
    elif abs(Unbekannte_Y_Anteil) > 1e-12:
        Ergebnis = ((-1) * Y_Gesamt) / Unbekannte_Y_Anteil
    else:
        return str("Nicht Lösbar")

    #Toleranzschwelle (???)

    tol = 1e-6 * max(1.0, abs(X_Gesamt), abs(Y_Gesamt))
    if abs(Ergebnis * Unbekannte_X_Anteil + X_Gesamt) > tol:
        return str("Nicht Lösbar")
    if abs(Ergebnis * Unbekannte_Y_Anteil + Y_Gesamt) > tol:
        return str("Nicht Lösbar")


    return Ergebnis

def Zwei_Unbbekannte_Lösen(Richtung_Unbekannte, Winkel_Unbekannte, X_Gesamt, Y_Gesamt):
    Unbekannte_X_Liste, Unbekannte_Y_Liste = [], []
    for u in range(0, 2):
        Richtung_Unbekannte_X, Richtung_Unbekannte_Y = Richtung_zu_Vorzeichen(Richtung_Unbekannte[u])
        if Winkel_Unbekannte[u] != 90 and Winkel_Unbekannte[u] != 0:
            Unbekannte_X_Anteil, Unbekannte_Y_Anteil = Richtung_Unbekannte_X*np.cos(np.radians(Winkel_Unbekannte[u])), Richtung_Unbekannte_Y*np.sin(np.radians(Winkel_Unbekannte[u]))
            Unbekannte_X_Liste.append(Unbekannte_X_Anteil)
            Unbekannte_Y_Liste.append(Unbekannte_Y_Anteil)
        elif Winkel_Unbekannte[u] == 0:
            Unbekannte_X_Anteil, Unbekannte_Y_Anteil = Richtung_Unbekannte_X*np.cos(np.radians(Winkel_Unbekannte[u])), 0
            Unbekannte_X_Liste.append(Unbekannte_X_Anteil)
            Unbekannte_Y_Liste.append(Unbekannte_Y_Anteil)
        elif Winkel_Unbekannte[u] == 90:
            Unbekannte_X_Anteil, Unbekannte_Y_Anteil = 0, Richtung_Unbekannte_Y*np.sin(np.radians(Winkel_Unbekannte[u]))
            Unbekannte_X_Liste.append(Unbekannte_X_Anteil)
            Unbekannte_Y_Liste.append(Unbekannte_Y_Anteil)

    Gleichungen = np.array([[Unbekannte_X_Liste[0], Unbekannte_X_Liste[1]],[Unbekannte_Y_Liste[0], Unbekannte_Y_Liste[1]]])
    Werte_Achsen_bekannt = np.array([(-1)*X_Gesamt, (-1)*Y_Gesamt])
    if abs(np.linalg.det(Gleichungen)) < 1e-6:
        return str("Nicht Lösbar")
    try:
        Ergebnis = np.linalg.solve(Gleichungen, Werte_Achsen_bekannt)
        return Ergebnis
    except np.linalg.LinAlgError:
        return str("Nicht Lösbar")


