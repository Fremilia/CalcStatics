import sys
from tkinter import messagebox

def Warnung():
    messagebox.showwarning("Warnung", "Verschwende doch nicht meine Zeit und gib sinnvolle Zahlen an!")

def Warnung_Richtung():
    messagebox.showwarning("Warnung", "Verschwende doch nicht meine Zeit und gib eine sinnvolle Richtung an!")

def Warnung_Beenden():
    messagebox.showwarning("Warnung", "Verschwende doch nicht meine Zeit und gib sinnvolle Zahlen an!\nIch beende das jetzt")
    sys.exit()

def Warnung_Angabe():
    messagebox.showwarning("Warnung", "Verschwende doch nicht meine Zeit und gib eine sinnvolle Angabe an!")
