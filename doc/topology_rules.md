| Geometry Type | Topology Rule (Common Name)    | Description | Example Use Case | PostGIS Function |
|---------------|--------------------------------|-------------|------------------|------------------|
| **Point** | Must Be Unique | Two points should not have identical coordinates | No duplicate survey markers | `ST_Equals`, `ST_DWithin(..., 0)` |
| | Must Be Inside | A point must be inside a given polygon | Well located inside a parcel | `ST_Within(point, polygon)` |
| | Must Not Be Inside | A point must not fall within certain areas | House outside restricted zone | `NOT ST_Within` |
| | Minimum Distance | Two points must be separated by a minimum distance | Markers spaced ≥ 10m apart | `ST_DWithin` with threshold |
| **Line (LineString)** | Must Not Self-Intersect | A line must not cross itself | Simple road centerline | `ST_IsSimple` |
| | Must Not Overlap | Two lines must not completely overlap each other | No duplicated road segments | `ST_Equals` or `ST_Overlaps` |
| | Must Not Have Dangles | Line endpoints must connect properly to the network | Connected road or utility network | `ST_Node`, `ST_Touches` |
| | Must Not Partially Overlap | No partial overlaps between lines of the same network | Utility network integrity | `ST_Overlaps` |
| | Must Not Intersect | Certain layers must not intersect | Water pipe vs. electric line | `ST_Crosses` |
| **Polygon** | Must Not Overlap | Two polygons must not overlap | Adjacent land parcels | `ST_Overlaps` |
| | Must Not Have Unallowed Holes | Polygon must not contain interior rings unless defined | Basin without unwanted voids | `ST_NumInteriorRings = 0` |
| | Must Not Have Gaps | No empty gaps (slivers) between adjacent polygons | Cadastral parcels | `ST_Union`, `ST_Difference` |
| | Must Share Boundary | Adjacent polygons must share a common boundary | Municipality borders | `ST_Boundary`, `ST_Touches` |
| | Must Not Self-Overlap | Polygon must not self-overlap or self-cross | Valid administrative area | `ST_IsSimple`, `ST_IsValid` |
| | Must Contain Point | Each polygon must contain at least one point (e.g. ID point) | Parcel centroid inside polygon | `ST_Contains(polygon, point)` |
