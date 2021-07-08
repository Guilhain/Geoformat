from geoformat_lib.geoprocessing.measure.area import triangle_area

# - récupère une liste de coordonnées(points) en mètres.
# - récupère une tolérance (superficie minimale à afficher).

# - calcule l'aire du triangle en partant du 1er point (points 1,2,3):
#   (hauteur X base) / 2.
# - change le point de départ (+1) et calcul l'aire du nouveau triangle.
# - stocke en mémoire tous les aires des triangles.
# - s'arrête de calculer les aires dès qu'il n'y a que deux points de disponible.

# - cherche la plus petite aire, supprime le deuxième point du triangle et le nombre de points restant.
# - même chose jusqu'à ce qu'il n'y ait plus rien à simplifier.

# TODO :
#  0\ changer le sens du signe
#  1\ pour des question de perf ajouter une variable a l'entrée de la function visvalingam permettant de transmettre l'air des triangle si on les a déjà calculé (question de perf)
#  2\ recalculer l'air du/des nouveaux triangles créer par la suppression d'une coordonnée

def visvalingam(coordinate_list, tolerance):
    """
    :param coordinate_list:
    :param tolerance:
    :return:
    """

    # if coordinates_list is not empty and have more than 2 coordinates
    if len(coordinate_list) > 2:

        coordinates_idx_with_low_area = []
        nb_coordinates = len(coordinate_list)
        for i_point, point in enumerate(coordinate_list):
            # get points to compute triangular area
            if i_point == 0:
                continue
            elif i_point == nb_coordinates-1:
                break
            else:
                point_a = coordinate_list[i_point-1]

            point_b = point
            point_c = coordinate_list[i_point+1]
            # area calculation
            area = triangle_area(point_a, point_b, point_c)
            print('area', i_point, point, area)
            if area < tolerance:
                coordinates_idx_with_low_area.append(i_point)

        print('point to delete', coordinates_idx_with_low_area)

        if coordinates_idx_with_low_area:
            for idx in reversed(coordinates_idx_with_low_area):
                print('delete this point:', idx, coordinate_list[idx])
                # delete low area
                del coordinate_list[idx]

                recompute_start_idx = idx-2
                recompute_end_idx = idx+2
                # TODO
                #  - do not add point that will be deleted in recompute_area_after_delete_coordinates
                #  - do not recalculate area for triangle after if point delete is second to last
                #  - do not recalculate area for triangle before if point to deleted is at second position to coordinate_list
                recompute_area_after_delete_coordinates = coordinate_list[recompute_start_idx:recompute_end_idx]
                print('recompute coord', recompute_area_after_delete_coordinates) # between 1 and 4 points
                if len(recompute_area_after_delete_coordinates) >= 3:
                    recomputed_area = visvalingam(recompute_area_after_delete_coordinates, tolerance)
                    if len(recomputed_area) != recompute_area_after_delete_coordinates:
                        coordinate_list = coordinate_list[:recompute_start_idx] + recomputed_area + coordinate_list[recompute_end_idx:]
                        print('new coordinate_list:', coordinate_list)
        return coordinate_list



        #         if area > triangle_area_max_point:
        #             triangle_area_max_point = area
        #             index_max_point = i_point
        #
        # if index_max_point is None:
        #     coordinate_list_result = segment
        # else:
        #     coordinate_list_start = [point_start] + coordinate_list_without_start_end_points[:index_max_point+1]
        #     coordinate_list_end = coordinate_list_without_start_end_points[index_max_point:] + [point_end]
        #     segment_start = visvalingam(coordinate_list=coordinate_list_start, tolerance=tolerance)
        #     segment_end = visvalingam(coordinate_list=coordinate_list_end, tolerance=tolerance)
        #     coordinate_list_result = segment_start[:-1] + segment_end

    else:
        coordinate_list_result = coordinate_list

    return coordinate_list_result


