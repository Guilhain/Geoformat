import copy
import types
import warnings
import pathlib


try:
    from osgeo import ogr
    from osgeo import osr

    import_ogr_success = True
except ImportError:
    import_ogr_success = False

try:
    import psycopg2
    import psycopg2.extras
    import_psycopg2_success = True
except ImportError:
    import_psycopg2_success = False


# from tests.geoformat.conf.test_format_data import test_all
# from tests.geoformat.conf.test_path import test_all

def test_dependencies():

    try:
        from osgeo import ogr
        import_ogr_success = True
    except ImportError:
        import_ogr_success = False

    try:
        from osgeo import osr
        import_osr_sucess = True
    except ImportError:
        import_osr_sucess = False

    try:
        import psycopg2
        import psycopg2.extras
        import_psycopg2_success = True
    except ImportError:
        import_psycopg2_success = False

    return {'ogr': import_ogr_success, 'osr': import_osr_sucess, 'psycopg2': import_psycopg2_success}


def print_errors(in_error):
    if in_error:
        sentence = ''
        for error in in_error:
            (id_parameters, error_message, returned_values) = error
            sentence += "\tThe parameters #{} returned errors: \n".format(id_parameters)
            sentence += "\t\t" + error_message + '\n'
            sentence += "\t\t" + returned_values + '\n'
        return sentence
    else:
        return False


def test_function(function, test_parameters):
    in_error = []
    test_parameters_copy = copy.deepcopy(test_parameters)
    for id_parameters, parameters in test_parameters_copy.items():
        return_value = parameters['return_value']
        del parameters['return_value']

        try:
            result_value = function(**parameters)
        except Exception as e:
            result_value = e.__str__()

        # if return is a generator we transform it to tuple
        if isinstance(result_value, types.GeneratorType):
            result_value = tuple(result_value)

        elif isinstance(result_value, zip):
            result_value = list(result_value)

        # if return value is a path we just verify if file exists
        elif isinstance(return_value, pathlib.Path):
            if (return_value.is_file()):
                result_value = return_value

        if test_dependencies()['ogr']:
            if isinstance(result_value, ogr.Geometry):
                if result_value.Equals(return_value):
                    result_value = True
                    return_value = True

        if result_value != return_value:
            in_error.append(
                (id_parameters,
                 'ERROR: return value must be {return_value}'.format(return_value=return_value),
                 'ERROR: function return this {result_value}'.format(result_value=result_value)))

    error_value = print_errors(in_error)
    if error_value:
        sentence = '{function_name} KO\n'.format(function_name=function.__name__)
        sentence += error_value
        warnings.warn(sentence)
    else:
        sentence = '{function_name} OK'.format(function_name=function.__name__)

    return sentence


