# Zapisz ten kod jako app.py
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random

# Ustawienia strony Streamlit
st.set_page_config(page_title="Generator Świętego Mikołaja", page_icon="🎅", layout="centered")

st.title("🎅 Interaktywny Generator Świętego Mikołaja")
st.write("Dostosuj wygląd Mikołaja za pomocą panelu bocznego i stwórz własną kartkę świąteczną!")

# --- PANEL BOCZNY (KONTROLKI) ---
st.sidebar.header("🎨 Personalizacja Mikołaja")

# 1. Kolor ubrania
kolor_ubrania = st.sidebar.color_picker("Kolor płaszcza i czapki", "#c1121f")

# 2. Styl laski
styl_laski = st.sidebar.selectbox(
    "Styl laski pasterskiej",
    ["Tradycyjna drewniana", "Cukrowa laska (Candy Cane)", "Brak laski"]
)

# 3. Modyfikacja brody i włosów
kolor_brody = st.sidebar.color_picker("Kolor brody i futerka", "#fdf0d5")
rozmiar_brody = st.sidebar.slider("Gęstość / Puszystość brody (rozmiar elementów)", 2.0, 7.0, 4.0, step=0.5)

# Dodatkowe włosy po bokach głowy
czy_dodac_wlosy = st.sidebar.checkbox("Dodaj bujne włosy z boku głowy", value=True)

# --- GENEROWANIE WYKRESU (MATPLOTLIB) ---
fig, ax = plt.subplots(figsize=(8, 10))
ax.set_facecolor('#0d1b2a')  # Granatowe tło

# Ustawienie limitów osi
ax.set_xlim(0, 100)
ax.set_ylim(0, 120)
ax.set_aspect('equal')

# Rysowanie tła (płatki śniegu)
random.seed(42)
for _ in range(80):
    x_snieg = random.uniform(0, 100)
    y_snieg = random.uniform(0, 120)
    if y_snieg > 80:
        rozmiar = random.uniform(3, 6)
    else:
        rozmiar = random.uniform(1, 3)
    ax.scatter(x_snieg, y_snieg, color='white', s=rozmiar, alpha=0.8, zorder=1)

# Funkcja pomocnicza do kół
def narysuj_kolo(ax, x, y, promien, kolor):
    kolo = plt.Circle((x, y), promien, color=kolor, zorder=4)
    ax.add_patch(kolo)

# 1. Strój (płaszcz)
x_płaszcz = [20, 80, 70, 30]
y_płaszcz = [10, 10, 50, 50]
płaszcz = plt.Polygon(np.column_stack((x_płaszcz, y_płaszcz)), color=kolor_ubrania, zorder=2)
ax.add_patch(płaszcz)

# Futerko i pasy
futerko_dol = plt.Rectangle((20, 10), 60, 5, color=kolor_brody, zorder=3)
ax.add_patch(futerko_dol)

pas_pionowy = plt.Rectangle((47, 15), 6, 35, color=kolor_brody, zorder=3)
ax.add_patch(pas_pionowy)

pas_czarny = plt.Rectangle((27, 25), 46, 6, color='black', zorder=3)
ax.add_patch(pas_czarny)

klamra = plt.Rectangle((44, 23), 12, 10, edgecolor='#fbc02d', facecolor='none', linewidth=3, zorder=4)
ax.add_patch(klamra)

# 2. Laska pasterska i ręka
if styl_laski != "Brak laski":
    if styl_laski == "Tradycyjna drewniana":
        kolor_trzonu = '#8b5a2b'
        kolor_luku = '#8b5a2b'
        styl_linii = 'solid'
    else:  # Candy Cane
        kolor_trzonu = '#e63946'
        kolor_luku = '#e63946'
        styl_linii = 'dashed'  # Efekt pasków na zakrzywieniu

    # Trzon laski
    laska_trzon = plt.Rectangle((75, 10), 4, 75, color=kolor_trzonu, zorder=3)
    ax.add_patch(laska_trzon)
    
    # Dodatkowe paski dla cukrowej laski
    if styl_laski == "Cukrowa laska (Candy Cane)":
        for yp in range(15, 85, 10):
            pasek = plt.Rectangle((75, yp), 4, 4, color='white', zorder=4)
            ax.add_patch(pasek)

    # Zakrzywienie laski
    theta = np.linspace(0, np.pi, 50)
    x_luk = 73 + 4 * np.cos(theta)
    y_luk = 85 + 4 * np.sin(theta)
    if styl_laski == "Cukrowa laska (Candy Cane)":
        ax.plot(x_luk, y_luk, color='white', linewidth=8, solid_capstyle='round', zorder=3)
        ax.plot(x_luk, y_luk, color='#e63946', linewidth=8, linestyle=':', solid_capstyle='round', zorder=4)
    else:
        ax.plot(x_luk, y_luk, color=kolor_luku, linewidth=8, solid_capstyle='round', zorder=3)

    # Ręka trzymająca laskę
    rekaw = plt.Polygon(np.column_stack(([58, 77, 75, 58], [38, 43, 48, 43])), color=kolor_ubrania, zorder=3)
    ax.add_patch(rekaw)
    narysuj_kolo(ax, 76, 45, 3.5, kolor_brody)

# 3. Głowa: Twarz, oczy, nos
twarz = plt.Rectangle((38, 55), 24, 20, color='#ffdbac', zorder=3)
ax.add_patch(twarz)

narysuj_kolo(ax, 45, 67, 1.5, 'black')
narysuj_kolo(ax, 55, 67, 1.5, 'black')
narysuj_kolo(ax, 50, 63, 2, '#e07a5f')

# 4. Włosy (opcjonalne bujne boki)
if czy_dodac_wlosy:
    # Lewa strona
    narysuj_kolo(ax, 36, 68, 3.5, kolor_brody)
    narysuj_kolo(ax, 35, 62, 4.0, kolor_brody)
    # Prawa strona
    narysuj_kolo(ax, 64, 68, 3.5, kolor_brody)
    narysuj_kolo(ax, 65, 62, 4.0, kolor_brody)

# 5. Broda
dla_brody_x = [38, 41, 44, 47, 50, 53, 56, 59, 62, 41, 44, 47, 50, 53, 56, 59, 44, 47, 50, 53, 56, 47, 50, 53, 50]
dla_brody_y = [55, 53, 51, 50, 49, 50, 51, 53, 55, 47, 45, 44, 43, 44, 45, 47, 41, 39, 38, 39, 41, 35, 33, 35, 30]

for i in range(len(dla_brody_x)):
    narysuj_kolo(ax, dla_brody_x[i], dla_brody_y[i], rozmiar_brody, kolor_brody)

# 6. Czapka
x_czapka = [36, 64, 50]
y_czapka = [75, 75, 100]
czapka = plt.Polygon(np.column_stack((x_czapka, y_czapka)), color=kolor_ubrania, zorder=4)
ax.add_patch(czapka)

narysuj_kolo(ax, 50, 100, 3.5, kolor_brody)

futerko_czapki = plt.Rectangle((35, 72), 30, 5, color=kolor_brody, zorder=5)
ax.add_patch(futerko_czapki)

plt.axis('off')

# Wyświetlenie obrazu w aplikacji Streamlit
st.pyplot(fig)
