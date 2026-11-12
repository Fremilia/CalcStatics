#Main Frontend tkinter lolz
import os
import sys
import customtkinter as ct
import tkinter as tk

from customtkinter import CTkFrame
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

import Rechen_Funktionen
import Warnungen_Funktionen
import Plot_Funktionen


#Initialisierung
app = ct.CTk()
app.title("Technische Mechanik 1 - Statik - Zentrales Kraftsystem - 2D")
app.geometry("1550x850")
app.deiconify()
app.grid_columnconfigure((0), weight=1)
app.grid_rowconfigure((0), weight=1)

#Schriftarten
BASE_DIR = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
ct.FontManager.load_font(os.path.join(BASE_DIR, "fonts", "BitcountInkStatic.ttf"))
Bitcount_Schrift_Groß = ct.CTkFont(family="BitcountInkStatic", size=34)
Bitcount_Schrift_Mittel = ct.CTkFont(family="BitcountInkStatic", size=17)
Bitcount_Schrift_Mittel_Groß = ct.CTkFont(family="BitcountInkStatic", size=25)
Bitcount_Schrift_Klein = ct.CTkFont(family="BitcountInkStatic", size=10)

#Tab Manager
tabview = ct.CTkTabview(master=app, fg_color="#242424", segmented_button_fg_color="#242424", segmented_button_selected_color="#803bff", segmented_button_selected_hover_color="#7c7c8d", segmented_button_unselected_color="#361079", segmented_button_unselected_hover_color="#272732", border_width=4, border_color="#361079", segmented_button_font=Bitcount_Schrift_Klein, corner_radius=20)
tabview.grid(row=0, column=0, padx=10, pady=10, sticky="news")
tabview.add("Startpage")
tabview.add("Bekannte Kräfte einfügen")
tabview.add("Bekannte Kräfte Plotten")
tabview.add("Lösen nach Unbekannten")
tabview.add("Einstellungen")
tabview.set("Startpage")
tabview._segmented_button._buttons_dict["Bekannte Kräfte Plotten"].configure(state="disabled")
tabview._segmented_button._buttons_dict["Lösen nach Unbekannten"].configure(state="disabled")

#Textvariablen
IntroDE = str("Zentrale 2D Kraftsysteme section des Tools. \nMade with genuine hatred for maths.")
TextfeldOL_DE = str("Bei 'bekannte Kräfte einfügen' fügen sie Ihre bekannten Kräfte ein.\nBetrag des Winkels in Grad.\nAusrichtung der Kraft mit Richtung bezüglich zur Achse.\n+ steht für in Achsenrichtung und vice versa.")
TextfeldOR_DE = str("Bei 'Bekannte Kräfte Plotten' können sie Plots\nbezüglich Rx/Ry, Rges und den Einzelkräften ansehen.")
TextfeldUL_DE = str("Bei 'Lösen nach Unbekannten' können sie Unbekannte\neinfügen, und nach diesen Lösen.\nMaximal 2.")
TextfeldUR_DE = str("Bei 'Einstellungen' können sie die Einstellungen ändern.")

#Startpage Startpage Startpage Startpage Startpage Startpage Startpage Startpage
tabview.tab("Startpage").grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7), weight=1)
tabview.tab("Startpage").grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7), weight=1)

#Randfarbe
Border_Color = "#361079"
Color_whitemode_text = "#000000"
Color_darkmode_text = "#dbdbdb"
Einzelplots_weiß_Hintergrund= "#F8F9FA"
Einzelplots_weiß_Vordergrund= "#1C1C1C"
Einzelplots_schwarz_Hintergrund= "#1C1C1C"
Einzelplots_schwarz_Vordergrund= "#dbdbdb"

#Oben Mitte
Textbox_Title_Startpage = ct.CTkTextbox(master=tabview.tab("Startpage"), font=Bitcount_Schrift_Groß, border_color=Border_Color, border_width=2, corner_radius=20)
Textbox_Title_Startpage.grid(row=0, column=3, columnspan=2, rowspan=1,padx=10, pady=10, sticky="ew")
Textbox_Title_Startpage.tag_config("mitte", justify="center")
Textbox_Title_Startpage.insert("1.0", "Startpage\nof a lazy\nStudent tool", "mitte" )
Textbox_Title_Startpage.configure(state="disabled", text_color="#803bff")

#zweite Reihe
Textbox_Start_2 = ct.CTkTextbox(master=tabview.tab("Startpage"), font=Bitcount_Schrift_Mittel_Groß, border_color=Border_Color, border_width=2, corner_radius=20)
Textbox_Start_2.grid(row=1, column=0, columnspan=8, rowspan=3, padx=10, pady=10, sticky="nsew")
Textbox_Start_2.insert("1.0", IntroDE, "mitte")
Textbox_Start_2.configure(state="disabled")

#Oben Links
Textbox_Start_3 = ct.CTkTextbox(master=tabview.tab("Startpage"), font=Bitcount_Schrift_Mittel, border_color=Border_Color, border_width=2, corner_radius=20)
Textbox_Start_3.grid(row=4, column=0, columnspan=4, rowspan=2, padx=10, pady=10, sticky="news")
Textbox_Start_3.insert("1.0", TextfeldOL_DE, "mitte")
Textbox_Start_3.configure(state="disabled")

#Oben Rechts
Textbox_Start_4 = ct.CTkTextbox(master=tabview.tab("Startpage"), font=Bitcount_Schrift_Mittel, border_color=Border_Color, border_width=2, corner_radius=20)
Textbox_Start_4.grid(row=4, column=4, columnspan=4, rowspan=2, padx=10, pady=10, sticky="nsew")
Textbox_Start_4.insert("1.0", TextfeldOR_DE, "mitte")
Textbox_Start_4.configure(state="disabled")

#Unten Links
Textbox_Start_5 = ct.CTkTextbox(master=tabview.tab("Startpage"), font=Bitcount_Schrift_Mittel, border_color=Border_Color, border_width=2, corner_radius=20)
Textbox_Start_5.grid(row=6, column=0, columnspan=4, rowspan=2, padx=10, pady=10, sticky="nsew")
Textbox_Start_5.insert("1.0", TextfeldUL_DE, "mitte")
Textbox_Start_5.configure(state="disabled")

