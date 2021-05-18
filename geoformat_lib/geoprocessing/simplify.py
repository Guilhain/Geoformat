from geoformat_lib.geoprocessing.simplify.ramer_douglas_peucker import ramer_douglas_peucker
from geoformat_lib.conversion.geometry_conversion import geometry_to_geometry_collection, multi_geometry_to_single_geometry
from tests.data.geometries import POINT, MULTIPOINT, MULTIPOLYGON, GEOMETRYCOLLECTION, POLYGON, LINESTRING, MULTILINESTRING, loire_geometry


def simplify(geometry, tolerance):

    input_geometry_type = geometry["type"]
    # transform geometry in geometry_collection collection
    geometry_collection = geometry_to_geometry_collection(geometry=geometry, bbox=False)
    result_geometry_collection = {"type": 'GeometryCollection', "geometries": []}
    # loop on each geometries
    for geometry_in_collection in geometry_collection['geometries']:
        print(geometry_in_collection)
        in_collection_geometry_coordinates = []
        # if geometry_collection is a multi geometry_collection loop on each single geometry_collection
        for single_geometry in multi_geometry_to_single_geometry(geometry_in_collection, bbox=False):
            # if single geometry_collection is LineString or Polygon we can simplify it
            if single_geometry['type'] in {"LineString", "Polygon"}:
                # create a basic coordinates list to launch ramer douglas peucker in it
                coordinates_list = single_geometry['coordinates']
                if single_geometry['type'] == 'LineString':
                    coordinates_list = [single_geometry['coordinates']]

                # loop on each coordinates
                result_coordinates_list = []
                for coordinates_list in coordinates_list:
                    result_coordinates = (ramer_douglas_peucker(coordinate_list=coordinates_list, tolerance=tolerance))
                    result_coordinates_list.append(result_coordinates)

                if single_geometry['type'] == 'LineString':
                    result_coordinates_list = result_coordinates_list[0]

            # if single_geometry is point (we do nothing)
            else:
                result_coordinates_list = single_geometry['coordinates']

            in_collection_geometry_coordinates.append(result_coordinates_list)
        #
        # if 'Multi' not in geometry_in_collection['type']:
        #     in_collection_geometry_coordinates = in_collection_geometry_coordinates[0]
        #
        # result_geometry_in_collection = {"type": geometry_in_collection['type'], "coordinates": in_collection_geometry_coordinates}
        # result_geometry_collection['geometries'].append(result_geometry_in_collection)
        #
        # print(input_geometry_type, result_geometry_collection)
        # if input_geometry_type != 'GeometryCollection':
        #     output_geometry = result_geometry_collection['geometries'][0]
        # else:
        #     output_geometry = result_geometry_collection
        #
        # return output_geometry



if __name__ == '__main__':

    input_geometry = GEOMETRYCOLLECTION
    print('input ', input_geometry)
    print('output', simplify(geometry=input_geometry, tolerance=0))