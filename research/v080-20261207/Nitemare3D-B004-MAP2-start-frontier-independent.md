# DOS MAP.2 banka 1 — nezávislé overenie hranice dosahu zo štartu

Súbor MAP.2 SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756. Počiatočný bod (22,59) podľa Nitemare3D-B004-MAP2-start-frontier.md; BFS 4 smery, 64×64 buniek, wall class z tabuľky 2+ID. Objekty sú ignorované; interakcie, teleporty, veľkosť hráča a dynamické zmeny nie sú simulované. Ide o hypotetický graf, nie runtime dôkaz.

| Povolené triedy stien | Počet dostupných buniek | ID 09h (29,54) | ID 07h (32,25), ID 0Ah (43,29), ID 26h (58,56) |
|---|---:|---|---|
| 44h | 72 | 12 krokov | všetky mimo grafu |
| 44h,31h,32h,3Fh,40h | 74 | 12 krokov | všetky mimo grafu |
| predchádzajúce + 16h,1Dh | 77 | 12 krokov | všetky mimo grafu |

Prvé dve množiny a vzdialenosť 12 nezávisle reprodukujú predchádzajúcu správu. Nový kombinovaný variant povoľuje súčasne 16h aj 1Dh globálne (všetky bunky týchto tried), nielen jednotlivé susedné bunky. Ani toto rozšírenie nezískalo cieľové pozície. Nie je tým vylúčená cesta v reálnej hre: iné triedy, objekty, aktivácie alebo teleporty môžu súvislosť zmeniť a hypoteticky pridané triedy nemusia byť vôbec prechodné.

Na predtým opísanej hranici potvrdené surové ID/triedy: (22,53) A3h/32h; (22,51) 55h/1Dh; (29,59) stena 38h/01h + objekt 62h/03h; (35,60) a (35,59) 3Bh/16h. Graf nevypovedá o skutočnej priechodnosti, správaní alebo použití objektu 62h. Ďalší krok: vysledovať obsluhu a runtime zmenu týchto bariér, predovšetkým interakciu 62h, a zmerať zápisy do mapového bloku a pohyb hráča. B004 ostáva OPEN.
