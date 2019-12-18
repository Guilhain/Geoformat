import geoformat


host = 'db-prod-tc-001.mappy.priv'
database = 'tcdev'
user = 'tc'
pwd = 'tc1234'
port = 5432
schema_map = 'map'
schema_guilhain = 'guilhain'


pg_adress_guilhain = "PG: host={} dbname={} user={} password={} port={} schemas={}".format(host,
                                                                                     database,
                                                                                     user,
                                                                                     pwd,
                                                                                     port,
                                                                                     schema_guilhain)


path = 'tc_lines_topo.geojson'
geolayer = geoformat.ogr_layer_to_geolayer(path)



point_geolayer = {"features": {},
                  "metadata": {'name': 'points',
                               'geometry_ref': {'type': 'Point', 'crs':3857},
                                 'fields': {'i_point': {'type': 0, 'width': 0, 'precision': 0},
                                            'coordinates': {'type': 3, 'width': 0, 'precision': 0}}}}

for i_feat in geolayer['features']:
    feature = geolayer['features'][i_feat]
    linestring = feature['geometry']
    for i_point, point in enumerate(geoformat.points_on_linestring_distance(linestring, 75)):
        point_geolayer['features'][i_point] = {'geometry': point, 'attributes': {'i_point': i_point, 'coordinates': point['coordinates']}}

geoformat.geolayer_to_ogr_layer(point_geolayer, 'points.geojson', 'geojson')
geoformat.geolayer_to_ogr_layer(point_geolayer, pg_adress_guilhain, 'postgresql')