import copy

import geoformat
from geoformat_lib.geoprocessing.generalization.visvalingam_whyatt import visvalingam_whyatt
path_ocean_8 = 'data/ocean_zoom_312_8'
path_ocean_7 = 'data/ocean_zoom_625_7'
path_ocean_3 = 'data/ocean_zoom_1000_3'

path_list = [path_ocean_3, path_ocean_7, path_ocean_8]

for path in path_list:
    geolayer = geoformat.geojson_to_geolayer(path=path)
    name = geolayer['metadata']['name']
    tolerance_value = int(name.split('_')[-2]) ** 2
    print(tolerance_value)
    feature_list = []
    for i_feat, feature in geolayer['features'].items():
        geometry = feature.get('geometry')
        for simple_geometry in geoformat.multi_geometry_to_single_geometry(geometry):
            output_geometry = {'type': 'Polygon', 'coordinates': []}
            if simple_geometry:
                for line in geometry['coordinates']:
                    output_geometry['coordinates'].append(visvalingam_whyatt(coordinate_list=line, tolerance=tolerance_value))
                    print(output_geometry)
            new_feature = copy.deepcopy(feature)
            new_feature['geometry'] = output_geometry
            feature_list.append(new_feature)
        simplify_geolayer = geoformat.feature_list_to_geolayer(feature_list, geolayer_name=name+'_simplify', crs=3857)
        geoformat.geolayer_to_geojson(geolayer=simplify_geolayer, path=path+'_simplify', overwrite=True)