#Unten Rechts
Textbox_Start_6 = ct.CTkTextbox(master=tabview.tab("Startpage"), font=Bitcount_Schrift_Mittel, border_color=Border_Color, border_width=2, corner_radius=20)
Textbox_Start_6.grid(row=6, column=4, columnspan=4, rowspan=2, padx=10, pady=10, sticky="nsew")
Textbox_Start_6.insert("1.0", TextfeldUR_DE, "mitte")
Textbox_Start_6.configure(state="disabled")



#Einstellungen Einstellungen Einstellungen Einstellungen

#Grid Einstellungen
tabview.tab("Einstellungen").grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15), weight=1)
tabview.tab("Einstellungen").grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15), weight=1)

#Light/Darkmode
def colour_change():
    global Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund, Liste_Plot_Canvas
    x = switch_var.get()
    if x == "on":
       ct.set_appearance_mode("light")
       Einzelplots_schwarz_Hintergrund = "#F8F9FA"
       Einzelplots_schwarz_Vordergrund = "#1C1C1C"
       tabview.configure(fg_color="#e3e3e3", segmented_button_fg_color="#e3e3e3")
       Textbox_Start_2.configure(text_color=Color_whitemode_text)
       Textbox_Start_3.configure(text_color=Color_whitemode_text)
       Textbox_Start_4.configure(text_color=Color_whitemode_text)
       Textbox_Start_5.configure(text_color=Color_whitemode_text)
       Textbox_Start_6.configure(text_color=Color_whitemode_text)
       Frame_Einfügeoptionen.configure(fg_color="#F8F9FA")
       Frame_Einelkraftliste.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Frame_Clear_Plot.configure(fg_color="#F8F9FA")
       Plots_Tab.configure(fg_color="#F8F9FA")
       Clear_Button.configure(text_color=Color_whitemode_text)
       Plotten_Button.configure(text_color=Color_whitemode_text)
       Unbekannte_Einfügen_Skip_Button.configure(text_color=Color_whitemode_text)
       Kraft_Einfuege_Box_Header.configure(text_color=Color_whitemode_text)
       Winkel_Box_Header.configure(text_color=Color_whitemode_text)
       Richtung_Box_Header.configure(text_color=Color_whitemode_text)
       Button_Kraft.configure(text_color=Color_whitemode_text)
       switch.configure(text_color=Color_whitemode_text)
       Statistik_Tab.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Statistik_Einzel.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Clear_Button_Plot_Tab.configure(text_color=Color_whitemode_text)
       Eine_Unbekannte_Frame.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Zwei_Unbekannte_Frame.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Button_eine_Unbekannte_Entnehmen.configure(text_color=Color_whitemode_text)
       Clear_Button_Unbekannte_Tab.configure(text_color=Color_whitemode_text)
       Button_zwei_Unbekannte_Entnehmen.configure(text_color=Color_whitemode_text)

    elif x == "off":
       ct.set_appearance_mode("dark")
       tabview.configure(fg_color="#242424", segmented_button_fg_color="#242424")
       Einzelplots_schwarz_Hintergrund = "#1C1C1C"
       Einzelplots_schwarz_Vordergrund = "#dbdbdb"
       Textbox_Start_2.configure(text_color=Color_darkmode_text)
       Textbox_Start_3.configure(text_color=Color_darkmode_text)
       Textbox_Start_4.configure(text_color=Color_darkmode_text)
       Textbox_Start_5.configure(text_color=Color_darkmode_text)
       Textbox_Start_6.configure(text_color=Color_darkmode_text)
       Frame_Einfügeoptionen.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Frame_Einelkraftliste.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Frame_Clear_Plot.configure(fg_color="#1c1c1c")
       Plots_Tab.configure(fg_color="#1c1c1c")
       Clear_Button.configure(text_color=Color_darkmode_text)
       Plotten_Button.configure(text_color=Color_darkmode_text)
       Unbekannte_Einfügen_Skip_Button.configure(text_color=Color_darkmode_text)
       Kraft_Einfuege_Box_Header.configure(text_color=Color_darkmode_text)
       Winkel_Box_Header.configure(text_color=Color_darkmode_text)
       Richtung_Box_Header.configure(text_color=Color_darkmode_text)
       Button_Kraft.configure(text_color=Color_darkmode_text)
       switch.configure(text_color=Color_darkmode_text)
       Statistik_Tab.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Statistik_Einzel.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Clear_Button_Plot_Tab.configure(text_color=Color_darkmode_text)
       Eine_Unbekannte_Frame.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Zwei_Unbekannte_Frame.configure(fg_color=Einzelplots_schwarz_Hintergrund)
       Button_eine_Unbekannte_Entnehmen.configure(text_color=Color_darkmode_text)
       Clear_Button_Unbekannte_Tab.configure(text_color=Color_darkmode_text)
       Button_zwei_Unbekannte_Entnehmen.configure(text_color=Color_darkmode_text)

    for i in range(len(Liste_Einzelkräfte)):
        Liste_Canvas_Einzelkraft[i].get_tk_widget().destroy()
        Figur_Einzelkraft = Plot_Funktionen.Einzelkraft_Plot(Liste_Einzelkräfte[i], Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
        Canvas_Einzelkraft = FigureCanvasTkAgg(Figur_Einzelkraft, master=Frame_Einelkraftliste)
        Canvas_Einzelkraft.draw()
        Canvas_Einzelkraft.get_tk_widget().grid(column=10, row=(i+1) * 4 - 3, rowspan=3, columnspan=3, sticky="nsew")
        Canvas_Einzelkraft.get_tk_widget().configure(width=90, height=90)
        Liste_Canvas_Einzelkraft[i] = Canvas_Einzelkraft

    if Plotten_Button._state == "disabled" and len(Kräfte_Gesamtliste) > 0:
        #Entfernt alte Canvas
        for c in Liste_Plot_Canvas:
            c.get_tk_widget().destroy()
        Liste_Plot_Canvas.clear()
        #Rges Plot
        Res_plot = Plot_Funktionen.Rges_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Liste_Winkel, Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
        Canvas_Rges = FigureCanvasTkAgg(Res_plot, master=Plots_Tab)
        Canvas_Rges.draw()
        Liste_Plot_Canvas.append(Canvas_Rges)
        Canvas_Rges.get_tk_widget().grid(row=2, column=1, sticky="nsew", columnspan=9, rowspan=5)
        #RxRy Plot
        RyRx_plot = Plot_Funktionen.RyRx_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Liste_Winkel, Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
        Canvas_RyRx = FigureCanvasTkAgg(RyRx_plot, master=Plots_Tab)
        Canvas_RyRx.draw()
        Liste_Plot_Canvas.append(Canvas_RyRx)
        Canvas_RyRx.get_tk_widget().grid(row=2, column=11, sticky="nsew", columnspan=9, rowspan=5)

        # Einzelkräfte Plot
        Einzelkraefte_plot = Plot_Funktionen.Einzelkraefte_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Liste_Winkel, Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
        Canvas_Einzelkraefte = FigureCanvasTkAgg(Einzelkraefte_plot, master=Plots_Tab)
        Canvas_Einzelkraefte.draw()
        Liste_Plot_Canvas.append(Canvas_Einzelkraefte)
        Canvas_Einzelkraefte.get_tk_widget().grid(row=2, column=21, sticky="nsew", columnspan=9, rowspan=5)




switch_var = ct.StringVar(value="on")
switch = ct.CTkSwitch(master=tabview.tab("Einstellungen"), text="Farbmodus ändern", command=colour_change, variable=switch_var, onvalue="on", offvalue="off", progress_color="#361079", switch_width=48, switch_height=27, font=Bitcount_Schrift_Mittel)
switch.grid(row=1, column=1, sticky="nsew")
switch.deselect()



#Bekannte einfügen

tabview.tab("Bekannte Kräfte einfügen").grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32), weight=1)
tabview.tab("Bekannte Kräfte einfügen").grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32), weight=1)

