# DOS 2.0 MAP.2 banka 1 — kritické bunky statického modelu trasy

Vstup: MAP.2 SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756. Reprodukcia mapového modelu Nitemare3D-B004-MAP2-wand-exit-route.md: štart (58,56), cieľ (52,59), 4 smery, prázdna počiatočná objektová vrstva okrem štartovacej bunky, povolené triedy stien 44h,33h,3Ah. Triedy sa získavajú z hlavičky MAP.2. BFS vracia najkratšiu trasu 27 krokov.

| Podmienka modelu | Počet dosiahnutých buniek | Dosiahnuteľnosť cieľa |
|---|---:|---|
| Povolené 44h,33h,3Ah | 134 | áno, 27 krokov |
| Len 44h | 27 | nie |
| 44h a 33h | 132 | nie |
| 44h a 3Ah | 27 | nie |

Doplňujúca kontrola odstraňovaním konkrétnej bunky: ak je ktorákoľvek z (48,52), (48,55), (52,58) samostatne z modelu vylúčená, cieľ nie je dosiahnuteľný. Preto sú všetky tri nevyhnutné vo všetkých cestách podľa tohto modelu, nie iba na vybranej 27-krokovej trase. Prvé dve majú triedu 33h, tretia 3Ah.

Tento záver závisí od zvoleného modelu prázdnych statických objektov a povolených tried. Nevylučuje iný spôsob pohybu, otvorenie ďalších stien/dverí, dynamické zmeny mapy alebo inú podobu kolízie v hre. Priechodnosť troch buniek a aktivácia výstupu musia byť zistené z kódu či kontrolovaného runtime testu. Žiadny priechod hrou tu nebol vykonaný. B004 ostáva OPEN.
