import copy
import pathlib
import types
import warnings
import inspect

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


def _return_value(exec, param):
    try:
        if type(param) is dict:
            result_value = exec(**param)
        else:
            result_value = exec(param)
    except Exception as e:
        result_value = e.__str__()

    return result_value

def _check_path(result_value, return_value):
    if isinstance(return_value, tuple):
        path_in_tuple = False
        if return_value:

            if isinstance(return_value[0], pathlib.Path):
                if len(return_value) == 2 and return_value[1] == 'check':
                    if return_value[0].is_file():
                        result_value = return_value
                else:
                    path_in_tuple = True
                    result_value = []
                    for value in return_value:
                        result_value.append(_check_path(result_value=result_value, return_value=value))
                    result_value = tuple(result_value)


        # if tuple is not composed of path we skip this test
        if path_in_tuple is False:
            return result_value
    else:
        if return_value.is_file():
            result_value = return_value
        else:
            result_value = f'file {return_value} not found'

    return result_value

def _get_result_value(function, parameters, return_value):
    # execute function
    result_value = _return_value(exec=function, param=parameters)

    # if result_value is different than return_value we check specific cases
    if result_value != return_value:
        # test return class object
        if inspect.isclass(return_value):
            if isinstance(result_value, return_value):
                result_value = return_value

        # if return is a generator we transform it to tuple
        if isinstance(result_value, types.GeneratorType):
            result_value = _return_value(exec=tuple, param=result_value)

        elif isinstance(result_value, zip):
            result_value = _return_value(exec=list, param=result_value)

        # TODO FIX IT
        # check path
        # if return value is a path we just verify if file exists
        elif isinstance(return_value, (pathlib.Path, tuple)):
           result_value = _check_path(result_value=result_value, return_value=return_value)

        if test_dependencies()['ogr']:
            from osgeo import ogr
            if isinstance(result_value, ogr.Geometry):
                if result_value.Equals(return_value):
                    result_value = True

    return result_value

def test_function(function, test_parameters):


    in_error = []
    test_parameters_copy = copy.deepcopy(test_parameters)
    for id_parameters, parameters in test_parameters_copy.items():
        return_value = parameters['return_value']
        del parameters['return_value']

        result_value = _get_result_value(
            function=function,
            parameters=parameters,
            return_value=return_value
        )
        # exception for ogr geometries
        if test_dependencies()['ogr']:
            from osgeo import ogr
            if result_value is True:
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


def create_test_dir(file_path_base, test_dir_path):
    # create test dir
    dir_test_path = file_path_base(test_dir_path)
    if not dir_test_path.exists():
        dir_test_path.mkdir()

    return dir_test_path


def delete_test_dir(dir_test_path):
    shutil.rmtree(path=dir_test_path)