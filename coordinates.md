
# Vertex object

## rules
- A vertex contain a list of coordinates
- each coordinate represent a dimension
- coordinates can only be integer or float

# Coordinates object 

## rules
- objects inside coordinates must have same `node_type`
- objects inside coordinates must have same `depth`
- coordinates object depth is strictly inferior to 3
- vertex can only be stored in coordinate object with depth equal to 0
- vertex(s) in Coordinate must have same dimension
- coordinates object can only be stored in coordinate with depth strictly superior to 1
- Coordinates object can have an associate bbox. Set Update Add and Delete a Vertex in Bbox reset computed bbox.

## TODO
- add dump (a dict with {(index): under level coordinates})
- add dump_vertex (a dict with {(index): Vertex})
- add precision constaint
- add tolerance constraint
- add coordinates index
- add coortinates like geojson coordinates list
- observer pattern to reset self.bbox in Coordinate Object when coordinates are updated ? 
Or just make like Bbox object with unlinked Vertex between input Vertex var and Vertex in Coordinate obj.

# Bbox object

# rules
- coordinates must be Vertex object
- Vertex that compose bbox are not linked to input Vertex object (we create a new Vertex object inside bbox)
- input Vertex must have same dimension
- input Vertex must respect x_min, y_min (first input Vertex) and x_max y_max order (second input Vertex).


TODO
- create uniq access to coordinate : .coordinate or simply by index ?
- Verify __setitem__ and validate dependencie(s) when vertex is edited (bbox update problems)