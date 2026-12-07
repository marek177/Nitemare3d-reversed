# B004 — kľúčové podmienky na trase v MAP.2

| Bunky | Stena a variant | Podmienka obsluhy | Predmet v banke 1 |
| --- | --- | --- | --- |
| (48,52), (48,55) | 83h → trieda 33h, variant 2 | DS:4192h & 04h | (32,25), ID 07h, trieda 2Fh |
| (52,58) | A8h → trieda 3Ah, variant 1 | DS:4193h & 02h | (43,29), ID 0Ah, trieda 30h |

IMG:1081C–10834 vyráta variant stenového záznamu ako (surové ID − prvé ID triedy) / 2. Prvé ID sú 7Fh a A6h. Snímka DOSBox-X scene.sav (SHA-256 5d83dee74da77164c374ad0fca8520719a2e2738afb8d51b66a0dfc035a93238) má v časti Memory na 36D74h, 36D90h a 33788h záznamy s príslušnými trojicami ID, variant a trieda na poliach +00h, +01h a +06h. Väzbu na bunky dávajú vedúce slová záznamov zo zoznamu na báze Memory:26518h, s lokálnymi ofsetmi 30F4h, 3118h a 312Ah. Snímka pochádza z prvého spustenia DEMO.2 v úplnej inštalácii n3dfull.

IMG:768–784 pri triedach 33h–38h preskočí otvorenie, ak požadovaný bit DS:4192h chýba. IMG:788–7B4 pri triedach 39h–3Ah a nevlastnenom bite DS:4193h zobrazí správu a ukončí obsluhu. Pri úspešnom teste obsluha pokračuje k IMG:7C6–7D2. Tieto kontroly bit nemažú.

Prevodník objektov v MAP.2 dáva triede 2Fh prvé ID 05h a triede 30h prvé ID 09h. Podľa IMG:B896–B8A6 je variant rozdiel surového a prvého ID. Vetvy IMG:B614–B622 a IMG:B625–B634 nastavia príslušné bity pri zdvihnutí. Predmet 09h na (29,54) je variant 0 triedy 30h a nastavuje bit 01h.

Pôvodná 27-kroková trasa začína až pri paličke a predpokladá získané predmety z tabuľky. Otvorenie pri hráčovej akcii a prechod s paličkou z banky 1 do 2 zostávajú za behu neoverené. B004 ostáva OPEN.
