# Ignorare le righe fino alla 33 (servono per eseguire i test)
from typing import Any, Callable, List, Tuple, Dict, Union
import sys
import math
import images


class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


# Esegue un test e controlla il risultato
def check_test(func: Callable, expected: Any, *args: List[Any]):
    func_str = func.__name__
    args_str = ', '.join(repr(arg) for arg in args)
    try:
        result = func(*args)
        result_str = repr(result)
        expected_str = repr(expected)
        test_outcome = "superato" if (result == expected) else "fallito"
        color = bcolors.OKGREEN if (result == expected) else bcolors.FAIL
        print(f'{color}Test di {func_str} con input {args_str} {test_outcome}. Risultato: {result_str} Atteso: {expected_str}')
    except BaseException as error:
        error_str = repr(error)
        print(f'{bcolors.FAIL}ERRORE: {func_str}({args_str}) => {error_str}')


# Definire una funzione che dato il nome di un file (img_in) contenente un'immagine,
# calcola l'immagine rotata di 90 gradi a destra e invertita rispetto l'asse verticale.
# L'immagine risultante viene salvata nel file con nome indicato come parametro (img_out)
# Per leggere/scrivere l'immagine usare i comandi load/save del modulo "images" visto a lezione.
# Controllare il file risultante per verificare la correttezza della funzione, confrontandolo con
# quello con lo stesso nome nella cartella `riferimento` (non vengono effettuati test automatici)
def img_rotate_right_and_flip_v(img_in: str, img_out : str):
    pass


# Definire una funzione che dato il nome di un file (img_in) contenente un'immagine,
# calcola l'immagine con i canali rosso e blu invertiti.
# L'immagine risultante viene salvata nel file con nome indicato come parametro (img_out)
# Per leggere/scrivere l'immagine usare i comandi load/save del modulo "images" visto a lezione.
# Controllare il file risultante per verificare la correttezza della funzione, confrontandolo con
# quello con lo stesso nome nella cartella `riferimento` (non vengono effettuati test automatici)
def img_invert_channels(img_in: str, img_out : str):
    pass


# Definire una funzione che dato il nome di un file (img_in) contenente un'immagine,
# calcola un'immagine in cui ognuno dei 3 canali è quantizzato su 128 possibili valori (cioè, ogni canale può solo assumere 128 valori anzichè 256).
# Ad esempio, (21, 126, 3) diventa (10, 63, 2)
# L'immagine risultante viene salvata nel file con nome indicato come parametro (img_out)
# Per leggere/scrivere l'immagine usare i comandi load/save del modulo "images" visto a lezione.
# Controllare il file risultante per verificare la correttezza della funzione, confrontandolo con
# quello con lo stesso nome nella cartella `riferimento` (non vengono effettuati test automatici)
def img_quantize(img_in: str, img_out : str):
    pass


# Definire una funzione che dato il nome di un file (img_in) contenente un'immagine,
# calcola un'immagine in cui la metà destra dell'immagine è scambiata con la metà sinistra.
# (Cioè, le colonne nel range [0, N/2] diventano le colonne [N/2, N] nella nuova immagine,
# e le colonne [N, N/2] nella vecchia immagine diventano le colonne [0, N/2] nella nuova immagine).
# Si può assumere che l'immagine abbia un numero di colonne divisibile per 2.
# L'immagine risultante viene salvata nel file con nome indicato come parametro (img_out)
# Per leggere/scrivere l'immagine usare i comandi load/save del modulo "images" visto a lezione.
# Controllare il file risultante per verificare la correttezza della funzione, confrontandolo con
# quello con lo stesso nome nella cartella `riferimento` (non vengono effettuati test automatici)
def img_invert_half(img_in: str, img_out : str):
    pass


# Definire una funzione che dato il nome di un file (img_in) contenente un'immagine,
# calcola l'immagine corrispondente in scala di grigi.
# Per fare ciò, se R è il canale del rosso, G del verde, e B del blu, rimpiazzare ogni canale
# con il valore 0.2126*R + 0.7152*G + 0.0722*B.
# Attenzione: Il valore di ciascun canale deve essere un intero.
# L'immagine risultante viene salvata nel file con nome indicato come parametro (img_out)
# Per leggere/scrivere l'immagine usare i comandi load/save del modulo "images" visto a lezione.
# Controllare il file risultante per verificare la correttezza della funzione, confrontandolo con
# quello con lo stesso nome nella cartella `riferimento` (non vengono effettuati test automatici)
def img_grayscale(img_in: str, img_out: str):
    pass


# Definire una funzione che dato il nome di un file (img_in) contenente un'immagine,
# ruota l'immagine (tenendo fisso il centro) di un certo numero di gradi centigradi
# specificato come parametro (theta).
# Per fare ciò, utilizzare la seguente formula:
#   - Se ruotiamo l'immagine di un angolo theta, il pixel che si trova alle coordinate (x, y),
#     nell'immagine ruotata si troverà alle coordinate (x*cos(theta) + y*sin(theta), -x*sin(theta) + y*cos(theta))
# Attenzione: controllare la documentazione per vedere cosa richiedono in input le funzioni
# math.sin e math.cos
# L'immagine risultante viene salvata nel file con nome indicato come parametro (img_out)
# Per leggere/scrivere l'immagine usare i comandi load/save del modulo "images" visto a lezione.
# Controllare il file risultante per verificare la correttezza della funzione, confrontandolo con
# quello con lo stesso nome nella cartella `riferimento` (non vengono effettuati test automatici)
def img_rotate(img_in: str, theta: float, img_out: str):
    pass


