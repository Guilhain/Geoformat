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

random_factor = 25000

geolayer = geoformat.ogr_layer_to_geolayer(pg_adress_guilhain, layer_id='tc_lines_topo')
new_geolayer = copy.deepcopy(geolayer)

new_geolayer['metadata']['fields']['timestamp'] = {'type': 2, 'width': 0, 'precision': 0,
                                                   'index': len(new_geolayer['metadata']['fields'])}
new_geolayer['metadata']['fields']['random'] = {'type': 2, 'width': 0, 'precision': 0,
                                                'index': len(new_geolayer['metadata']['fields'])}

new_i_feat = len(geolayer['features'])
now = time.time()
for i_feat in geolayer['features']:
    rand = int(random.random() * random_factor)
    feature = geolayer['features'][i_feat]
    feature['attributes']['timestamp'] = None
    feature['attributes']['random'] = None
    new_geolayer['features'][i_feat] = feature
    for i_rand in range(rand):
        feature['attributes']['timestamp'] = round(time.time(), 4)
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
print('random_factor', random_factor)
print('nb feat', len(new_geolayer['features']))
order_by_parameters = (('id', 'asc'), ('id_line_topo', 'desc'), ('random', 'ASC'), ('timestamp', 'DESC'))
print(order_by_parameters)

#####################
#
# SQL
#
#####################
order_string = ''
for para in order_by_parameters:
    order_string = order_string + ', ' + para[0] + ' ' + para[1]
order_string = order_string[2:]
print(order_string)
# sql_request = """
# DROP TABLE IF EXISTS guilhain.test_order_by_result_postgis;
# CREATE TABLE guilhain.test_order_by_result_postgis AS (
# SELECT * FROM guilhain.test_order_by ORDER BY {order_string}
# );
# """.format(order_string=order_string)
sql_request = """
DROP TABLE IF EXISTS guilhain.test_order_by_result_postgis_temp;
CREATE TABLE guilhain.test_order_by_result_postgis_temp AS (
WITH 
a AS (
	SELECT
		*
	FROM
		guilhain.test_order_by ORDER BY {order_string}
)

	SELECT
	-- ROW_NUMBER () OVER (ORDER BY {order_string}) i_order,
	*
	FROM 
	a
);
""".format(order_string=order_string)

now = time.time()
geoformat.sql(pg_adress_guilhain, sql_request)
print('time order by postgres', time.time() - now)

sql_request_2 = """
DROP TABLE IF EXISTS guilhain.test_order_by_result_postgis;
CREATE TABLE guilhain.test_order_by_result_postgis AS (
	SELECT
	ROW_NUMBER () OVER (ORDER BY {order_string}) i_order,
	*
	FROM 
	guilhain.test_order_by_result_postgis_temp a
);
DROP TABLE guilhain.test_order_by_result_postgis_temp;
""".format(order_string=order_string)
now = time.time()
geoformat.sql(pg_adress_guilhain, sql_request_2)
print('time add i_order postgres', time.time() - now)
#####################
#
# GEOFORMAT
#
#####################
now = time.time()
i_feat_list = geoformat.clause_order_by_first_test(new_geolayer, order_parameters=order_by_parameters)
print('time to order by geoformat first version', time.time() - now)

now = time.time()
i_feat_list = geoformat.clause_order_by(new_geolayer, order_parameters=order_by_parameters)
print('time to order by geoformat second_version', time.time() - now)

now = time.time()
new_new_geolayer = geoformat.create_geolayer_from_i_feat_list(new_geolayer, i_feat_list)
print('time to create new_new_geolayer', time.time() - now)

now = time.time()
new_new_geolayer['metadata']['fields']['i_order'] = {'type': 12, 'width': 0, 'precision': 0,
                                                     'index': len(new_new_geolayer['metadata']['fields'])}
# add i_order field
for i_feat in new_new_geolayer['features']:
    feature = new_new_geolayer['features'][i_feat]
    feature['attributes']['i_order'] = i_feat + 1
print('time to write i_order', time.time() - now)

print('nb feat', len(new_geolayer['features']), len(set(i_feat_list)), len(new_new_geolayer['features']))
# for line in geoformat.print_features_data_table(new_new_geolayer):
#     print(line)
# now = time.time()
# new_new_geolayer['metadata']['name'] = 'test_order_by_result_geoformat'
# geoformat.geolayer_to_ogr_layer(new_new_geolayer, pg_adress_guilhain, 'postgresql', ogr_options=['OVERWRITE=YES'])
# print('time to write new_new_geolayer in postgis', time.time() - now)


postgis_geolayer = geoformat.ogr_layer_to_geolayer(pg_adress_guilhain, layer_id='test_order_by_result_postgis')

field_name_list = ('i_order', 'id', 'id_line_topo', 'random', 'timestamp')
print(new_new_geolayer['metadata']['fields'].keys())
if len(postgis_geolayer['features']) == len(new_new_geolayer['features']):
    ok_value = True
    nb_feature = len(new_new_geolayer['features'])
    for i_feat in postgis_geolayer['features']:
        postgis_feature = postgis_geolayer['features'][i_feat]
        geoformat_feature = new_new_geolayer['features'][i_feat]
        postgis_value = [None] * len(field_name_list)
        geoformat_value = [None] * len(field_name_list)
        for i_field, field_name in enumerate(field_name_list):
            postgis_value[i_field] = postgis_feature['attributes'][field_name]
            geoformat_value[i_field] = geoformat_feature['attributes'][field_name]
        str_postgis_value = str(postgis_value)
        str_geoformat_value = str(geoformat_value)
        hash_postgis = hash(str_postgis_value)
        hash_geoformat = hash(str_geoformat_value)
        if hash_postgis != hash_geoformat:
            print('order error')
            print(postgis_value, geoformat_value)
            ok_value = False

print(ok_value)