Frame_Einfügeoptionen = ct.CTkFrame(master=tabview.tab("Bekannte Kräfte einfügen"), fg_color="#1c1c1c", corner_radius=20)
Frame_Einfügeoptionen.grid(row=1, column=1, sticky="nsew" ,columnspan=31, rowspan=8)
Frame_Einfügeoptionen.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8), weight=1)
Frame_Einfügeoptionen.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30), weight=1)

Kraft_Einfuege_Box_Header = ct.CTkLabel(master=Frame_Einfügeoptionen, font=Bitcount_Schrift_Mittel, text="Bekannte Kraft [N]:")
Kraft_Einfuege_Box_Header.grid(row=1, column=1, sticky="nsew",columnspan=9)
Kraft_Einfuege_Box_Header.configure(state="disabled")
Kraft_Einfuege_Box = ct.CTkEntry(master=Frame_Einfügeoptionen, border_color=Border_Color, border_width=2, corner_radius=15)
Kraft_Einfuege_Box.grid(row=3, column=1, sticky="nsew", columnspan=9, rowspan=1)

Winkel_Box_Header = ct.CTkLabel(master=Frame_Einfügeoptionen, font=Bitcount_Schrift_Mittel, text="Kleinster Winkel zur X-Achse:")
Winkel_Box_Header.grid(row=1, column=11, sticky="nsew",columnspan=9)
Winkel_Box_Header.configure(state="disabled")
Winkel_Box = ct.CTkEntry(master=Frame_Einfügeoptionen, border_color=Border_Color, border_width=2, corner_radius=15)
Winkel_Box.grid(row=3, column=11, sticky="nsew", columnspan=9)

Richtung_Box_Header = ct.CTkLabel(master=Frame_Einfügeoptionen, font=Bitcount_Schrift_Mittel, text="Orientierung zu den Achsen:")
Richtung_Box_Header.grid(row=1, column=21, sticky="nsew",columnspan=9)
Richtung_Box_Header.configure(state="disabled")
Richtung_Box = ct.CTkEntry(master=Frame_Einfügeoptionen, border_color=Border_Color, border_width=2, corner_radius=15)
Richtung_Box.grid(row=3, column=21, sticky="nsew",columnspan=9)

Kräfte_X_Liste = []
Kräfte_Y_Liste = []
Kräfte_Gesamtliste = []
Liste_Winkel = []
Temp_Liste_Werte = ["Kraft", "Winkel", "X kraft", "Y_Kraft", "Richtung_String"]    # eigene Richtung Liste nicht enthalten, da diese automatisch aus dem ++/--/+-/-+ Teil berechnet wird. allerdings der formalität nach in der Temp Liste vorhanden
Liste_Einzelkräfte = []
Liste_Canvas_Einzelkraft = []
Liste_Statistik_Labels = []
Liste_Plot_Canvas = []

class loop_var_scrollframe():
    def __init__(self):
        self.loop_var = 0
    def Plus_one(self):
        self.loop_var += 1
    def get_Number(self):
        return int(self.loop_var)
    def Zero_it(self):
        self.loop_var = 0

