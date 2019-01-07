import geoformat

couv_path = 'C:/temp/data/couv_4g_out.shp'

geoformat.ogr_layer_to_geolayer(couv_path, feature_serialize=False)