def test_all():
    import tests.geoformat.conf.test_format_data
    import tests.geoformat.conf.test_path
    import tests.geoformat.constraints.test_primary_key
    import tests.geoformat.conversion.test_bbox_conversion
    import tests.geoformat.conversion.test_bytes_conversion
    import tests.geoformat.conversion.test_coordinates_conversion
    import tests.geoformat.conversion.test_feature_conversion
    import tests.geoformat.conversion.test_fields_conversion
    import tests.geoformat.conversion.test_geolayer_conversion
    import tests.geoformat.conversion.test_geometry_conversion
    import tests.geoformat.conversion.test_metadata_conversion
    import tests.geoformat.conversion.test_precision_tolerance_conversion
    import tests.geoformat.conversion.test_segment_conversion
    import tests.geoformat.driver.test_csv_driver
    import tests.geoformat.driver.test_geojson_driver
    import tests.geoformat.driver.test_postgresql_driver
    import tests.geoformat.explore_data.test_print_data
    import tests.geoformat.geoprocessing.connectors.test_operations
    import tests.geoformat.geoprocessing.connectors.test_predicates
    import tests.geoformat.geoprocessing.generalization.test_ramer_douglas_peucker
    import tests.geoformat.geoprocessing.generalization.test_visvalingam_whyatt
    import tests.geoformat.geoprocessing.geoparameters.test_bbox
    import tests.geoformat.geoprocessing.geoparameters.test_boundaries
    import tests.geoformat.geoprocessing.geoparameters.test_lines
    import tests.geoformat.geoprocessing.matrix.test_adjacency
    import tests.geoformat.geoprocessing.measure.test_area
    import tests.geoformat.geoprocessing.measure.test_distance
    import tests.geoformat.geoprocessing.measure.test_length
    import tests.geoformat.geoprocessing.test_area
    import tests.geoformat.geoprocessing.test_length
    import tests.geoformat.geoprocessing.test_line_merge
    import tests.geoformat.geoprocessing.test_merge_geometries
    import tests.geoformat.geoprocessing.test_point_on_linestring
    import tests.geoformat.geoprocessing.test_simplify
    import tests.geoformat.geoprocessing.test_split
    import tests.geoformat.geoprocessing.test_union
    import tests.geoformat.index.attributes.test_hash
    import tests.geoformat.index.geometry.test_grid
    import tests.geoformat.manipulation.test_feature_manipulation
    import tests.geoformat.manipulation.test_geolayer_manipulation
    import tests.geoformat.manipulation.test_metadata_manipulation
    import tests.geoformat.obj.test_geometry
    import tests.geoformat.processing.data.join.test_join
    import tests.geoformat.processing.data.join.test_merge_objects
    import tests.geoformat.processing.data.test_clauses
    import tests.geoformat.processing.data.test_field_statistics
    import tests.geoformat.processing.data.test_union

    tests.geoformat.conf.test_format_data.test_all()
    tests.geoformat.conf.test_path.test_all()
    tests.geoformat.constraints.test_primary_key.test_all()
    tests.geoformat.conversion.test_bbox_conversion.test_all()
    tests.geoformat.conversion.test_bytes_conversion.test_all()
    tests.geoformat.conversion.test_coordinates_conversion.test_all()
    tests.geoformat.conversion.test_feature_conversion.test_all()
    tests.geoformat.conversion.test_fields_conversion.test_all()
    tests.geoformat.conversion.test_geolayer_conversion.test_all()
    tests.geoformat.conversion.test_geometry_conversion.test_all()
    tests.geoformat.conversion.test_metadata_conversion.test_all()
    tests.geoformat.conversion.test_precision_tolerance_conversion.test_all()
    tests.geoformat.conversion.test_segment_conversion.test_all()
    tests.geoformat.driver.test_csv_driver.test_all()
    tests.geoformat.driver.test_geojson_driver.test_all()
    tests.geoformat.driver.test_postgresql_driver.test_all()
    tests.geoformat.explore_data.test_print_data.test_all()
    tests.geoformat.geoprocessing.connectors.test_operations.test_all()
    tests.geoformat.geoprocessing.connectors.test_predicates.test_all()
    tests.geoformat.geoprocessing.generalization.test_ramer_douglas_peucker.test_all()
    tests.geoformat.geoprocessing.generalization.test_visvalingam_whyatt.test_all()
    tests.geoformat.geoprocessing.geoparameters.test_bbox.test_all()
    tests.geoformat.geoprocessing.geoparameters.test_boundaries.test_all()
    tests.geoformat.geoprocessing.geoparameters.test_lines.test_all()
    tests.geoformat.geoprocessing.matrix.test_adjacency.test_all()
    tests.geoformat.geoprocessing.measure.test_area.test_all()
    tests.geoformat.geoprocessing.measure.test_distance.test_all()
    tests.geoformat.geoprocessing.measure.test_length.test_all()
    tests.geoformat.geoprocessing.test_area.test_all()
    tests.geoformat.geoprocessing.test_length.test_all()
    tests.geoformat.geoprocessing.test_line_merge.test_all()
    tests.geoformat.geoprocessing.test_merge_geometries.test_all()
    tests.geoformat.geoprocessing.test_point_on_linestring.test_all()
    tests.geoformat.geoprocessing.test_simplify.test_all()
    tests.geoformat.geoprocessing.test_split.test_all()
    tests.geoformat.geoprocessing.test_union.test_all()
    tests.geoformat.index.attributes.test_hash.test_all()
    tests.geoformat.index.geometry.test_grid.test_all()
    tests.geoformat.manipulation.test_feature_manipulation.test_all()
    tests.geoformat.manipulation.test_geolayer_manipulation.test_all()
    tests.geoformat.manipulation.test_metadata_manipulation.test_all()
    tests.geoformat.obj.test_geometry.test_all()
    tests.geoformat.processing.data.join.test_join.test_all()
    tests.geoformat.processing.data.join.test_merge_objects.test_all()
    tests.geoformat.processing.data.test_clauses.test_all()
    tests.geoformat.processing.data.test_field_statistics.test_all()
    tests.geoformat.processing.data.test_union.test_all()


if __name__ == '__main__':
    test_all()
