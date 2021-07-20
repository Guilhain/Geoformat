import geoformat

from geoformat.conf.decorator import timeit
from geoformat.conf.timer import Timer

log_time = Timer('test')

param = {"linestring": {'type': 'LineString', 'coordinates': [[-10, -10], [-10, 10], [10, 10]]},
"point": {'type': 'Point', 'coordinates': [-10, -5]},  # point on segment
"tolerance": None,
"bbox": False,
"log_time": log_time}

for i in range(1):
    geoformat.linestring_split_by_point(**param)

log_time.print()