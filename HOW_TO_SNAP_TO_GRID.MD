% Here we want to develop a st_snaptogrid like function.

# context

This is generaly usefull to delete decimal and rounding geometries coordinates. 
This function is linked to this branches existing function and other tools : 
- buffer branch
- draw_geometry branch
- format_coordinate function
- spatial echo library and tiles creation.

## buffer branch

In buffer the aim was to explain why this is not really cleaver to use buffer in your geoprocessing but this is cool 
for data representation.
> But to do that it can be very usefull to have a geometry visualisation then we create branch draw_geometry.

## draw geometry branch

draw geometry develop class and method for geometry visualisation. It's working fine for basical representation but we 
would like to add style like mapbox/maplibre style, and we can have a probleme with `width` calculation for point type 
visualisation.
> May be it is very usefull to convert coordinates in graph coordinates with resolution (4096 for 512px tile for example)

## format coordinates function

`format_coordinates` is the geoformat function that take coordinates as input a format it in a proper way. There is 
`delete_duplicate_following_coordinates` parameter in this function that delete duplicate following cooridnates. It can 
be very usefull when you want simplify some coordinates you have repetition of same coordinates due to simplification.

## spatial echo tool

This is a tool that allow to make some operation between 4326 coordinates to 3857 and local tiles coordinates. Each tile
has a resolution 4096 and all geometry in a tile must be simplified to match with this resolution. Functions : 
`coordinates_local_to_3857` and `coordinates_3857_to_local` allow to make coordinate conversion from a referential to an 
other (tile oriented but it can be adapted).


# order to merge and synchronisation betwen branch and tools

branch draw geometry have inegrate some changes in geoformat library : 
 - `format_coordinates` function have a new `translate` parameter.
 - a new function `force_rhr_polygon_coordinates` has been created to have polygon representation.

Then after this resume we can conclude this :
- `draw_geometry` must be finish first, with a lite version (whithout mapbox/maplibre integration)
- like this we can make bascis representation :
  - priority 1 : to check validity of spatial echo coordinates rounding
  - priority 2 : to illustrate buffer article
  - priority 3 : to have a visual and snap_to_grid developement 

When all this worked are closed, we can add mapbox and maplibre style implementation in draw geometry.