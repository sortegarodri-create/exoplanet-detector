"""
Aqui se encuentran las funciones para buscar las estrllas y descargar las curvas de luz
"""
#IMPORTAR LIBRERÍAS -----------
import lightkurve as lk

################################
#SEARCH
#################################
#una función que solamente con el nombre de la estrella, ya la busca 

def search(lc_names: list):
    search_dict = {}
    for n in lc_names:
        lc_n = lk.search_lightcurve(n)
        search_dict[n] = lc_n
    return search_dict

##########################
#DOWNLOAD_LC
###############################
def download_lc(lc_dict : dict):
    for target in lc_dict.keys():
        lc_dict[target] = lc_dict[target].download()
    return lc_dict
