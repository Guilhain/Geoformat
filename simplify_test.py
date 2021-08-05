import geoformat
from geoformat_lib.geoprocessing.generalization.ramer_douglas_peucker import ramer_douglas_peucker
from geoformat_lib.geoprocessing.generalization.visvalingam_whyatt import visvalingam_whyatt


def func_test_ramer_douglas_peucker():

    # path
    loire_path = "data/geojson/loire.geojson"
    loire_2154_path = "data/geojson/loire_2154.geojson"
    loire_simplify_path = "data/geojson/loire_simplify_douglas_peucker.geojson"

    # create geolayer with input data
    loire_geolayer = geoformat.geojson_to_geolayer(path=loire_path, crs=4326)
    # convert to 2154 epsg
    loire_2154_geolayer = geoformat.reproject_geolayer(geolayer=loire_geolayer, out_crs=2154)
    # save results
    geoformat.geolayer_to_geojson(geolayer=loire_2154_geolayer, path=loire_2154_path, overwrite=True)

    feature_simplify_list = []
    for i_feat, feature in loire_2154_geolayer['features'].items():
        # get geometry
        geometry = feature['geometry']
        # get coordinates list
        geometry_coordinate_list = geometry['coordinates']
        # change precision of coordinates in list
        geometry_coordinate_list_round = geoformat.format_coordinates(
            geometry_coordinate_list,
            precision=0,
            delete_duplicate_following_coordinates=True
        )
        # make ramer douglas peucker simplify
        simplify_coordinate_list = ramer_douglas_peucker(geometry_coordinate_list_round, 2600) #10000
        # create new geometry with simplify coordinates list
        geometry_simplify = {'type':'LineString', 'coordinates':simplify_coordinate_list}
        # create new feature
        feature_simplify = {'attributes':{'name':'loire', 'id':i_feat}, 'geometry':geometry_simplify}
        # add new feature to feature_simplify_list
        feature_simplify_list.append(feature_simplify)

    # create new geolayer with results
    geolayer_simplify = geoformat.feature_list_to_geolayer(
        feature_list=feature_simplify_list,
        geolayer_name='loire_simplify'
    )
    # save to new geojson
    geoformat.geolayer_to_geojson(geolayer=geolayer_simplify, path=loire_simplify_path, overwrite=True)

def func_test_visvalingam():

    # path
    loire_path = "data/geojson/loire.geojson"
    loire_2154_path = "data/geojson/loire_2154.geojson"
    loire_simplify_path = "data/geojson/loire_simplify_visvalingam.geojson"

    # create geolayer with input data
    loire_geolayer = geoformat.geojson_to_geolayer(path=loire_path, crs=4326)
    # convert to 2154 epsg
    loire_2154_geolayer = geoformat.reproject_geolayer(geolayer=loire_geolayer, out_crs=2154)
    # save results
    geoformat.geolayer_to_geojson(geolayer=loire_2154_geolayer, path=loire_2154_path, overwrite=True)

    feature_simplify_list = []
    for i_feat, feature in loire_2154_geolayer['features'].items():
        # get geometry
        geometry = feature['geometry']
        # get coordinates list
        geometry_coordinate_list = geometry['coordinates']
        # change precision of coordinates in list
        geometry_coordinate_list_round = geoformat.format_coordinates(
            geometry_coordinate_list,
            precision=0,
            delete_duplicate_following_coordinates=True
        )
        # make ramer douglas peucker simplify
        simplify_coordinate_list = visvalingam_whyatt(geometry_coordinate_list_round, 10000000000000000)
        # create new geometry with simplify coordinates list
        geometry_simplify = {'type':'LineString', 'coordinates':simplify_coordinate_list}
        # create new feature
        feature_simplify = {'attributes':{'name':'loire', 'id':i_feat}, 'geometry':geometry_simplify}
        # add new feature to feature_simplify_list
        feature_simplify_list.append(feature_simplify)

    # create new geolayer with results
    geolayer_simplify = geoformat.feature_list_to_geolayer(
        feature_list=feature_simplify_list,
        geolayer_name='loire_simplify'
    )
    # save to new geojson
    geoformat.geolayer_to_geojson(geolayer=geolayer_simplify, path=loire_simplify_path, overwrite=True)

if __name__ == '__main__':
    func_test_ramer_douglas_peucker()
    func_test_visvalingam()
