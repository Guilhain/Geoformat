from geoformat_lib.geoprocessing.simplify.ramer_douglas_peucker import ramer_douglas_peucker
from geoformat_lib.conversion.geometry_conversion import geometry_to_geometry_collection, multi_geometry_to_single_geometry
from tests.data.geometries import POINT, MULTIPOLYGON, GEOMETRYCOLLECTION, POLYGON, LINESTRING



def simplify(geometry, tolerance):

    geometry = geometry_to_geometry_collection(geometry, bbox=False)
    print(geometry)
    for geometry in geometry['geometries']:
        print(geometry)
        for single_geometry in multi_geometry_to_single_geometry(geometry, bbox=False):
            if single_geometry['type'] in {"LineString", "Polygon"}:
                coordinates_list = single_geometry['coordinates']
                if single_geometry['type'] == 'LineString':
                    coordinates_list = [single_geometry['coordinates']]

                for coordinates_list in coordinates_list:
                    print(coordinates_list)
                    print(ramer_douglas_peucker(coordinate_list=coordinates_list, tolerance=tolerance))
                    print()


if __name__ == '__main__':
    print(LINESTRING)
    simplify(geometry=LINESTRING, tolerance=0)