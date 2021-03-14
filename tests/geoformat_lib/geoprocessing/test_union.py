from geoformat_lib.geoprocessing.union import union_by_split

from tests.test_all import test_function

union_by_split_parameters = {
    0: {
        "geometry_list": "",
        "split_factor":2,
        "return_value": ""
    }
}

def test_all():
    print(test_function(union_by_split, union_by_split_parameters))

if __name__ == '__main__':
    test_all()