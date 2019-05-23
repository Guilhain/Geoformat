import geoformat

path = '/home/gaverlant/PycharmProjects/GAV/Geoformat/data/geojson/traces-du-reseau-ferre-idf_merdique.geojson'
geolayer = geoformat.ogr_layer_to_geolayer(path)

print(len(geolayer['features']))
i_feat_list = geoformat.clause_where(geolayer, field_name='mode', predicate='=', values='TER')
print(len(i_feat_list))