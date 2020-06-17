
Perf test ideas  :
- we use dd for double double in wkb_to_geojson -> Try this in geometry_to_wkb
- test swap bytes
- in wkb_to_geojson test geometry type not in str but in bytes.
Example : if geo_type == 'Point' become if geo_type_b == b'\x00\x00\x00\x01' (in case of big endian)

Read :
https://www.supinfo.com/articles/single/580-endianness-pratique

#### campaign 1

# MACBOOK 2010
ogr geom 38.61789870262146
shapely geom 84.21582078933716
shapely wkb 30.26673412322998
geoformat wkb 37.10073447227478


#### campaign 2
iteration : 1 000 000
# MACBOOK 2010
time to geometry_to_wkb 357.03657722473145
time to wkb_to_geometry 450.8386421203613
+- 26 %
ogr 703.8946313858032
shapely wkb geom 762.4309751987457
geoformat 822.0868616104126
ratio ogr/geoformat : 0,85
ratio shapely/geoformat : 0,92

# WORKSTATION
time to geometry_to_wkb 118.03830480575562
time to wkb_to_geometry 109.46299195289612
+- 7%
ogr 325.23568511009216
shapely wkb geom 382.66236782073975
geoformat 249.70320224761963
ratio ogr/geoformat : 1,3
ratio shapely/geoformat : 1,53


# campaign 3 (commit id : a29ed71f)
it = 100000

# MACBOOK 2010
PERF TEST
time to geometry_to_wkb 43.21644949913025
time to wkb_to_geometry 54.77250528335571
+- 25 %
ogr 72.4727897644043
shapely wkb geom 88.20983076095581
geoformat 142.7773847579956
ratio ogr/geoformat : 0,5
ratio shapely/geoformat : 0,61

# WORKSTATION
time to geometry_to_wkb 14.607714653015137
time to wkb_to_geometry 14.932804822921753
+- 2,2 %
ogr 32.28181314468384
shapely wkb geom 37.6961133480072
geoformat 31.744964838027954
ratio ogr/geoformat : 1,01
ratio shapely/geoformat : 1,18