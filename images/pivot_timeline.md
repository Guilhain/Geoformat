``` mermaid
timeline 
    title Prod Data 23.09
    section Download (⏲️ ~ 7h)
        2 oct.
            : ❌ pb server TomTom
        3 oct.
            : ✅
    section Load (⏲️ ~ 17h)
        3 oct.
            : ❌ missing mv
        4 oct.
            : ❌ DB disk space
        5 oct.
            : ❌ jenkins fail
        6 oct.
            : ✅
    section Dev (⏲️ ~ 1h)
        9 oct.
            : ❌ error on toll (csv update necessary)
            : ❌ error on network (shield_type)
        10 oct.
            : ❌ fix route 'shield_type'
            : ❌ error on toll (csv without null)
        11 oct.
        12 oct. 
            : ❌ fix PREACTUALITY_VALIDITY_END_DATE
            : ❌ fix post-test
            : ✅ 
    section Prod (⏲️ ~ 48h)
        12 oct.
            : ❌ error on toll (pb typage non bloquant en dev mais bloquant en prod)
            : ❌ fix admin post-test (prod perimeter)+
            : ❌ fix admin10 (pb orthographe admin 10 à Mayotte)
        13 oct.
        16 oct.
            : ❌ prod data not in develop branch
        17 oct. 
            : ❌ jenkins master fail (disk space)
        18 oct. 
        20 oct.
            : ✅ 
    section Deliver (⏲️ ~ 20s)
        20 oct.
            : ✅ 
``` 