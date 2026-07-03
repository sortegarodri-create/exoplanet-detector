"""
    Voy a coger las funcionalidades del notebook *01_download_data.ipynb* y convertirlas en funciones
    para que el código sea más reutilizable y se separen mejor las responsabilidades.
    En otras palabras, voy a refactorizar el código.
"""
#IMPORTAR LIBRERÍAS -----------
import lightkurve as lk
import numpy as np

####################################
#DELETE NAN VALUES ------------
#####################################
#la primera función va a ser para eliminar los valores nulos q influirían en la curva de luz en caso de que los haya
def delete_NaN_values(lc_dict: dict):
    for target in lc_dict.keys():
        t_nan = np.isnan(lc_dict[target].time.value).sum()
        f_nan = np.sum(lc_dict[id].flux.mask)
        if t_nan != 0 or f_nan != 0:
            #lo renombro en el mismo, pq en caso de q no haya NaN no se elimina y no se entra aquí
            lc_dict[target] = lc_dict[target].remove_nans()
    return lc_dict
    
####################################
#NORMALIZE -----------------------
####################################
#normaliza los datos, devuelve un objeto normalizado, no lo 'edita'
def normalize_data(lc_dict: dict):
    for target in lc_dict.keys():
        lc_dict[target] = lc_dict[target].normalize()
    return lc_dict
#################################
#REPRESENTAR --------------------
##################################
def show_curve(lc_dict: dict):
    for target in lc_dict.keys():
        lc_dict[target].plot()
    

################################
#SEARCH
#################################
#una función que solamente con el nombre de la estrella, ya la busca 

def search(lc_names: list, author = 'Kepler'):
    search_dict = {}
    for n in lc_names:
        lc_n = lk.search_lightcurve(n, author= author)
        search_dict[n] = lc_n
    return search_dict

##########################
#DOWNLOAD_LC
#################################

def download_lc(lc_dict : dict):
    for target in lc_dict.keys():
        lc_dict[target] = lc_dict[target].download()
    return lc_dict