# Definire una funzione che disegna un cerchio centrato in (x,y) e di raggio r,
# su una immagine presa in input e la ri-scrive in output.
# Per disegnare il cerchio, testiamo se un punto è all'interno del cerchio o no,
# guardando se la distanza dal center è <= raggio. Nel caso settiamo il colore c.
# Il centro di ogni pixel è translato di 0.5 rispetto agli indici dei pixels.
def img_circle(img_in: str, x: float, y: float, r: float, c: Tuple, img_out: str):
    pass


# Definire una funzione che applica aggiunstamenti di colore ad una immagine.
# In particolare, applichiamo nel'ordine: (a) tinta, (b) contrasto, (c) saturazione.
# Per farlo, priam riportiamo i colori in [0,1] float, poi applichiamo gli updates,
# e poi torniamo in [0,255] intero.
# (a) tinta: pixel *= t
# (b) contrasto: pixel = (pixel - 0.5) * c + 0.5
# (c) saturazione: pixel = (pixel - gray(pixel)) * s + gray(pixel)
def img_colorgrade(img_in: str, t: tuple, c: float, s: float, img_out: str):
    pass


# Definire una funzione che crea un mosaico sui pixel di una immagine. Il mosaico
# ha celle di larghezza n. Per questo esercizio usiamo un colore del quadratino e
# non ci preoccupiamo di fare la media. Inoltre disegniamo anche delle linee nere
# intorno a ogni cella del mosaico.
def img_mosaic(img_in: str, n: int, img_out: str):
    pass


# Definire una funzione che crea un'immagine di dimensione 600x600 (pixels), 
# interamente bianca.
# La funzione prende i seguenti parametri:
#  - points: una lista di coppie, che rappresentano dei punti
#            all'interno dell'immagine. I punti sono rappresentati con coordinate 
#            (x, y), dove (0, 0) è l'angolo in basso a sinistra dell'immagine
#  - d: la dimensione dei punti. Ad esempio, se d=5, i punti sono dei quadrati 5x5.
#       Si può assumere che d sia sempre dispari
#  - c: una tupla rappresentante un colore
#  - outfile: il nome del file su cui scrivere l'immagine
#
# La funzione deve disegnare i punti, e le linee che connettono due punti consecutivi 
# (l'ultimo punto della lista verrà connesso col primo).
# Ad esempio, se:
#  - points = [(10, 30), (14, 99), (0, 2)]
#  - d = 5
#  - c = (0, 0, 0)
#
# La funzione disegnare un punto in ognuna delle coordinate specificate in points. Il 
# punto sarà un quadrato di lato 5x5 (pixels), centrato nel punto specificato nelle coordinate
# e con colore c. Dopodichè, la funzione disegnerà una linea 
# che connette il punto (10, 30) al punto (14, 99), e una linea che connette il punto
# (14, 99) al punto (0, 2). Il colore delle linee è lo stesso dei punti.
#
# Per disegnare una linea fra un generico punto (x1, y1) e un punto (x2, y2), bisogna colorare tutti i punti 
# (x, y), tali che la distanza fra (x1, y1) e (x, y), sommata alla distanza fra (x, y) e (x2, y2), è uguale
# alla distanza fra (x1, y1) e (x2, y2). Per calcolare la distanza, usare la formula 
# distanza = sqrt((x1-x2)**2 + (y1-y2)**2). Fare attenzione alla conversione da float a interi e viceversa.
# (L'eguaglianza dotrebbe essere non un "uguale" ma un "quasi uguale")
#
# Vedere l'esempio riferimento/test_1.png.
#
# Provare a sviluppare una soluzione ottimizzata in cui si evita di scandire tutti i pixel dell'immagine
# per disegnare le linee.
def img_draw(points: List[Tuple[int]], d: int, c: Tuple[int], outfile: str):
    pass


# Implementare una funzione che, sfruttando la funzione sviluppata precedentemente, disegni un quadrato
# da salvare sul file outfile.
def square(outfile: str):
    pass


# Implementare una funzione che, sfruttando la funzione sviluppata precedentemente, disegni una stella a 5 punte,
# da salvare sul file outfile.
def five_point_star(outfile: str):
    pass


# Test funzioni
img_rotate_right_and_flip_v("img1.png", "img1_rotate_flip.png")
img_invert_channels("img1.png", "img1_invert_channels.png")
img_quantize("img1.png", "img1_quantized.png")
img_invert_half("img1.png", "img1_inverted_half.png")
img_grayscale("img2.png", "img2_grayscale.png")
for angle in [-30, 15, 30, 45, 480, -500]:
    img_rotate("img2.png", angle, "img2_rotated_" + str(angle) + ".png")
img_circle("img2.png", 150, 150, 50, (255, 255, 0), "img2_circle.png")
img_colorgrade("img2.png", (0.95, 1.0, 0.95), 1, 1, "img_colorgrade1.png")
img_colorgrade("img2.png", (1.0, 1.0, 1.0), 2, 1, "img_colorgrade2.png")
img_colorgrade("img2.png", (1.0, 1.0, 1.0), 1, 2, "img_colorgrade3.png")
img_colorgrade("img2.png", (0.9, 1.0, 0.9), 2, 0.7, "img_colorgrade4.png")
img_mosaic("img2.png", 16, "img_mosaic.png")
img_draw([(100, 320), (141, 99), (50, 50)], 15, (0, 0, 0), "test_1.png")
img_draw([(0, 320), (141, 99), (500, 50), (14, 26), (500, 12), (300, 152)], 15, (0, 255, 0), "test_2.png")
square("square.png")
five_point_star("fpstar.png")
