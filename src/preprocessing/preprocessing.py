"""
    Aquí se encuentran las funciones necesarias para el preprocesamiento.
    Luego, cuando queramos utilizarlas simplemente se importa este script y se llaman, permitiendo la reutilización.
"""
#IMPORTAR LIBRERÍAS -----------
import lightkurve as lk
import numpy as np

####################################
#DELETE NAN VALUES ------------
#####################################
#la primera función va a ser para eliminar los valores nulos q influirían en la curva de luz en caso de que los haya
def delete_nan_values(lc_dict: dict):
    for target in lc_dict.keys():
        t_nan = np.isnan(lc_dict[target].time.value).sum()
        f_nan = np.sum(lc_dict[target].flux.mask)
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


