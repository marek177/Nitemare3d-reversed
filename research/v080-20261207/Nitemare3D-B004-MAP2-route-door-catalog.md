# DOS MAP.2 banka 1 — katalóg kritických stien a kľúčov

Súbor MAP.2 SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756. Katalóg Nitemare3D_katalog.html verzia 3, epizóda 2, level 1; atribúty mena sú sekundárne editorové popisy, nie dôkaz mechaniky pôvodného DOS kódu. Surové bajty a triedy overené priamo v MAP.2.

| Bunka | Stena ID / trieda | Katalógový typ a popis |
|---|---|---|
| (48,52), (48,55) | 83h / 33h | DOORVL, Logs-Locked Blue Door, TILES009.PRI12 |
| (52,58) | A8h / 3Ah | DOORHI, Trans. Chamber Door 2, TILES010.TRA02 |

BFS audit Nitemare3D-B004-MAP2-route-critical-cells.md ukazuje nevyhnutnosť týchto buniek za presne jeho predpokladov. Katalóg na tej istej mape uvádza Key 3 (blue), ID 07h na (32,25), a karty ID 09h na (29,54), 0Ah na (43,29). Overením príslušných objektových bajtov v MAP.2 vychádzajú 07h→trieda 2Fh, 09h a 0Ah→trieda 30h; pozície sú 0-based.

Hypotéza: modrý kľúč môže súvisieť s modrými zamknutými dverami. Zhodné označenie farby a prítomnosť v mape nepreukazujú, že konkrétna hra páruje tento kľúč s 83h, ani či bol získaný alebo sú dvere otvoriteľné. Pre A8h nepredpokladáme podmienku karty alebo kľúča. Treba vysledovať triedy 33h a 3Ah cez akčný dispatcher, porovnania inventára a aktualizáciu steny, potom vykonať kontrolovaný prejazd s/bez kľúča a zaznamenať stav. Trasa a podmienky runtime stále otvorené; B004 ostáva OPEN.
