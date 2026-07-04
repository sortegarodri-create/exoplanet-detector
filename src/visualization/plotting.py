"""
Aquí se encuentra la función que se utiliza para representar las gráficas de las curvas de luz.
"""
#IMPORTAR LIBRERÍAS -----------
import lightkurve as lk

#################################
#REPRESENTAR --------------------
##################################
def show_curve(lc_dict: dict):
    for target in lc_dict.keys():
        lc_dict[target].plot()
    