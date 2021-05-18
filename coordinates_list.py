def coordinates_to_vertex_list(coordinates):
    if isinstance(coordinates[0], (list, tuple)):
        if isinstance(coordinates[0][0], (float, int)):
            yield coordinates
        elif isinstance(coordinates[0][0], (list, tuple)):
            for sub_coordinates in coordinates:
                for sub_sub_coordinates in coordinates_to_vertex_list(sub_coordinates):
                    yield sub_sub_coordinates
    elif isinstance(coordinates[0], (float, int)):
        yield [coordinates]

