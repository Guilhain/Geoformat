import geoformat
from geoformat.geoprocessing.generalization.visvalingam_whyatt import visvalingam_whyatt
from geoformat.geoprocessing.generalization.ramer_douglas_peucker import ramer_douglas_peucker
from geoformat.geoprocessing.simplify import simplify

from tests.data.geometries import loire_geometry
from tests.geoformat.geoprocessing.generalization.test_visvalingam_whyatt import visvalingam_whyatt_parameters
from tests.geoformat.geoprocessing.generalization.test_ramer_douglas_peucker import ramer_douglas_peucker_parameters

from geoformat.conf.timer import Timer
import time

# # GEOMETRIES DE TEST
# # RAMER DOUGLAS PEUCKER
# rdp_timer = Timer('perf_test_rdp')
# for i in range(11111):
#     for idx, test_parameters in ramer_douglas_peucker_parameters.items():
#         coordinate_list = test_parameters['coordinate_list']
#         tolerance = test_parameters['tolerance']
#         ramer_douglas_peucker(coordinate_list=coordinate_list, tolerance=tolerance)
#
# rdp_timer.print()
#
#
# # VISVALINGAM WHYATT
# vw_timer = Timer('perf_test_vw')
# for i in range(12500):
#     for idx, test_parameters in visvalingam_whyatt_parameters.items():
#         coordinate_list = test_parameters['coordinate_list']
#         tolerance = test_parameters['tolerance']
#         visvalingam_whyatt(coordinate_list=coordinate_list, tolerance=tolerance)
#
# vw_timer.print()



# LOIRE
# VISVALINGAM WHYATT
vw_timer = Timer('perf_test_vw')
for i in range(100000):
    feature_geometry = loire_geometry
    simplify(geometry=feature_geometry, tolerance=770000000, algo='VW')

vw_timer.print()

# RAMER DOUGLAS PEUCKER
rdp_timer = Timer('perf_test_rdp')
for i in range(100000):
    feature_geometry = loire_geometry
    simplify(geometry=feature_geometry, tolerance=10000, algo='RDP')

rdp_timer.print()






# # get ocean data
#
# host = "data-prod-map-002.mappy.priv"
# user = 'redpig'
# pwd = 'Flostib4'
# port = 5432
# bd_name= 'world_2006'
# schema = 'map'
#
#
# pg = "PG: host={host} dbname={db_name} user={user} password={password} port={port} schemas={schemas}"
#
# pg_adress = pg.format(
#     host=host,
#     db_name=bd_name,
#     user=user,
#     password=pwd,
#     port=port,
#     schemas=schema,
# )
#
# now = time.time()
# ocean_geolayer = geoformat.ogr_layer_to_geolayer(
#     path=pg_adress,
#     layer_id_or_name='ocean_0_r17_v18',
#     serialize=False,
#     bbox_extent=False,
#     feature_limit=100000
# )
#
# print(time.time() - now )
#
#
# ocean_vw_timer = Timer('perf_ocean_vw')
# for i_feat, feature in ocean_geolayer['features'].items():
#     feature_geometry = feature['geometry']
#     simplify(geometry=feature_geometry, tolerance=10, algo='VW')
# ocean_vw_timer.print()
#
# print(time.time() - now)
#
# now = time.time()
# ocean_rdp_timer = Timer('perf_ocean_rdp')
# for i_feat, feature in ocean_geolayer['features'].items():
#     feature_geometry = feature['geometry']
#     simplify(geometry=feature_geometry, tolerance=10, algo='RDP')
# ocean_rdp_timer.print()
#
# print(time.time()-now)