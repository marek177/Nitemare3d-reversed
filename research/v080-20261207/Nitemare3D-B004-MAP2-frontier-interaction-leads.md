# DOS MAP.2 banka 1 — možné interakcie na hranici štartovej oblasti

Prvotný súbor MAP.2 SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756; dvojice stena/objekt a ich mapové triedy sme znova čítali priamo na uvedených 0-based súradniciach. Názvy a typy sú zo sekundárneho Nitemare3D_katalog.html verzia 3, epizóda 2 level 1; ide o definície mapového editora. Nepotvrdzujú samotný runtime mechanizmus.

| Pozícia | Stena ID/trieda | Objekt ID/trieda | Popis katalógu |
|---|---|---|---|
| (29,59) | 38h/01h | 62h/03h | Objekt „Secret panel“ na bežnej stene |
| (22,53) | A3h/32h | 00h/00h | „Other Side Elevator Door“, DOORH |
| (22,51) | 55h/1Dh | 00h/00h | „Elevator 1 - Floor 2“, WARP_E1 |
| (55,2) | 54h/1Dh | 00h/00h | „Elevator 1 - Floor 1“, WARP_E1 |
| (35,59), (35,60) | 3Bh/16h | 00h/00h | „Other Side Bedroom - Broken Mirror“, WARP_S2 |

Spoločné WARP_E1 a označenie Elevator 1 predstavujú hypotézu páru (22,51)↔(55,2); nepreukazujú smer, podmienky ani to, že ide o cieľ teleportu za behu. Rovnako objekt 62h označený ako SECRET nepreukazuje, že sa táto konkrétna stena dá úspešne otvoriť alebo že prístup za ňu vedie k predmetom. Hranica BFS ignoruje teleporty a aktívne zmeny stien, preto jej nedosiahnuteľnosť nemožno preniesť na skutočnú hru.

K rozlíšeniu možností treba sledovať kód obsluhy triedy steny 1Dh a objektu 03h, mapový stav pred/po interakcii, súradnice hráča a v prípade výťahu cieľovú bunku; testovať aj podmienku otvorenia dverí na (22,53). B004 ostáva OPEN.
