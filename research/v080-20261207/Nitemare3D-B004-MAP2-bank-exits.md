# B004 — výstup z banky 1 v MAP.2

V kanonickom MAP.2 (SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756) je jediná bunka steny triedy 09h v banke 1 na (52,60). Jej surové ID je 3Fh, bajt je na ofsete 206Ah. Trieda sa číta z prevodníka na ofsete 2 + ID. Súradnice sú nulové, banky v tabuľke jednotkové.

| Banka | Bunky triedy 09h | Výsledok obsluhy triedy 09h |
| --- | --- | --- |
| 1 | (52,60) | banka 2 |
| 2 | (60,10) | banka 3 |
| 3 | (1,27) | banka 4 |
| 4 | 13 buniek v oblasti x=37–41, y=10–13 | banka 5 |
| 5 | (59,10) | banka 6 |
| 6 | (59,33) | banka 7 |
| 7 | (59,56) | banka 8 |
| 8 | 13 buniek v oblasti x=55–59, y=40–43 | banka 9 |
| 9 | (39,26) | banka 10 |
| 10 | 0 buniek | — |

IMG:727–733 preloží surový bajt steny cez DS:D30Eh. IMG:115C–116C nastavuje bit 08h v DS:D00Ch iba pre triedy 31h–40h, takže trieda 09h smeruje cez IMG:747–74C na IMG:7DC. FAR cieľ 00F7:02F2 je IMG:1262. Pre triedu 09h vykoná IMG:1299 inkrement banky o 1. Trieda 0Ah by pridala 2, no v tomto MAP.2 sa medzi stenami žiadnej banky nenachádza. Pri zmene odovzdá IMG:7F2–7F7 selektor epizódy a nový index do IMG:DBEA. IMG:DC0D nové číslo uloží do DS:626Ch.

Pre skúšku prenosu paličky je v banke 1 dvojica kontrolných bodov (58,56) pre predmet a (52,60) pre výstup. Pri aktivácii výstupu kód predpovedá zmenu DS:626Ch z 0 na 1, s rovnakou epizódou. Pohyb medzi týmito bodmi, podmienky dosiahnutia výstupu a stav inventára po načítaní sa v tomto kroku za behu netestovali. B004 ostáva OPEN.