loop_Variale_Objekt = loop_var_scrollframe()
Rx, Ry, Rges, Winkel_Resultierende = 0, 0, 0, 0
def Werte_entnehmen():
    while True:
        Kraft = Kraft_Einfuege_Box.get()
        Winkel = Winkel_Box.get()
        Richtung = str(Richtung_Box.get().strip())

        try:
            Kraft = float(Kraft)
            Winkel= float(Winkel)
        except ValueError:
            Warnungen_Funktionen.Warnung()
            Winkel_Box.delete(0, "end")
            Kraft_Einfuege_Box.delete(0, "end")
            return ""

        if Richtung not in ["++", "+-", "-+", "--"]:
            Warnungen_Funktionen.Warnung_Richtung()
            Richtung_Box.delete(0, "end")
            return ""
        Winkel_Box.delete(0, "end")
        Kraft_Einfuege_Box.delete(0, "end")
        Richtung_Box.delete(0, "end")
        break

    Kräfte_Gesamtliste.append(Kraft)
    Temp_Liste_Werte[0] = Kraft

    Liste_Winkel.append(abs(Winkel))
    Temp_Liste_Werte[1] = abs(Winkel)

    Temp_Liste_Werte[4] = Richtung

    X_Kraft, Y_Kraft = Rechen_Funktionen.Kraft_Zerlegen(Temp_Liste_Werte[0], Temp_Liste_Werte[1], Richtung)
    Kräfte_X_Liste.append(X_Kraft)
    Temp_Liste_Werte[2] = X_Kraft
    Kräfte_Y_Liste.append(Y_Kraft)
    Temp_Liste_Werte[3] = Y_Kraft

    loop_Variale_Objekt.Plus_one()



    #Hier wird die Kraft in die sichtbare liste gepackt
    Frame_Kraft_statistik_Zähler = ct.CTkLabel(master=Frame_Einelkraftliste, text=f"Kraft {loop_Variale_Objekt.get_Number()}", font=Bitcount_Schrift_Mittel, text_color="#803bff", anchor="w")
    if loop_Variale_Objekt.get_Number() == 1:
        Frame_Kraft_statistik_Zähler.grid(row=1, column=1, sticky="nsew", columnspan=2)
    else:
        Frame_Kraft_statistik_Zähler.grid(row=loop_Variale_Objekt.get_Number()*4-3, column=1, sticky="nsew",columnspan=2)
    Frame_Kraft_statistik_Zähler.configure(state="disabled")

    Frame_Kraft_statistik_Kraft = ct.CTkLabel(master=Frame_Einelkraftliste, text=f"Kraft = {Kraft}N\nWinkel = {abs(Winkel)}°", font=Bitcount_Schrift_Mittel)
    if loop_Variale_Objekt.get_Number() ==1:
        Frame_Kraft_statistik_Kraft.grid(column=5, row=1, sticky="nsew",columnspan=2)
    else:
        Frame_Kraft_statistik_Kraft.grid(column=5, row=loop_Variale_Objekt.get_Number()*4-3, sticky="nsew",columnspan=2)
    Frame_Kraft_statistik_Kraft.configure(state="disabled")

    Figur_Einzelkraft = Plot_Funktionen.Einzelkraft_Plot(Temp_Liste_Werte, Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
    Canvas_Einzelkraft = FigureCanvasTkAgg(Figur_Einzelkraft, master=Frame_Einelkraftliste)
    Canvas_Einzelkraft.draw()
    if loop_Variale_Objekt.get_Number() == 1:
        Canvas_Einzelkraft.get_tk_widget().grid(column=10, row=1, rowspan=3, columnspan=3, sticky="nsew")
    else:
        Canvas_Einzelkraft.get_tk_widget().grid(column=10, row=loop_Variale_Objekt.get_Number() * 4 - 3, rowspan=3, columnspan=3, sticky="nsew")
    Canvas_Einzelkraft.get_tk_widget().configure(width=90, height=90)
    Liste_Einzelkräfte.append(Temp_Liste_Werte.copy())
    Liste_Canvas_Einzelkraft.append(Canvas_Einzelkraft)

    if loop_Variale_Objekt.get_Number() > 1:
        Trennwand_horizontal = ct.CTkFrame(master=Frame_Einelkraftliste, fg_color="#803bff", width=1, height=4)
        Trennwand_horizontal.grid(column=1, columnspan=12, row=loop_Variale_Objekt.get_Number() * 4 - 4, sticky="ew", pady=5)
    Plotten_Button.configure(state="normal")
    Clear_Button.configure(state="normal")
    global Rx, Ry, Rges, Winkel_Resultierende
    Rx, Ry, Rges, Winkel_Resultierende = Rechen_Funktionen.Berechnung_Resultierende(Kräfte_X_Liste, Kräfte_Y_Liste)

    #Unbekannte Tab kp
    Button_eine_Unbekannte_Entnehmen.configure(state="normal")
    Unbekannte_Einfügen_Skip_Button.configure(state="normal")
    Button_zwei_Unbekannte_Entnehmen.configure(state="normal")
Button_Kraft = ct.CTkButton(master=Frame_Einfügeoptionen, font=Bitcount_Schrift_Mittel, text="Kraft einfügen",fg_color="#803bff", hover_color="#361079", command=Werte_entnehmen, corner_radius=15)
Button_Kraft.grid(row=6, column=1, sticky="nsew",columnspan=29)

Frame_Einelkraftliste = ct.CTkScrollableFrame(master=tabview.tab("Bekannte Kräfte einfügen"), fg_color="#1c1c1c", corner_radius=20, scrollbar_button_color="#803bff", scrollbar_button_hover_color="#361079")
Frame_Einelkraftliste.grid(row=10, column=1, sticky="nsew", columnspan= 15, rowspan=22)
Frame_Einelkraftliste.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12), weight =1)
Frame_Einelkraftliste.grid_columnconfigure((3), weight= 0)
Frame_Einelkraftliste.grid_columnconfigure((8), weight= 0)
Frame_Einelkraftliste.grid_rowconfigure(loop_Variale_Objekt.get_Number()*4, weight=1)
Trennwand_links = ct.CTkFrame(master=Frame_Einelkraftliste, fg_color="#803bff", width=4, height=1)
Trennwand_links.grid(column =3, row =1, sticky="ns",rowspan=999)
Trennwand_links = ct.CTkFrame(master=Frame_Einelkraftliste, fg_color="#803bff", width=4, height=1)
Trennwand_links.grid(column =8, row =1, sticky="ns",rowspan=999)



Frame_Clear_Plot = ct.CTkFrame(master=tabview.tab("Bekannte Kräfte einfügen"), fg_color="#1c1c1c", corner_radius=20)
Frame_Clear_Plot.grid(columnspan= 14, rowspan = 22, sticky= "nsew", row = 10, column= 17)
Frame_Clear_Plot.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12), weight= 1)
Frame_Clear_Plot.grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21), weight= 1)

