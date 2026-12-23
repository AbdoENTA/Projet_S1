from data import *
global registration
def  search_vehicle(registration):
        registration=input('cherche: ')
        # an9albo 3la wach kayn wla la
        for i in vehicles:
            if i["registration"]==registration:
                print(i)
                return
        print("le vehicule n'existe pas") 


def display_highest_rate_vehicle():
     grand_tarif=0
     # an9albo 3la akbar tarif
     for i in vehicles:
          if i['daily_rate'] >grand_tarif:
               grand_tarif=i['daily_rate']
     print('le plus grand tarif est de: ',i['brand'],i['model'],'de tarif',grand_tarif)


def display_vehicles():
     for i in vehicles:
        print('les vehicules',i['brand'],i['model'],i['available'])


def display_top_category():
    compteur = {}  
    for i in vehicles:
        cat = i['category']  

        if cat in compteur:
            compteur[cat] = compteur[cat] + 1  
        else:
            compteur[cat] = 1  
    top = ""
    max = 0
    for cat, count in compteur.items():
        if count > max:
            max= count
            top = cat
    print("La catégorie la plus représentée est :", top)
    print("Nombre de véhicules :", max) 