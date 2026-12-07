# DOS 2.0 MAP.2 — nezávislé overenie kandidátov cesty k robotom

Vstup: MAP.2 SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756, 10 blokov po 8192 B. Každý blok 4096 dvojíc stena/objekt. Stena sa mapuje cez bajt hlavičky 2+raw, objekt cez 258+raw. Statický úplný sken nezávisle reprodukoval všetky počty publikované v Nitemare3D-B004-MAP2-bank-exits.md a Nitemare3D-B004-MAP2-wand-ammo.md:

| Blok 1-based | ID paličky 26h | ID munície 2Bh | Objekty tried 10h/17h/18h | Steny triedy 09h / 0Ah |
|---:|---:|---:|---|---|
| 1 | 1 | 0 | 0/0/0 | 1/0 |
| 2 | 0 | 18 | 22/0/0 | 1/0 |
| 3 | 0 | 1 | 13/0/0 | 1/0 |
| 4 | 0 | 6 | 12/0/0 | 13/0 |
| 5 | 0 | 5 | 18/0/0 | 1/0 |
| 6 | 0 | 0 | 17/0/0 | 1/0 |
| 7 | 0 | 1 | 0/7/16 | 1/0 |
| 8 | 0 | 0 | 0/0/19 | 13/0 |
| 9 | 0 | 4 | 0/12/8 | 1/0 |
| 10 | 0 | 0 | 0/0/5 | 0/0 |

V skúmanej mape je palička iba v bloku 1; prvé ciele triedy 10h sú už v bloku 2; prvé triedy 17h a 18h v bloku 7. Prechod od bloku 1 k týmto cieľom teda podľa statického mapovania vyžaduje preniesť vlastníctvo a získať/udržať dostatok munície alebo použiť iný legálne dosiahnutý spôsob; inventár za behu a reálna priechodnosť neboli merané. Polia triedy 09h predstavujú kandidátov pre predtým opísanú obsluhu prechodu, nie dôkaz ich aktivovateľnosti alebo prístupnej súvislej cesty. Trinásť stien nie je automaticky trinásť samostatných východov.

Praktická kontrola: zaznamenať banku a episode, DS:4194h, DS:41B0h, DS:418Fh pred a po každej zmene banky; pri zásahu zachytiť target OBJECT+06h, SI a RNG. Kontrola iba mapových dát nie je dôkaz prenosu ani zásahu. B004 ostáva OPEN.