def Plot_Tab_Wechsel():
    global Statistik_Einzelkraft, Liste_Plot_Canvas, Statistik_RxRy, Statistik_Rges
    tabview.set("Bekannte Kräfte Plotten")
    tabview._segmented_button._buttons_dict["Bekannte Kräfte Plotten"].configure(state="normal")

    for c in Liste_Plot_Canvas:
        c.get_tk_widget().destroy()
    Liste_Plot_Canvas.clear()

    #Rges Plot
    Res_plot = Plot_Funktionen.Rges_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Liste_Winkel,Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
    Canvas_Rges = FigureCanvasTkAgg(Res_plot, master=Plots_Tab)
    Canvas_Rges.draw()
    Liste_Plot_Canvas.append(Canvas_Rges)
    Canvas_Rges.get_tk_widget().grid(row=2, column=1, sticky="nsew",columnspan=9, rowspan=5)
    #RxRy Plot
    RyRx_plot = Plot_Funktionen.RyRx_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Liste_Winkel,Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
    Canvas_RyRx = FigureCanvasTkAgg(RyRx_plot, master=Plots_Tab)
    Canvas_RyRx.draw()
    Liste_Plot_Canvas.append(Canvas_RyRx)
    Canvas_RyRx.get_tk_widget().grid(row=2, column=11, sticky="nsew", columnspan=9, rowspan=5)
    #Einzelkräfte Plot
    Einzelkraefte_plot = Plot_Funktionen.Einzelkraefte_Zeichnen(Rges, Winkel_Resultierende, Rx, Ry, Kräfte_X_Liste, Kräfte_Y_Liste, Liste_Winkel, Einzelplots_schwarz_Hintergrund, Einzelplots_schwarz_Vordergrund)
    Canvas_Einzelkraefte = FigureCanvasTkAgg(Einzelkraefte_plot, master=Plots_Tab)
    Canvas_Einzelkraefte.draw()
    Liste_Plot_Canvas.append(Canvas_Einzelkraefte)
    Canvas_Einzelkraefte.get_tk_widget().grid(row=2, column=21, sticky="nsew", columnspan=9, rowspan=5)
    Plotten_Button.configure(state="disabled")

    Statistik_Rges = ct.CTkLabel(master=Statistik_Tab, font=Bitcount_Schrift_Mittel, text=f"Resultierende: {Rges}N\nWinkel zur X-Achse: {Winkel_Resultierende}°")
    Statistik_Rges.grid(row = 3, column = 3, sticky = "nw", columnspan = 6, rowspan = 1)
    Statistik_Rges.configure(state="disabled")
    Liste_Statistik_Labels.append(Statistik_Rges)

    Statistik_RxRy = ct.CTkLabel(master=Statistik_Tab, font=Bitcount_Schrift_Mittel, text=f"Rx: {Rx}N\nRy: {Ry}N")
    Statistik_RxRy.grid(row=3, column=10, sticky="nw", columnspan = 6, rowspan = 1)
    Statistik_RxRy.configure(state="disabled")
    Liste_Statistik_Labels.append(Statistik_RxRy)

    for o in range(len(Liste_Einzelkräfte)):
        Statistik_Einzelkraft =ct.CTkLabel(master=Statistik_Einzel, font=Bitcount_Schrift_Mittel, anchor="nw", text=f"Kraft {o+1} = {Liste_Einzelkräfte[o][0]}N")
        Statistik_Einzelkraft.grid(row=0+o, column=1)
        Liste_Statistik_Labels.append(Statistik_Einzelkraft)


Plotten_Button = ct.CTkButton(master=Frame_Clear_Plot, font=Bitcount_Schrift_Mittel, text="Plotten", fg_color="#803bff", hover_color="#361079", corner_radius=15, command=Plot_Tab_Wechsel)
Plotten_Button.grid(row= 1, column= 1, sticky= "nsew",columnspan=11, rowspan=6)
Plotten_Button.configure(state="disabled")

def clearen():
    global Kräfte_X_Liste, Kräfte_Y_Liste, Kräfte_Gesamtliste, Liste_Winkel, Temp_Liste_Werte, Liste_Einzelkräfte,Liste_Canvas_Einzelkraft, Frame_Einelkraftliste, loop_Variale_Objekt, Rx, Ry, Rges, Winkel_Resultierende, Plots_Tab, Eine_Unbekannte_Liste, Zwei_Unbekannte_Liste, Liste_Statistik_Labels, Text_Res, Text_RyRx, Text_Einzel, Liste_Plot_Canvas
    tabview._segmented_button._buttons_dict["Bekannte Kräfte Plotten"].configure(state="disabled")
    tabview._segmented_button._buttons_dict["Lösen nach Unbekannten"].configure(state="disabled")
    tabview.set("Bekannte Kräfte einfügen")
    Frame_Einelkraftliste.destroy()
    Plots_Tab.destroy()
    Liste_Plot_Canvas = []
    Kräfte_X_Liste = []
    Kräfte_Y_Liste = []
    Kräfte_Gesamtliste = []
    Liste_Winkel = []
    Temp_Liste_Werte = ["Kraft", "Winkel", "X kraft", "Y_Kraft", "Richtung_String"]  # eigene Richtung Liste nicht enthalten, da diese automatisch aus dem ++/--/+-/-+ Teil berechnet wird. allerdings der formalität nach in der Temp Liste vorhanden
    Liste_Einzelkräfte = []
    Liste_Canvas_Einzelkraft = []
    loop_Variale_Objekt.Zero_it()
    if switch_var.get() == "off":
        Frame_Einelkraftliste = ct.CTkScrollableFrame(master=tabview.tab("Bekannte Kräfte einfügen"), fg_color="#1c1c1c", corner_radius=20, scrollbar_button_color="#803bff", scrollbar_button_hover_color="#361079")
    elif switch_var.get() == "on":
        Frame_Einelkraftliste = ct.CTkScrollableFrame(master=tabview.tab("Bekannte Kräfte einfügen"),fg_color="#F8F9FA", corner_radius=20, scrollbar_button_color="#803bff", scrollbar_button_hover_color="#361079")
    Frame_Einelkraftliste.grid(row=10, column=1, sticky="nsew", columnspan=15, rowspan=22)
    Frame_Einelkraftliste.grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12), weight=1)
    Frame_Einelkraftliste.grid_columnconfigure((3), weight=0)
    Frame_Einelkraftliste.grid_columnconfigure((8), weight=0)
    Trennwand_links = ct.CTkFrame(master=Frame_Einelkraftliste, fg_color="#803bff", width=4, height=1)
    Trennwand_links.grid(column=3, row=1, sticky="ns", rowspan=999)
    Trennwand_links = ct.CTkFrame(master=Frame_Einelkraftliste, fg_color="#803bff", width=4, height=1)
    Trennwand_links.grid(column=8, row=1, sticky="ns", rowspan=999)
    Frame_Einelkraftliste.grid_rowconfigure(loop_Variale_Objekt.get_Number() * 4, weight=1)
    Plots_Tab = ct.CTkFrame(master=tabview.tab("Bekannte Kräfte Plotten"), fg_color= Einzelplots_schwarz_Hintergrund, corner_radius=20)
    Plots_Tab.grid(row=1, rowspan=9, column=1, columnspan=31, sticky="nsew")
    Plots_Tab.columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29,30), weight=1)
    Plots_Tab.rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), weight=1)
    Plots_Tab.rowconfigure((1), weight=0)
    Plotten_Button.configure(state="disabled")
    Clear_Button.configure(state="disabled")
    Rx, Ry, Rges, Winkel_Resultierende = 0, 0, 0, 0

    Text_Res = ct.CTkLabel(master=Plots_Tab, font=Bitcount_Schrift_Mittel, text="Rges")
    Text_Res.grid(row=1, column=1, sticky="ew", columnspan=9)
    Text_Res.configure(state="disabled")

    Text_RyRx = ct.CTkLabel(master=Plots_Tab, font=Bitcount_Schrift_Mittel, text="Ry/Rx")
    Text_RyRx.grid(row=1, column=11, sticky="ew", columnspan=9)
    Text_RyRx.configure(state="disabled")

    Text_Einzel = ct.CTkLabel(master=Plots_Tab, font=Bitcount_Schrift_Mittel, text="Einzelkräfte")
    Text_Einzel.grid(row=1, column=21, sticky="ew", columnspan=9)
    Text_Einzel.configure(state="disabled")



    for p in range(len(Liste_Statistik_Labels)):
        Liste_Statistik_Labels[p].destroy()
    Liste_Statistik_Labels = []

    #Unbekannte Tab
    Button_eine_Unbekannte_Entnehmen.configure(state="disabled")
    Unbekannte_Einfügen_Skip_Button.configure(state="disabled")
    Eine_Gelöste_Unb_Label.configure(text="")
    Eine_Unbekannte_Liste = ["Name", "Winkel", "Richtung"]
    Button_zwei_Unbekannte_Entnehmen.configure(state="disabled")
    Zwei_Unbekannte_Liste = [["Name 1", "Name 2"], ["Winkel 1", "Winkel 2"], ["Richtung 1", "Richtung 2"]]
    Zwei_Unb_Gelöst_Label.configure(text="")

