# B004 — hranica dosahu zo štartovej bunky MAP.2

V banke 1 MAP.2 je jediný objekt triedy 02h na (22,59), surové ID 01h. Toto je štartový bod modelu. Použitá mapa z n3dfull má SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756.

Prehľadávanie 64 × 64 buniek po kolmých hranách pri povolenej triede steny 44h dosiahlo 72 buniek. Model ignoroval počiatočné objekty ako prekážky a nezahŕňal interakcie, teleporty ani zmeny stien. Po povolení tried 31h, 32h, 3Fh a 40h dosiahol 74 buniek. V oboch modeloch leží predmet ID 09h na (29,54) v dosahu po 12 hranách a predmety ID 07h na (32,25), ID 0Ah na (43,29) aj palička ID 26h na (58,56) sú mimo dosahu. ID 09h dáva variant 0 triedy 30h, kým dvere pri výstupe vyžadujú variant 1.

| Bunka na hranici modelu | Trieda steny | Sused dostupný zo štartu | Kolmé kroky k susedovi |
| --- | --- | --- | ---: |
| (22,53) | 32h, ID A3h | (22,54) | 5 |
| (22,51) | 1Dh, ID 55h | (22,52), po povolení 32h | 7 |
| (29,59) | 01h, ID 38h, objekt ID 62h triedy 03h | (29,60) | 8 |
| (35,60) | 16h, ID 3Bh | (34,60) | 13 |
| (35,59) | 16h, ID 3Bh | (34,59) | 14 |

Tabuľka zachytáva odlišné bunky od bežných okrajových stien triedy 01h bez objektu. Povolenie buniek triedy 16h alebo 1Dh ako jednoduchých priechodov ani povolenie (29,59) samostatne nepripojilo požadované predmety. Doterajšia 27-kroková trasa dokladá iba úsek od paličky k výstupu v podmienenom modeli. B004 ostáva OPEN. Na úplnú trasu chýba overenie interakcií a dynamickej zmeny mapy pri štarte epizódy 2.
