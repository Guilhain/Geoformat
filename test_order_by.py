import geoformat
import time
import random
import copy

path = "doc/tc_lines.geojson"
host = 'db-prod-tc-001.mappy.priv'
database = 'tcdev'
user = 'tc'
pwd = 'tc1234'
port = 5432
schema_map = 'map'
schema_guilhain = 'guilhain'
pg_adress_tc = "PG: host={} dbname={} user={} password={} port={} schemas={}".format(host,
                                                                                     database,
                                                                                     user,
                                                                                     pwd,
                                                                                     port,
                                                                                     schema_map)

pg_adress_guilhain = "PG: host={} dbname={} user={} password={} port={} schemas={}".format(host,
                                                                                     database,
                                                                                     user,
                                                                                     pwd,
                                                                                     port,
                                                                                     schema_guilhain)

geolayer = geoformat.ogr_layer_to_geolayer(pg_adress_guilhain, layer_id='tc_lines_topo')
new_geolayer = copy.deepcopy(geolayer)

new_geolayer['metadata']['fields']['timestamp'] = {'type': 2, 'width': 0, 'precision': 0, 'index': len(new_geolayer['metadata']['fields'])}
new_geolayer['metadata']['fields']['random'] = {'type': 2, 'width': 0, 'precision': 0, 'index': len(new_geolayer['metadata']['fields'])}

new_i_feat = len(geolayer['features'])
random_factor = 10
now = time.time()
for i_feat in geolayer['features']:
    rand = int(random.random() * random_factor)
    feature = geolayer['features'][i_feat]
    for i_rand in range(rand):
        feature['attributes']['timestamp'] = time.time()
        rand2 = round(random.random(), 1)
        feature['attributes']['random'] = rand2
        new_geolayer['features'][new_i_feat] = copy.deepcopy(feature)
        new_i_feat += 1
print('time to create new_geolayer', time.time() - now)
# # new_geolayer = geolayer
# print(new_geolayer['metadata']['fields'].keys())
# for line in geoformat.print_features_data_table(new_geolayer):
#     print(line)
now = time.time()
new_geolayer['metadata']['name'] = 'test_order_by'
geoformat.geolayer_to_ogr_layer(new_geolayer, pg_adress_guilhain, 'postgresql', ogr_options=['OVERWRITE=YES'])
print('time to write in postgis', time.time() - now)

print('nb feat', len(new_geolayer['features']))
order_by_parameters = (('id', 'asc'), ('id_line_topo', 'desc'), ('random', 'ASC'), ('timestamp', 'DESC'))
order_string = ''
for para in order_by_parameters:
    order_string = order_string+', '+para[0]+' '+para[1]
order_string = order_string[2:]
print(order_string)
sql_request = """
DROP TABLE IF EXISTS guilhain.test_order_by_result_postgis;
CREATE TABLE guilhain.test_order_by_result_postgis AS (
SELECT * FROM guilhain.test_order_by ORDER BY {order_string}
);
""".format(order_string=order_string)
print(sql_request)
# order_by_parameters = 'timestamp'
print(order_by_parameters)
now = time.time()
i_feat_list = geoformat.clause_order_by(new_geolayer, order_parameters=order_by_parameters)
print(time.time()-now)

now = time.time()
new_new_geolayer = geoformat.create_geolayer_from_i_feat_list(new_geolayer, i_feat_list)
print('time to create new_new_geolayer', time.time() - now)
print('nb feat', len(new_geolayer['features']), len(set(i_feat_list)), len(new_new_geolayer['features']))
# for line in geoformat.print_features_data_table(new_new_geolayer):
#     print(line)
now = time.time()
new_new_geolayer['metadata']['name'] = 'test_order_by_result_geoformat'
geoformat.geolayer_to_ogr_layer(new_new_geolayer, pg_adress_guilhain, 'postgresql', ogr_options=['OVERWRITE=YES'])
print('time to write new_new_geolayer in postgis', time.time() - now)