Clear_Button = ct.CTkButton(master=Frame_Clear_Plot, font=Bitcount_Schrift_Mittel, text="Clearen", fg_color="#803bff", hover_color="#361079", corner_radius=15, command=clearen )
Clear_Button.grid(columnspan=11, column=1, rowspan=6, row=8, sticky="nsew")
Clear_Button.configure(state="disabled")

def Tabwechsel_Unbekannte():
    tabview.set("Lösen nach Unbekannten")
    tabview._segmented_button._buttons_dict["Lösen nach Unbekannten"].configure(state="normal")
Unbekannte_Einfügen_Skip_Button= ct.CTkButton(master=Frame_Clear_Plot, font=Bitcount_Schrift_Mittel, text="Unbekannte einfügen", fg_color="#803bff", hover_color="#361079", corner_radius=15, command=Tabwechsel_Unbekannte)
Unbekannte_Einfügen_Skip_Button.grid(columnspan=11, column=1, row=15, rowspan=6, sticky="nsew")
Unbekannte_Einfügen_Skip_Button.configure(state="disabled")


#Plotten tab

tabview.tab("Bekannte Kräfte Plotten").grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32), weight=1)
tabview.tab("Bekannte Kräfte Plotten").grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32), weight=1)

Plots_Tab = ct.CTkFrame(master=tabview.tab("Bekannte Kräfte Plotten"), fg_color= Einzelplots_schwarz_Hintergrund, corner_radius=20)
Plots_Tab.grid(row=1, rowspan=9, column=1, columnspan=31, sticky="nsew")
Plots_Tab.columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30), weight=1)
Plots_Tab.rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8,9,10,11,12,13,14), weight=1)
Plots_Tab.rowconfigure((1), weight=0)

Text_Res = ct.CTkLabel(master=Plots_Tab, font=Bitcount_Schrift_Mittel, text="Rges")
Text_Res.grid(row=1, column=1, sticky="ew", columnspan=9)
Text_Res.configure(state="disabled")

Text_RyRx = ct.CTkLabel(master=Plots_Tab, font=Bitcount_Schrift_Mittel, text="Ry/Rx")
Text_RyRx.grid(row=1, column=11, sticky="ew", columnspan=9)
Text_RyRx.configure(state="disabled")

Text_Einzel = ct.CTkLabel(master=Plots_Tab, font=Bitcount_Schrift_Mittel, text="Einzelkräfte")
Text_Einzel.grid(row=1, column=21, sticky="ew", columnspan=9)
Text_Einzel.configure(state="disabled")

Statistik_Tab = ct.CTkFrame(master=tabview.tab("Bekannte Kräfte Plotten"), fg_color= Einzelplots_schwarz_Hintergrund, corner_radius=20)
Statistik_Tab.grid(column=1, columnspan=31, sticky="nsew", rowspan=20, row=11)
Statistik_Tab.columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30), weight=1)
Statistik_Tab.rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17), weight=1)

Statistik_Einzel =ct.CTkScrollableFrame(master=Statistik_Tab, fg_color= Einzelplots_schwarz_Hintergrund, corner_radius=20, scrollbar_button_color="#803bff", scrollbar_button_hover_color="#361079")
Statistik_Einzel.grid(row=2, column= 24, columnspan = 8, sticky = "nwse", rowspan = 15)

Clear_Button_Plot_Tab = ct.CTkButton(master=Statistik_Tab, font=Bitcount_Schrift_Mittel, text="Clearen", fg_color="#803bff", hover_color="#361079", corner_radius=40, command=clearen )
Clear_Button_Plot_Tab.grid(column=1, row=2, sticky="nsew", columnspan=1, rowspan=14)



#Unbekannte einfügen
tabview.tab("Lösen nach Unbekannten").grid_columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32), weight=1)
tabview.tab("Lösen nach Unbekannten").grid_rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31), weight=1)


Eine_Unbekannte_Liste= ["Name","Winkel","Richtung"]
def eine_unbekannte_entnehmen():
    global Gelöste_Unbekannte
    while True:
        Name_der_Unbekannte = Name_Unbekannte.get()
        Richtung_der_Unbekannte = Richtung_Unbekannte.get()
        Winkel_der_Unbekannte = Winkel_Unbekannte.get()

        try:
            Winkel_der_Unbekannte = abs(float(Winkel_der_Unbekannte))

        except ValueError:
            Warnungen_Funktionen.Warnung()
            Winkel_Unbekannte.delete(0, 'end')
            return ""

        if Richtung_der_Unbekannte not in ["++", "+-", "-+", "--"]:
            Warnungen_Funktionen.Warnung_Richtung()
            Richtung_Unbekannte.delete(0, "end")
            return ""
        Name_Unbekannte.delete(0, 'end')
        Richtung_Unbekannte.delete(0, 'end')
        Winkel_Unbekannte.delete(0, 'end')
        break

    Eine_Unbekannte_Liste[0] = Name_der_Unbekannte
    Eine_Unbekannte_Liste[1] = Winkel_der_Unbekannte
    Eine_Unbekannte_Liste[2] = Richtung_der_Unbekannte

    Gelöste_Unbekannte = Rechen_Funktionen.Eine_Unbekannte_Lösen(Richtung_der_Unbekannte, sum(Kräfte_X_Liste), sum(Kräfte_Y_Liste), Winkel_der_Unbekannte)
    if isinstance(Gelöste_Unbekannte, str):
        Eine_Gelöste_Unb_Label.configure(text=Gelöste_Unbekannte)

    else:
        Gelöste_Unbekannte = round(float(Gelöste_Unbekannte),2)
        Eine_Gelöste_Unb_Label.configure(text=f"Die Kraft der Unbekannten {Eine_Unbekannte_Liste[0]} \nbeträgt {Gelöste_Unbekannte}N")

