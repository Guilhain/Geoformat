import geoformat

print(geoformat.version())
point = (-76226, 5597112)
mesh_size = 30

geolayer_point = {'metadata': {
                'name': 'test_g_d',
                'geometry_ref': {'type': 'Point', 'crs': 3857 }
                },
            'features': {0: {'geometry': {'type': 'Point', 'coordinates': point}}}
}

geolayer_polygon = {'metadata': {
                'name': 'test_g_d',
                'geometry_ref': {'type': 'Polygon', 'crs': 3857},
                'fields': {'g_id': {'type':4, 'width': 50, 'precision':0 ,'index':0}}
                },
            'features': {}
}

for i_g_id, g_id in enumerate(geoformat.point_to_g_id(point, mesh_size)):
    print(g_id)
    bbox = geoformat.g_id_to_bbox(g_id, mesh_size=mesh_size)
    polygon = {'type': 'Polygon', 'coordinates': geoformat.bbox_to_polygon_coordinates(bbox)}
    geolayer_polygon['features'][i_g_id] = {'geometry': polygon, 'attributes': {'g_id': str(g_id)}}


geoformat.geolayer_to_ogr_layer(geolayer_polygon, '/home/gaverlant/PycharmProjects/GAV/Geoformat/output_polygon.geojson', 'geojson')
geoformat.geolayer_to_ogr_layer(geolayer_point, '/home/gaverlant/PycharmProjects/GAV/Geoformat/output_point.geojson', 'geojson')

