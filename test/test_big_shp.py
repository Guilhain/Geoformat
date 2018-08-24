import geoformat

shp_path = 'C:/temp/COUV_CIBLE/FR_LTE_800_112_NBS_100m.shp'

geo_layer = geoformat.ogr_layer_to_geolayer(shp_path)