Zwei_Unbekannte_Liste= [["Name 1","Name 2"], ["Winkel 1", "Winkel 2"], ["Richtung 1", "Richtung 2"]]
def zwei_unbekannte_entnehmen():
    global Gelöste_Unbekannte_eins, Gelöste_Unbekannte_zwei
    while True:
        Name_der_Unbekannte_eins = Name_Unbekannte_mehrere.get()
        Name_der_Unbekannte_zwei = Name_Unbekannte_mehrere2.get()
        Richtung_der_Unbekannte_eins = Richtung_Unbekannte_mehrere.get()
        Richtung_der_Unbekannte_zwei = Richtung_Unbekannte_mehrere2.get()
        Winkel_der_Unbekannte_eins = Winkel_Unbekannte_mehrere.get()
        Winkel_der_Unbekannte_zwei = Winkel_Unbekannte_mehrere2.get()

        try:
            Winkel_der_Unbekannte_eins = abs(float(Winkel_der_Unbekannte_eins))

        except ValueError:
            Warnungen_Funktionen.Warnung()
            Winkel_Unbekannte_mehrere.delete(0, 'end')
            return ""

        if Richtung_der_Unbekannte_eins not in ["++", "+-", "--", "-+"]:
            Warnungen_Funktionen.Warnung_Richtung()
            Richtung_Unbekannte_mehrere.delete(0, 'end')
            return ""

        try:
            Winkel_der_Unbekannte_zwei = abs(float(Winkel_der_Unbekannte_zwei))

        except ValueError:
            Warnungen_Funktionen.Warnung()
            Winkel_Unbekannte_mehrere2.delete(0, 'end')
            return ""

        if Richtung_der_Unbekannte_zwei not in ["++", "+-", "--", "-+"]:
            Warnungen_Funktionen.Warnung_Richtung()
            Richtung_Unbekannte_mehrere2.delete(0, 'end')
            return ""

        Name_Unbekannte_mehrere.delete(0, 'end')
        Name_Unbekannte_mehrere2.delete(0, 'end')
        Richtung_Unbekannte_mehrere.delete(0, 'end')
        Richtung_Unbekannte_mehrere2.delete(0, 'end')
        Winkel_Unbekannte_mehrere.delete(0, 'end')
        Winkel_Unbekannte_mehrere2.delete(0, 'end')
        break

    Zwei_Unbekannte_Liste[0][0] = Name_der_Unbekannte_eins
    Zwei_Unbekannte_Liste[0][1] = Name_der_Unbekannte_zwei
    Zwei_Unbekannte_Liste[1][0] = Winkel_der_Unbekannte_eins
    Zwei_Unbekannte_Liste[1][1] = Winkel_der_Unbekannte_zwei
    Zwei_Unbekannte_Liste[2][0] = Richtung_der_Unbekannte_eins
    Zwei_Unbekannte_Liste[2][1] = Richtung_der_Unbekannte_zwei

    Gelöste_Unbekannte_mehrere = Rechen_Funktionen.Zwei_Unbbekannte_Lösen( Zwei_Unbekannte_Liste[2], Zwei_Unbekannte_Liste[1], sum(Kräfte_X_Liste), sum(Kräfte_Y_Liste) )
    if isinstance(Gelöste_Unbekannte_mehrere, str):
        Zwei_Unb_Gelöst_Label.configure(text=Gelöste_Unbekannte_mehrere)
    else:
        Zwei_Unb_Gelöst_Label.configure(text=f"Die Kraft der Unbekannten {Zwei_Unbekannte_Liste[0][0]} \nbeträgt {round(Gelöste_Unbekannte_mehrere[0], 2)}N\n\nDie Kraft der Unbekannten {Zwei_Unbekannte_Liste[0][1]}\nbeträgt {round(Gelöste_Unbekannte_mehrere[1], 2)}N")

Clear_Button_Unbekannte_Tab = ct.CTkButton(master=tabview.tab("Lösen nach Unbekannten"),font=Bitcount_Schrift_Mittel, text="Clearen", fg_color="#803bff", hover_color="#361079", corner_radius=50, command=clearen)
Clear_Button_Unbekannte_Tab.grid(row=27, column=1, rowspan=4, columnspan= 15 , sticky="nsew")

Eine_Unbekannte_Frame = ct.CTkFrame(master=tabview.tab("Lösen nach Unbekannten"), fg_color=Einzelplots_schwarz_Hintergrund, corner_radius=20)
Eine_Unbekannte_Frame.grid(row=1, column=1, rowspan=25,columnspan=15, sticky="nsew")
Eine_Unbekannte_Frame.rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13,14,15,16,17,18,19, 20, 21, 22, 23, 24), weight=1)
Eine_Unbekannte_Frame.columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), weight=1)

Label_eine_unbekannte = ct.CTkLabel(master=Eine_Unbekannte_Frame, font=Bitcount_Schrift_Mittel_Groß, text="Eine Unbekannte")
Label_eine_unbekannte.grid(row=1, column=1, rowspan=1, sticky="nsew", columnspan=13)
Label_eine_unbekannte.configure(state="disabled")

