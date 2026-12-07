# B004 — trasa od paličky k výstupu v MAP.2

Najkratšia trasa podľa nižšie uvedeného modelu mapy má 27 kolmých krokov. Začína na bunke paličky (58,56), končí na (52,59). Výstup triedy 09h na (52,60) je odtiaľ v smere rastúceho Y.

| Z bunky | Do bunky | Kroky |
| --- | --- | ---: |
| (58,56) | (55,56) | 3 |
| (55,56) | (55,55) | 1 |
| (55,55) | (54,55) | 1 |
| (54,55) | (54,52) | 3 |
| (54,52) | (47,52) | 7 |
| (47,52) | (47,55) | 3 |
| (47,55) | (52,55) | 5 |
| (52,55) | (52,59) | 4 |

Počiatočné objekty sú po zdvihnutí paličky na tejto trase prázdne. Tri bunky vyžadujú osobitné overenie priechodnosti: (48,52) a (48,55) majú surové ID 83h a triedu 33h, (52,58) má ID A8h a triedu 3Ah. Ostatné bunky trasy majú triedu steny 44h. Z troch ďalších kolmých susedov výstupu má každý triedu 01h.

Kontrola mapy použila plný blok 1 (64×64), prvý bajt bunky ako index do prevodníka od ofsetu 2 a druhý bajt ako index do prevodníka od ofsetu 258. Prehľadávanie do šírky povoľovalo 44h, 33h a 3Ah, prázdny počiatočný objekt a štart na paličke. SHA-256 MAP.2 je 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756.

IMG:7660–767D volá IMG:0704 pri nenulovom zmenenom stave akcie a uloží jeho stav do DS:0B5Dh. IMG:070A–0733 pridá smerový posun z DS:0822h k ukazovateľu bunky hráča a preloží stenu v cieľovej bunke. Preto sa v koncovom bode sleduje aktivácia smerom na výstup 09h. Trasa je statická a podmienená otvorením troch označených buniek. Pohyb, dynamickú obsadenosť a prenos inventára za behu tento krok nemeral. B004 ostáva OPEN.
