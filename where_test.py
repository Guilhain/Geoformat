import geoformat
import time

path = '/home/gaverlant/PycharmProjects/GAV/Geoformat/data/geojson/traces-du-reseau-ferre-idf.geojson'
geolayer = geoformat.ogr_layer_to_geolayer(path)

now = time.time()
i_feat_list = geoformat.clause_where(geolayer, 'idf', '=', 0)
print(time.time() - now)
print(len(i_feat_list))