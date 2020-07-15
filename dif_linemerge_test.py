import geoformat
import time

test_count = 0
with open('dif_linerge') as log_file:
    log_file_txt = log_file.read()
    log_file_split = log_file_txt.split('diff centroid !')[1:]
    for value in log_file_split:
        for value_part in (value.split('\n')):
            if "original:" in value_part:
                original_geom = eval(value_part.split('original:  ')[1])
            if "postgis:" in value_part:
                postgis_geom = eval(value_part.split('postgis:  ')[1])
            if "geoformat:" in value_part:
                geoformat_geom = eval(value_part.split('geoformat:  ')[1])

        # test if a duplicate coordinates are missing
        if geoformat_geom and postgis_geom and original_geom:
            test_count += 1
            if geoformat_geom['type'] != postgis_geom['type']:
                print('diff geometry')
            if len(geoformat_geom['coordinates']) - 1 != len(postgis_geom['coordinates']):
                print("diff coordinates")


from tests.data.coordinates import coordinates_with_duplicated_coordinates

# geometry_with_duplicated_coordinates_geojson = {"type": "LineString", 'coordinates': coordinates_with_duplicated_coordinates}
# print(geoformat.len_coordinates(coordinates_with_duplicated_coordinates), geometry_with_duplicated_coordinates_geojson)
# geometry_without_duplicated_coordinates_geojson = geoformat.format_coordinates(coordinates_list_tuple=coordinates_with_duplicated_coordinates, delete_duplicated_coordinates=True)
# print(geoformat.len_coordinates(geometry_without_duplicated_coordinates_geojson), geometry_without_duplicated_coordinates_geojson)

#
# print('perf test')
# # little perf testing format_coordinates
nb = 2
# now = time.time()
# nb_coordinates = 0
# total_coordinates = 0
# for i in range(nb):
#     total_coordinates += geoformat.len_coordinates(coordinates_with_duplicated_coordinates)
#     new_coordinates = geoformat.format_coordinates(coordinates_with_duplicated_coordinates, delete_duplicated_coordinates=True)
#     nb_coordinates += geoformat.len_coordinates(new_coordinates)
#
# print(nb_coordinates)
# print(time.time() - now)
# print()
#
# total_coordinates = 0
coordinates_upgrader = 0
delete_duplicated_coordinates = [None] * nb
# duplicates coordinates in geom
for i in range(nb):
    new_coordinates = [None] * len(coordinates_with_duplicated_coordinates)
    for i_part, part in enumerate(coordinates_with_duplicated_coordinates):
        new_coordinates[i_part] = [None] * len(part)
        for i_coord, coord in enumerate(part):
            x, y = coord
            x += coordinates_upgrader
            y -= coordinates_upgrader
            new_coordinates[i_part][i_coord] = [x, y]
    coordinates_upgrader += 10
    delete_duplicated_coordinates[i] = new_coordinates

# delete_duplicated_coordinates = coordinates_with_duplicated_coordinates * nb
print(delete_duplicated_coordinates)
print(geoformat.len_coordinates(delete_duplicated_coordinates))
now = time.time()
new_coordinates_2 = geoformat.format_coordinates(delete_duplicated_coordinates, delete_duplicated_coordinates=True)
print(geoformat.len_coordinates(new_coordinates_2))
print(time.time() - now)



# conclusion TODO
# line_merge must delete duplicate followed coordinates
# try if duplicate part must be delete (with inverted coordinates list too)

