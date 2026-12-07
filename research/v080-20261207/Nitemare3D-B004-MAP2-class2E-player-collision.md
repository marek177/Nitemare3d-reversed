# B004 — kolízia hráča po zmene stenového záznamu 2Eh

Samotná zmena po zásahu z 2Eh na 2Dh v 28-bajtovom stenovom zázname nestačí na uvoľnenie bunky (42,13) v banke 1 MAP.2. Pohyb hráča číta samostatný bajt mapy a globálny príznak podľa surového ID.

| Krok v DOS 2.0 | Dôkaz |
| --- | --- |
| Hráčov pohyb ide cez IMG:6914 → 6488. | IMG:653F, 6582, 65E1 a 6623 volajú IMG:6378 s dvojicami buniek. |
| IMG:6378 načíta prvý bajt oboch buniek. | IMG:6387–639D indexuje DS:D00Ch surovými hodnotami. |
| Bit 04h zastaví navrhovaný pohyb. | IMG:63A0–63AC skáče pri nastavenom bite na IMG:6474 a návrat AX=0 na IMG:6481. Test záznamu dverí nasleduje až pri bite 08h. |
| ID 09h v bunke (42,13) má blokujúci bit. | Bajt na ofsete 8D6h v MAP.2 má hodnotu 09h. Prevod m[2+09h] dáva 2Eh. IMG:1133–1144 nastaví 04h triedam 01h až 30h vrátane 2Eh aj 2Dh. |
| Vetva zásahu IMG:8054–8090 mení stenový záznam. | Zapisuje +03h, +06h, +04h a čas +08h/+0Ah. Pri týchto zápisoch ostáva mapový bajt a tabuľka príznakov nedotknutá. |

IMG:104BE obsahuje samostatný mechanizmus, ktorý nulovaním prvého bajtu buniek na IMG:1054C alebo 1056C odstráni príslušný identifikátor steny. Na tejto mape sa ID 00h prekladá na triedu 00h bez bitu 04h. Väzba tejto rutiny na zásah 2Eh alebo ďalšiu hernú udalosť zostáva neoverená. Statický výsledok dokladá, že prechod po zásahu vyžaduje ďalšiu zmenu kolízneho stavu. B004 ostáva OPEN.

Použité vstupy: MAP.2 z n3dfull, SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756. N3D-UNFU.exe, SHA-256 552d250ef773014a7f56ecdd7939559005fa990ebc7a6e435e6a7a49d372f301. IMG adresy sú relatívne k obrazu po MZ hlavičke 200h.
