from tests.data.geolayers import (
    geolayer_attributes_only,
    geolayer_attributes_only_boolean_false,
    geolayer_geometry_only_all_geometries_type,
    geolayer_fr_dept_data_and_geometry,
    geolayer_attributes_to_force_only_forced
)


from geoformat_lib.driver.geoformat_to_postgresql import (
    geolayer_to_postgres,
    geometry_ref_to_geometry_field_structure
)

from tests.test_all import test_function

host = "10.3.1.35"
database_name = "guilhain"
user = "redpig"
password = "Flostib4"
port = 5433
schema = "public"
geometry_column_name = "geom"
overwrite = True

geolayer_to_postgres_parameters = {
    0: {
        "geolayer": geolayer_attributes_only,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    },
    1: {
        "geolayer": geolayer_geometry_only_all_geometries_type,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": 'Polygon',
        "consider_width_and_precision": True,
        "return_value": None
    },
    2: {
        "geolayer":geolayer_fr_dept_data_and_geometry,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    },
    3: {
        "geolayer": geolayer_attributes_to_force_only_forced,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    },
    4: {
        "geolayer": geolayer_attributes_only_boolean_false,
        "host": host,
        "database_name": database_name,
        "user": user,
        "password": password,
        "port": port,
        "schema": schema,
        "geometry_column_name": 'geom',
        "overwrite": True,
        "constraint_geometry_type": False,
        "consider_width_and_precision": True,
        "return_value": None
    }
}

geometry_ref_to_geometry_field_structure_parameters = {
    0: {
        "geometry_ref": {
            "type": {
                "Point",
                "LineString",
                "Polygon",
                "MultiPoint",
                "MultiLineString",
                "MultiPolygon",
                "GeometryCollection",
            },
            "crs": 4326,
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": False,
        "srid": None,
        "return_value": "geom geometry('Geometry')"
    },
    1: {
        "geometry_ref": {
            "type": {"Point"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": False,
        "srid": None,
        "return_value": "geom geometry('Geometry')"
    },
    2: {
        "geometry_ref": {
            "type": {"Point"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": True,
        "srid": None,
        "return_value": "geom geometry('Point')"
    },
    3: {
        "geometry_ref": {
            "type": {"Point"}
        },
        "geometry_field_name": "geom",
        "constraint_geometry_type": True,
        "srid": 4326,
        "return_value": "geom geometry('Point', 4326)"
    }
}


def test_all():

    # geolayer_to_postgres_parameters
    print(test_function(geolayer_to_postgres, geolayer_to_postgres_parameters))

    # geometry_ref_to_geometry_field_structure
    print(test_function(geometry_ref_to_geometry_field_structure, geometry_ref_to_geometry_field_structure_parameters))


if __name__ == '__main__':
    test_all()
