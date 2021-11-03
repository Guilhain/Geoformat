
import geoformat
from geoformat.driver.csv_driver import csv_to_geolayer

p = 'data/PARIS/velib-emplacement-des-stations.csv'

velib_geoolayer = csv_to_geolayer(path=p, delimiter=';', force_field_conversion=True)

print(geoformat.print_metadata_field_table(velib_geoolayer))
print(velib_geoolayer)