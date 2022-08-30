
# Vertex object

## rules
- A vertex contain a list of coordinates
- each coordinate represent a dimension
- coordinates can only be integer or real

# Bbox object

# rules
- coordinates must be Vertex object
- Vertex that compose bbox are not linked to input Vertex object (we create a new Vertex object inside bbox)
- input Vertex must have same dimension
- input Vertex must respect x_min, y_min (first input Vertex) and x_max y_max order (second input Vertex).


# Coordinates object 

## rules
- objects inside coordinates must have same `node_type`
- objects inside coordinates must have same `depth`
- coordinates object depth is strictly inferior to  3
- vertex can only be stored in coordinate object with dept equal to 0
- coordinates object can only by stored in coordinate depth strictly superior to 1
- Coordinates object can have an associate bbox. Set Update Add and Delete a Vertex in Bbox reset computed bbox. [WIP]

## TODO
- add dump (a dict with {(index): under level coordinates})
- add dump_vertex (a dict with {(index): Vertex})
- add precision constaint
- add tolerance constraint
- add coordinates index
- add coortinates like geojson coordinates list


TODO
- create uniq access to coordinate : .coordinate or simply by index ?
- Verify __setitem__ and validate dependencie when vertex is edited
- put Coordinates node_type as @property