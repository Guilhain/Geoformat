from tests.data.coordinates import loire_coordinates

# - récupère une liste de coordonnées(points) en mètres.
# - récupère un pourcentage de simplification (100% = aucune simplification / 0% = une ligne).

# - calcul le nombre de point qu'il devra rester sur le total:
#   seuil = nombre_de_points_de_base - (nombre_de_points_de_base X pourcentage / 100).

# - calcule l'aire du triangle en partant du 1er point (points 1,2,3):
#   (hauteur X base) / 2.
# - change le point de départ (+1) et calcul l'aire du nouveau triangle.
# - stocke en mémoire tous les aires des triangles.
# - s'arrête de calculer les aires dès qu'il n'y a que deux points de disponible.

# - cherche la plus petite aire, supprime le deuxième point du triangle et le nombre de points restant.
# - même chose jusqu'à ce que le seuil soit atteint.

point_start = coordinates_list[0]
triangle_area_list = []


def triangle_area(triangle):

    pass

def visvalingam(coordinates_list,tolerance):

    coordinates_list_limit = len(coordinates_list) - (len(coordinates_list) * tolerance / 100)
    i = 0
    while i < 3
        triangle_area_list.append()

    triangle_area(triangle_area_list)


if __name__ == '__main__':
    # triangle = [point_a, point_b, point_c]
    visvalingam(loire_coordinates)