import copy

from geoformat.geoprocessing.measure.area import triangle_area

# - récupère une liste de coordonnées(points) en mètres.
# - récupère une tolérance (superficie minimale à afficher).

# - calcule l'aire du triangle en partant du 1er point (points 1,2,3):
#   (hauteur X base) / 2.
# - change le point de départ (+1) et calcul l'aire du nouveau triangle.
# - stocke en mémoire tous les aires des triangles.
# - s'arrête de calculer les aires dès qu'il n'y a que deux points de disponible.

# - cherche la plus petite aire, supprime le deuxième point du triangle et le nombre de points restant.
# - même chose jusqu'à ce qu'il n'y ait plus rien à simplifier.


def _recompute_idx_point_with_low_area(_coordinate_list, _idx, _coordinates_idx_with_low_area, _tolerance):
    """
    The aim of this function is to recompute, after a point deletion, triangular area for points after and before
    deleted point if it's possible.
    If area if lower than tolerance we add idx point in coordinates_idx_with_low_area to make deletion.


    :param _coordinate_list:
    :param _idx:
    :param _coordinates_idx_with_low_area:
    :param _tolerance:
    :return: updated coordinates_idx_with_low_area
    """

    # TODO rendre possible l'ordre de suppression des points par poids (taille de l'aire) ?
    # TODO usage des sets VS listes (perf-test)

    # if there are enough coordinates to compute triangle after
    # AND we have not yet decide to delete point before
    if _idx >= 2:
        triangle_before_area = triangle_area(vertex_a=_coordinate_list[_idx - 2], vertex_b=_coordinate_list[_idx - 1],
                                             vertex_c=_coordinate_list[_idx])
        if _idx - 1 not in _coordinates_idx_with_low_area:
            if triangle_before_area < _tolerance:
                _coordinates_idx_with_low_area = _coordinates_idx_with_low_area + [_idx - 1]
        # if point immediately before is in _coordinates_idx_with_low_area we have to recompute new area a this point
        # (because area have change) if new area > _tolerance this before point must be keep in coordinate list
        else:
            if triangle_before_area > _tolerance:
                del _coordinates_idx_with_low_area[_coordinates_idx_with_low_area.index(_idx - 1)]

    # if there are enough coordinates to compute triangle after
    if len(_coordinate_list) - 1 >= _idx + 1:
        triangle_after_area = triangle_area(vertex_a=_coordinate_list[_idx - 1], vertex_b=_coordinate_list[_idx],
                                            vertex_c=_coordinate_list[_idx + 1])
        if triangle_after_area < _tolerance:
            _coordinates_idx_with_low_area = _coordinates_idx_with_low_area + [_idx]

    return _coordinates_idx_with_low_area


def visvalingam_whyatt(coordinate_list, tolerance):
    """
    This function is a generalizatio algorithm.
    It's take a coordinate's list and a tolerance value and return a simplified coordinate's list.

    documentation :
        https://en.wikipedia.org/wiki/Visvalingam%E2%80%93Whyatt_algorithm
        https://bost.ocks.org/mike/simplify/


    :param coordinate_list: coordinate's list
    :param tolerance: minimum area in coordinates units
    :return: simplified coordinates
    """
    coordinate_list = list(coordinate_list)
    # if coordinates_list is not empty and have more than 2 coordinates
    if len(coordinate_list) > 2:

        coordinates_idx_with_low_area = []
        nb_coordinates = len(coordinate_list)
        for i_point, point in enumerate(coordinate_list):
            # get points to compute triangular area
            if i_point == 0:
                continue
            elif i_point == nb_coordinates - 1:
                break
            else:
                point_a = coordinate_list[i_point - 1]

            point_b = point
            point_c = coordinate_list[i_point + 1]
            # area calculation
            area = triangle_area(point_a, point_b, point_c)
            if area < tolerance:
                coordinates_idx_with_low_area.append(i_point)

        # if there is coordinates to delete
        if coordinates_idx_with_low_area:
            # we loop on list until there is coordinates inside
            while coordinates_idx_with_low_area:
                # get idx to coordinates and delete it from while coordinates_idx_with_low_area
                idx = coordinates_idx_with_low_area[-1]
                del coordinates_idx_with_low_area[-1]
                # delete low area coordinates with idx
                del coordinate_list[idx]

                # now we have to recalculated area for triangle before and after deleting point (if it's possible)
                coordinates_idx_with_low_area = _recompute_idx_point_with_low_area(
                    _coordinate_list=coordinate_list,
                    _idx=idx,
                    _coordinates_idx_with_low_area=coordinates_idx_with_low_area,
                    _tolerance=tolerance
                )

    return coordinate_list


