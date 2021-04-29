from tests.test_all import test_function
from geoformat_lib.geoprocessing.simplify.ramer_douglas_peucker import ramer_douglas_peucker

ramer_douglas_peucker_parameters = {
    0:{
        'coordinate_list':[[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance':0.1,
        'return_value':[[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]]
    },
    1:{
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 0.2,
        'return_value': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [6, 2.1], [7, 1.5], [8, 3.2]],
    },
    2:{
        'coordinate_list':[[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance':0.3,
        'return_value': [[1, 3], [3, 1], [4, 2.1], [6, 2.1], [7, 1.5], [8, 3.2]]
    },
    3: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 1.5,
        'return_value': [[1, 3], [3, 1], [8, 3.2]]
    },
    4: {
        'coordinate_list': [[1, 3], [2, 2.3], [3, 1], [4, 2.1], [5, 2.2], [6, 2.1], [7, 1.5], [8, 3.2]],
        'tolerance': 2.5,
        'return_value': [[1, 3], [8, 3.2]]
    },
    # 5: {
    #     'coordinate_list': [],
    #     'tolerance': 2.5,
    #     'return_value': []
    # }
}

def test_all():
    # ramer_douglas_peucker
    print(test_function(ramer_douglas_peucker, ramer_douglas_peucker_parameters))

if __name__ == '__main__':
    test_all()

    from geoformat_lib.db.db_request import sql_select_to_geolayer
    import json

    host = "10.3.1.35"
    user = 'redpig'
    pwd = 'Flostib4'
    port = 5433
    bd_name = 'world_ic_night_2006'

    pg = "PG: host={host} dbname={db_name} user={user} password={password} port={port}"

    pg_adress = pg.format(
        host=host,
        db_name=bd_name,
        user=user,
        password=pwd,
        port=port
    )
    print(pg_adress)

    # matlab_value = {
    #     0:
    #     1:
    #     2: [[1, 3], [3, 1], [4, 2.1], [7, 1.5], [8, 3.2]]
    #     3: [[1, 3], [3, 1], [8, 3.2]]
    #     4: [[1, 3], [8, 3.2]]
    # }
    #
    for key, dic in ramer_douglas_peucker_parameters.items():
        geometry = {"type": "LineString", "coordinates": dic['coordinate_list']}
        tolerance = dic['tolerance']
        request = "SELECT st_simplify(ST_GeomFromGeoJSON('{geometry}'), {tolerance})".format(
            geometry=json.dumps(geometry),
            tolerance=tolerance
        )
        print(request)

        geolayer = sql_select_to_geolayer(pg_adress=pg_adress, select_request=request)
        coordinate = geolayer["features"][0]["geometry"]["coordinates"]
        if coordinate == dic['return_value']:
            print(key, "ok")
        else:
            print(key, 'nok')
            print()
            print('postgis return', coordinate)
        print()

