# B004 — zásah steny 2Eh a cesta ku kľúču v MAP.2

Bunky (42,13), (43,13), (47,11) a (48,11) v banke 1 majú rovnaké surové ID 09h, ktoré prevodník stien mapuje na 2Eh. Z týchto štyroch je (42,13) jediná, ktorej samostatné povolenie v modeli prepojí oblasť pri prvom teleporte s predmetom 07h na (32,25).

| Dodatočne povolená bunka | Dosiahnuteľné bunky od (56,2) | Vzdialenosť k predmetu 07h |
| --- | ---: | ---: |
| Žiadna | 72 | — |
| (42,13) | 138 | 32 krokov |
| (43,13) | 73 | — |
| (47,11) | 93 | — |
| (48,11) | 93 | — |

Model povoľuje kolmý pohyb cez 44h, otvorené dvere (57,2) a uvedenú dodatočnú bunku. Ignoruje kolízie s objektmi. Ani podmienený prechod cez (42,13) nesprístupní predmet 0Ah na (43,29) alebo paličku na (58,56).

V DOS 2.0 IMG:1133–118E nastavuje triede 2Eh okrem iného príznaky 04h a 10h. Volajúci na IMG:81C8 odovzdá bunku a súradnice zásahu do IMG:7F96. IMG:7FD0–7FDC testuje oba bity steny. Obsluha IMG:8017–8032 vyhľadá zodpovedajúce 28-bajtové stenové záznamy podľa triedy a súradníc, s náhradným vyhľadávaním triedy 2Dh. Pre 2Eh IMG:8054–8064 vynuluje pole +03h, prepíše pole triedy +06h na 2Dh a zapíše index z DS:D50Eh do +04h. IMG:807A–8090 obnoví časové polia záznamu. Táto vetva mení stenové záznamy. Samotné otvorenie kolíznej bunky z týchto zápisov ešte nevyplýva.

Vstupy sú rovnaký MAP.2 z n3dfull (SHA-256 938b7e79c9881eab71fdef4b7afa9b0482c870c808785f599a4ba52093d44756) a obraz N3D-UNFU.exe od ofsetu 200h (SHA-256 EXE 552d250ef773014a7f56ecdd7939559005fa990ebc7a6e435e6a7a49d372f301). Zásah a následný pokus o prechod sa v tomto kroku nemerali za behu. B004 ostáva OPEN.
