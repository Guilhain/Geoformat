import tests.test_grid
import tests.geoformat_lib.geoprocessing.connectors.test_operations

def print_errors(in_error, id_parameters):
    if in_error:
        print("The parameters #{} returned errors: ".format(id_parameters))
        for error in in_error:
            print("\t", error)
        return True
    else:
        return False
