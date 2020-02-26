

def print_errors(in_error):
    if in_error:
        for error in in_error:
            (id_parameters, error_message) = error
            print("The parameters #{} returned errors: ".format(id_parameters))
            print("\t", error_message)
        return True
    else:
        return False


def test_function(function, test_parameters):

    in_error = []
    for id_parameters, parameters in test_parameters.items():
        return_value = parameters['return_value']
        del parameters['return_value']
        result_value = function(**parameters)
        if result_value != return_value:
            in_error.append((id_parameters, 'ERROR: return value must be {return_value}'.format(return_value=return_value)))

    return print_errors(in_error)


if __name__ == '__main__':
    import tests.test_grid
    import tests.geoformat_lib.geoprocessing.connectors.test_operations

