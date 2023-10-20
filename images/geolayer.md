```mermaid
flowchart LR
    subgraph geolayer
        direction LR
        A[Geolayer] --- B>metadata]
        A --- C>features]
        B --- MA>name]
        B --- MB>fields]
        MB --- MBA>name]
        MBA --- MBAA>type]A
        MBA --- MBAB>width]
        MBA --- MBAC>precision]
        MBA --- MBAD>index]
        B --- MC>geometry_ref]
        B --- MD>constraints]
        B --- ME>index]
        B --- MF>matrix]
        B --- MG>feature serialize]
        C --- D[Feature]ACCC
        subgraph feature
        D --- DA[Attributes]
        D --- DB[Geometry]
        end
    end
```