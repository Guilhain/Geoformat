```mermaid
%%{
  init: {
    'theme': 'base',
    'themeVariables': {
      'fontFamily': 'CommitMono',
      'fontSize': '13',
      'primaryColor': '#ffffff',
      'primaryTextColor': '#000',
      'primaryBorderColor': '#525252',
      'clusterBorder': '#252525',
      'nodeBorder': '#737373'
    }
  }
}%%

flowchart LR
    style Geolayer fill:#FFFFFF,  stroke-dasharray: 2
    style Feature fill:#f0f0f0, stroke-dasharray: 2
    style Field fill:#f0f0f0, stroke-dasharray: 2
    style Geometry fill:#d9d9d9, stroke-dasharray: 2
    classDef keyStyle fill:transparent, stroke:transparent
    classDef typStyle fill:transparent, stroke:transparent
    classDef wipStyle fill:transparent, stroke-dasharray: 5

    A[Geolayer]
    M[metadata]
    C[features]
    MA(name)
    MB[fields]
    MBA["<i>field_name</i> [str]"]:::keyStyle
    MBAA(type)
    MBAB(width)
    MBAC(precision)
    MBAD(index)
    MC(geometry_ref)
    MCA(type)
    MCB(crs)
    MD(constraints):::wipStyle
    MDA(pk):::wipStyle
    MDB(fk):::wipStyle
    ME(index)
    MEA(attributes)
    MEAA["<i>field_name</i> [str]"]:::keyStyle
    MEAAA(metadata)
    MEAAAA(type)
    MEAAB(index)
    MEAABA["<i>field_value</i> [Union(all)]"]:::keyStyle
    MEB(geometry)
    MEBA(metadata)
    MEBAA(type)
    MEBAB(mesh_size)
    MEBAC(x_grid_origin)
    MEBAD(y_grid_origin)
    MEBAE(grid_precision)
    MEBB(index)
    MEBBA("<i>idx_id</i> [tuple(int, int)]"):::keyStyle
    MF(matrix)
    MFA(adjacency)
    MFAA(metadata)
    MFAAA(type)
    MFAB(matrix)
    MFABA("<i>i_feat</i> [int]"):::keyStyle
    MFB(distance):::wipStyle
    MFBA(metadata):::wipStyle
    MFBAA(type):::wipStyle
    MFBB(matrix):::wipStyle
    MFBBA("<i>i_feat</i> [int]"):::wipStyle
    MG(feature serialize)
    D("<i>i_feat</i> [int]"):::keyStyle
    DA(Attributes)
    DAA["<i>field_name</i> [str]"]:::keyStyle
    DB[Geometry]
    DBA(type)
    DBB(coordinates)
    

    
    
%%    type
    MAT("[str]"):::typStyle
    MBAAT("[str]"):::typStyle
    MBABT("[int]"):::typStyle
    MBACT("[int]"):::typStyle
    MBADT("[int]"):::typStyle
    MCAT("[set(int)]"):::typStyle
    MCBT("[int]"):::typStyle
    MGT("[bool]"):::typStyle
    MEAAAAT("[str]"):::typStyle
    MEAABAT("List[Union[all]]"):::typStyle
    MEBAAT("[str]"):::typStyle
    MEBABT("[float]"):::typStyle
    MEBACT("[float]"):::typStyle
    MEBADT("[float]"):::typStyle
    MEBAET("[float]"):::typStyle
    MEBBAT("List[int]"):::typStyle
    MFAAAT("[str]"):::typStyle
    MFABAT("List[int]"):::typStyle
    MFBAAT("[str]"):::typStyle
    MFBBAT("List[int]"):::typStyle
    DAAT("[Union[all]]"):::typStyle
    DBAT("[str]"):::typStyle
    DBBT("List[Union[float]]"):::typStyle
    
    subgraph Geolayer
        direction LR
        
        A --- M
        A --- C
        M --- MA
        M --- MB
        
        subgraph Field
            MB --- MBA
            MBA --- MBAA
            MBA --- MBAB
            MBA --- MBAC
            MBA --- MBAD
            
            MBAA -.- MBAAT
            MBAB -.- MBABT
            MBAC -.- MBACT 
            MBAD -.- MBADT


        end
        
        M --- MC
        MC --- MCA
        MC --- MCB 
        M --- MD
        MD --- MDA
        MD --- MDB
        M --- ME
        ME --- MEA
        MEA --- MEAA
        MEAA --- MEAAA
        MEAAA --- MEAAAA
        MEAAB --- MEAABA
        MEAA --- MEAAB
        ME --- MEB
        MEB --- MEBA
        MEBA --- MEBAA
        MEBA --- MEBAB
        MEBA --- MEBAC
        MEBA --- MEBAD
        MEBA --- MEBAE
        MEB --- MEBB
        MEBB --- MEBBA
        M --- MF
        MF --- MFA
        MFA --- MFAA
        MFAA --- MFAAA
        MFA --- MFAB
        MFAB --- MFABA
        MF --- MFB
        MFB --- MFBA
        MFBA --- MFBAA
        MFB --- MFBB
        MFBB --- MFBBA
        M --- MG
        C --- D
        
        MA -.- MAT
        MCA -.- MCAT
        MCB -.- MCBT
        MG -.- MGT
        MEAAAA -.- MEAAAAT
        MEAABA -.- MEAABAT
        MEBAA -.- MEBAAT
        MEBAB -.- MEBABT
        MEBAC -.- MEBACT
        MEBAD -.- MEBADT
        MEBAE -.- MEBAET
        MEBBA -.- MEBBAT
        MFAAA -.- MFAAAT
        MFABA -.- MFABAT
        MFBAA -.- MFBAAT
        MFBBA -.- MFBBAT
        
        
        
        subgraph Feature
            D --- DA
            DA --- DAA
            D --- DB
            
            DAA -.- DAAT
            subgraph Geometry
                DB --- DBA
                DB --- DBB
                
                DBA -.- DBAT
                DBB -.- DBBT
            end

        end
    end
    
    TITRE[complete Geoformat data model]
```