header_Name_Unbekannte = ct.CTkLabel(master=Eine_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Name der Unbekannten")
header_Name_Unbekannte.grid(row = 2, column =1, sticky = "nsew", columnspan = 6, rowspan= 1)
header_Name_Unbekannte.configure(state="disabled")
Name_Unbekannte = ct.CTkEntry(master=Eine_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Name_Unbekannte.grid(row = 3, column = 1, sticky = "nsew", columnspan = 6, rowspan = 1)

header_Richtung_Unbekannte = ct.CTkLabel(master=Eine_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Richtung der Unbekannten")
header_Richtung_Unbekannte.grid(row = 2, column=8, rowspan=1, columnspan = 6, sticky = "nsew")
header_Richtung_Unbekannte.configure(state="disabled")
Richtung_Unbekannte = ct.CTkEntry(master=Eine_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Richtung_Unbekannte.grid(row=3, column=8, sticky="nsew", columnspan = 6, rowspan = 1)

header_Winkel_Unbekannte = ct.CTkLabel(master=Eine_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Winkel der Unbekannten zur X-Achse")
header_Winkel_Unbekannte.grid(row=5, column = 1, sticky = "nsew", columnspan = 6, rowspan = 1)
header_Winkel_Unbekannte.configure(state="disabled")
Winkel_Unbekannte = ct.CTkEntry(master=Eine_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Winkel_Unbekannte.grid(row=6, column = 1, sticky = "nsew", columnspan = 6, rowspan = 1)

Button_eine_Unbekannte_Entnehmen = ct.CTkButton(master=Eine_Unbekannte_Frame,  font=Bitcount_Schrift_Mittel, text="Lösen", fg_color="#803bff", hover_color="#361079", corner_radius=40, command=eine_unbekannte_entnehmen)
Button_eine_Unbekannte_Entnehmen.grid(row=5, rowspan=2, sticky="nsew", column=8, columnspan = 6)
Button_eine_Unbekannte_Entnehmen.configure(state="disabled")

Eine_Gelöste_Unb_Label = ct.CTkLabel(master=Eine_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="")
Eine_Gelöste_Unb_Label.grid(row=7, rowspan=2, sticky="nsew", column=1, columnspan=13)



Zwei_Unbekannte_Frame = ct.CTkFrame(master=tabview.tab("Lösen nach Unbekannten"), fg_color=Einzelplots_schwarz_Hintergrund, corner_radius=20)
Zwei_Unbekannte_Frame.grid(row=1, column=17, rowspan=30,columnspan=15, sticky="nsew")
Zwei_Unbekannte_Frame.rowconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13,14,15,16,17,18,19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29), weight=1)
Zwei_Unbekannte_Frame.columnconfigure((0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14), weight=1)

Label_Zwei_unbekannte = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel_Groß, text="Zwei Unbekannte")
Label_Zwei_unbekannte.grid(row=1, column=1, rowspan=1, sticky="nsew", columnspan=13)
Label_Zwei_unbekannte.configure(state="disabled")

header_Name_Unbekannte_mehrere = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Name der Unbekannten 1")
header_Name_Unbekannte_mehrere.grid(row = 2, column =1, sticky = "nsew", columnspan = 6, rowspan= 1)
header_Name_Unbekannte_mehrere.configure(state="disabled")
Name_Unbekannte_mehrere = ct.CTkEntry(master=Zwei_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Name_Unbekannte_mehrere.grid(row = 3, column = 1, sticky = "nsew", columnspan = 6, rowspan = 1)

header_Richtung_Unbekannte_mehrere = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Richtung der Unbekannten 1")
header_Richtung_Unbekannte_mehrere.grid(row = 2, column=8, rowspan=1, columnspan = 6, sticky = "nsew")
header_Richtung_Unbekannte_mehrere.configure(state="disabled")
Richtung_Unbekannte_mehrere = ct.CTkEntry(master=Zwei_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Richtung_Unbekannte_mehrere.grid(row=3, column=8, sticky="nsew", columnspan = 6, rowspan = 1)

header_Winkel_Unbekannte_mehrere = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Winkel der Unbekannten 1 zur X-Achse")
header_Winkel_Unbekannte_mehrere.grid(row=5, column = 1, sticky = "nsew", columnspan = 13, rowspan = 1)
header_Winkel_Unbekannte_mehrere.configure(state="disabled")
Winkel_Unbekannte_mehrere = ct.CTkEntry(master=Zwei_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Winkel_Unbekannte_mehrere.grid(row=6, column = 1, sticky = "nsew", columnspan = 13, rowspan = 1)

header_Name_Unbekannte_mehrere2 = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Name der Unbekannten 2")
header_Name_Unbekannte_mehrere2.grid(row = 8, column =1, sticky = "nsew", columnspan = 6, rowspan= 1)
header_Name_Unbekannte_mehrere2.configure(state="disabled")
Name_Unbekannte_mehrere2 = ct.CTkEntry(master=Zwei_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Name_Unbekannte_mehrere2.grid(row = 9, column = 1, sticky = "nsew", columnspan = 6, rowspan = 1)

header_Richtung_Unbekannte_mehrere2 = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Richtung der Unbekannten 2")
header_Richtung_Unbekannte_mehrere2.grid(row = 8, column=8, rowspan=1, columnspan = 6, sticky = "nsew")
header_Richtung_Unbekannte_mehrere2.configure(state="disabled")
Richtung_Unbekannte_mehrere2 = ct.CTkEntry(master=Zwei_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Richtung_Unbekannte_mehrere2.grid(row=9, column=8, sticky="nsew", columnspan = 6, rowspan = 1)

header_Winkel_Unbekannte_mehrere2 = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="Winkel der Unbekannten 2 zur X-Achse")
header_Winkel_Unbekannte_mehrere2.grid(row=11, column = 1, sticky = "nsew", columnspan = 13, rowspan = 1)
header_Winkel_Unbekannte_mehrere2.configure(state="disabled")
Winkel_Unbekannte_mehrere2 = ct.CTkEntry(master=Zwei_Unbekannte_Frame, border_color=Border_Color, border_width=2, corner_radius=15)
Winkel_Unbekannte_mehrere2.grid(row=12, column = 1, sticky = "nsew", columnspan = 13, rowspan = 1)

Button_zwei_Unbekannte_Entnehmen = ct.CTkButton(master=Zwei_Unbekannte_Frame,  font=Bitcount_Schrift_Mittel, text="Lösen", fg_color="#803bff", hover_color="#361079", corner_radius=40, command=zwei_unbekannte_entnehmen)
Button_zwei_Unbekannte_Entnehmen.grid(row=14, rowspan=2, sticky="nsew", column=1, columnspan = 13)
Button_zwei_Unbekannte_Entnehmen.configure(state="disabled")

Zwei_Unb_Gelöst_Label = ct.CTkLabel(master=Zwei_Unbekannte_Frame, font=Bitcount_Schrift_Mittel, text="")
Zwei_Unb_Gelöst_Label.grid(row =17, column=1, sticky="nsew", columnspan = 13, rowspan=2)

app.mainloop()