def visvalingam_whyatt_2(coordinate_list, tolerance):
    """
    This function is a generalization algorithm.
    It's take a coordinate's list and a tolerance value and return a simplified coordinate's list.

    documentation :
        https://en.wikipedia.org/wiki/Visvalingam%E2%80%93Whyatt_algorithm
        https://bost.ocks.org/mike/simplify/


    :param coordinate_list: coordinate's list
    :param tolerance: minimum area in coordinates units
    :return: simplified coordinates
    """
    coordinate_list = list(coordinate_list)
    # if coordinates_list is not empty and have more than 2 coordinates
    if len(coordinate_list) > 2:
        nb_coordinates = len(coordinate_list)
        i_point = nb_coordinates - 2  # -2 because we start with the second last point
        while i_point > 0:
            i_youhou = 0
            if i_point < len(coordinate_list) - 1:
                while triangle_area(
                    vertex_a=coordinate_list[i_point - 1],
                    vertex_b=coordinate_list[i_point],
                    vertex_c=coordinate_list[i_point + 1]
                    ) < tolerance:
                    del coordinate_list[i_point]  # must be speedtested
                    i_youhou += 1
                    if i_point > len(coordinate_list) - 1 or len(coordinate_list) < 3 or i_point >= len(coordinate_list) - 1:
                        break
            i_point -= 1

    return coordinate_list



def visvalingam_whyatt_3(coordinate_list, tolerance):
    """
    This function is a generalization algorithm.
    It's take a coordinate's list and a tolerance value and return a simplified coordinate's list.

    documentation :
        https://en.wikipedia.org/wiki/Visvalingam%E2%80%93Whyatt_algorithm
        https://bost.ocks.org/mike/simplify/


    :param coordinate_list: coordinate's list
    :param tolerance: minimum area in coordinates units
    :return: simplified coordinates
    """

    def next_vertex_idx(coordinate_list, i_point, nb_coordinates):
        if i_point < nb_coordinates - 1:
            plus_idx = i_point + 1

            while coordinate_list[plus_idx] is None:
                plus_idx += 1

                if plus_idx >= nb_coordinates:
                    plus_idx = None
                    break
        else:
            plus_idx = None

        return plus_idx

    coordinate_list = coordinate_list[:]
    nb_coordinates = len(coordinate_list)
    # if coordinates_list is not empty and have more than 2 coordinates
    if nb_coordinates > 2:
        i_point = nb_coordinates - 2  # -2 because we start with the second last point
        # next_idx = nb_coordinates - 1  # last point of coordinate list
        while i_point > 0:

            vertex_a = coordinate_list[i_point - 1]
            vertex_b = coordinate_list[i_point]
            next_idx = next_vertex_idx(coordinate_list, i_point, nb_coordinates)
            vertex_c = coordinate_list[next_idx]
            it_after_delete_i_point = 0
            while triangle_area(
                    vertex_a=vertex_a,
                    vertex_b=vertex_b,
                    vertex_c=vertex_c
            ) < tolerance:
                # del coordinate_list[i_point]  # must be speedtested
                # i_point vertex become None
                if it_after_delete_i_point == 0:
                    coordinate_list[i_point] = None
                else:
                    coordinate_list[after_i_point] = None
                it_after_delete_i_point += 1

                # check triangle after
                after_i_point = i_point + it_after_delete_i_point
                # recompute triangle after deleted i_point vertex
                vertex_a = coordinate_list[i_point-1]
                vertex_b = coordinate_list[after_i_point]
                if vertex_b is None:
                    break
                # find next vertex index
                next_idx = next_vertex_idx(coordinate_list, after_i_point, nb_coordinates)
                if next_idx is None:
                    break
                vertex_c = coordinate_list[next_idx]

            i_point -= 1

    coordinate_list = [coordinate for coordinate in coordinate_list if coordinate]
    return coordinate_list



