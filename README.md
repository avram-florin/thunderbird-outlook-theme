# ThunderLook: Thunderbird în stil Outlook 365

Temă pentru **Thunderbird 161** pe Windows 11 care aduce aspectul **New Outlook / Microsoft 365**:
variantele Light și Dark, lista de mesaje cu avatare, pagina de start și bara de formatare. Totul e într-o singură extensie: se instalează dintr-un fișier, fără copiat foldere.

| Light | Dark |
|---|---|
| ![Light: lista și pagina de start](capturi/demo/light-lista-start.jpg) | ![Dark: lista și pagina de start](capturi/demo/dark-lista-start.jpg) |
| ![Light: mesaj deschis și butoane la hover](capturi/demo/light-mesaj-hover.jpg) | ![Dark: mesaj deschis și butoane la hover](capturi/demo/dark-mesaj.jpg) |

Capturile sunt făcute într-un profil demo, cu mesaje inventate (`example.com`).

<img src="capturi/demo/logo.png" width="96" alt="Logo-ul ThunderLook: pătratul cu T și plicul, cu flăcări albastre"> Logo-ul din colțul din stânga sus și iconița ferestrelor: pătratul cu T, cu un plic abia sugerat în fundal și flăcări albastre.

## Ce conține

| Fișier | Rol |
|---|---|
| `thunderlook.xpi` | tema gata de instalat (un singur fișier) |
| `extensie/` | sursa: `implementation.js` (Experiment API), pagina de start (`home/`) și tema (`tema/`) |
| `extensie/tema/tema.css` | punctul de intrare al temei: Light, Dark peste el când e pornit, apoi geometria |
| `extensie/tema/userChrome*.css` | geometria (`userChrome.css`) și paletele de culori (`-light`, `-dark`) |
| `extensie/tema/userContent.css` | corpul mesajelor, Agenda și Setările |
| `extensie/tema/Icons/` | iconițe Fluent din [FluentBird](https://github.com/Deathbyteacup/fluentbird) (MIT, iconițe Microsoft Fluent UI) și logo-ul |
| `iconita-windows.cmd` | opțional: logo-ul pe scurtăturile Windows (cere o dată acceptul de administrator) |
| `README.txt` | instrucțiunile complete, în detaliu |

## Ce face

- **Interfața**: bara de sus albastră, iconițele colorate ale aplicațiilor în bara din stânga, iconițe de foldere monocrome, panouri rotunjite, accent albastru Microsoft, foldere și fonturi la mărimile din Outlook (măsurate pe ecran).
- **Lista de mesaje** (extensia): avatar cu inițiale, numele expeditorului, subiectul cu dată scurtă în format de 24 de ore, primul rând din mesaj. Butoane la hover pentru citit/necitit, arhivează și șterge.
- **Panoul de citire**: mesajul ca o foaie separată (subiectul pe fundalul ferestrei, antetul și conținutul pe o pagină cu colțuri rotunjite), avatarul lângă expeditor, butoane plate, buton „✕ Închide”.
- **Teme Light și Dark** schimbate pe loc din comutatorul lună/soare din antetul mesajului, în toată aplicația (și corpul mesajelor).
- **Aranjare**: lista, pagina de start și mesajul sunt carduri cu umbră difuză și spații egale de 12px; mesajul începe la aceeași înălțime cu primul rând din listă.
- **Logo** în colțul din stânga sus (pătratul cu T și un plic abia sugerat, cu flăcări albastre), același logo ca iconiță a ferestrelor (extensia) și pe scurtăturile Windows, cu `iconita-windows.cmd` (cere o dată acceptul de administrator).
- **Fereastra de scriere**: câmpurile în culorile temei și bara de formatare după modelul Brainly Text Area din Figma, cu mărimea fontului ca număr („− 13 +”, extensia).
- **Pagina de start** (extensia): ora, data, vremea și prognoza pe 3 zile (Open-Meteo), ultimele mesaje cu steluță din Inbox, fundal din Wallhaven (fără cont) sau ilustrația Thunderbird.

- **Limba**: română și engleză (`extensie/_locales`). Implicit urmează limba Thunderbird; din setările paginii de start se poate alege Română sau English. Textul listării pentru addons.thunderbird.net e în `docs/listare-amo.md` (ATN nu primește deocamdată extensii noi cu Experiment API, așa că ThunderLook se distribuie din GitHub Releases).

## Instalare pe scurt

1. Descarcă `thunderlook.xpi` din ultima versiune de pe [GitHub Releases](https://github.com/avram-florin/thunderbird-outlook-theme/releases/latest).
2. În Thunderbird: **Add-ons and Themes** → rotița → **Install Add-on From File** → `thunderlook.xpi` (sau trage fișierul peste fereastra Add-ons) și confirmă **Add**.
3. Tema se aplică după instalare (dacă nu, repornește Thunderbird). Dezinstalarea din Add-ons readuce aspectul Thunderbird.
4. Actualizările vin singure: extensia verifică `updates.json` din acest repo și descarcă versiunile noi din Releases (de la 3.2.1; o versiune 3.2.0 instalată din fișier se înlocuiește o dată manual).
5. Dacă aveai o versiune până la 3.1 (ID-ul vechi `outlook-cards@lexicon.local`), scoate-o întâi din Add-ons: de la 3.2 ID-ul e `thunderlook@lexicon-software.ro`, iar Thunderbird le vede ca extensii diferite. Orașul și sursa fundalului se aleg din nou.
6. Opțional, logo-ul pe scurtăturile Windows și în taskbar: dublu clic pe `iconita-windows.cmd`.

Dacă ai folosit versiunea veche (fișierele în `chrome\` din profil), șterge din `chrome\` fișierele `userChrome*.css`, `userContent.css` și folderul `Icons`, ca să nu se încarce tema de două ori.

Tema se schimbă pe loc din comutatorul lună/soare din antetul mesajului (Light/Dark în toată aplicația, fără repornire). Detaliile, selectorii verificați și ce nu se poate face sunt în `README.txt`.

## Confidențialitate

Previzualizarea mesajelor se citește local, din copia offline, fără cereri în rețea, și stă doar în memorie. Pagina de start face cereri doar către Open-Meteo (coordonatele orașului) și către Wallhaven (tema fotografiilor), fundalul implicit; cu ilustrația Thunderbird ca fundal nu se face nicio cerere către Wallhaven.

## Credite

Iconițele din `extensie/tema/Icons/` provin din [FluentBird](https://github.com/Deathbyteacup/fluentbird) de Danny King (MIT) și sunt iconițele Fluent UI de la Microsoft (MIT). Licența e în `extensie/tema/Icons/LICENSE.txt`.

## Licență

Codul (CSS, extensia, scripturile) e sub licența MIT, în `LICENSE`. Logo-ul nu e inclus în licența MIT. Din 3.1, logo-ul are flăcări în loc de pasăre, după răspunsul Mozilla; logo-ul vechi cu pasăre a fost scos. „Outlook” e marcă Microsoft.

Thunderbird is a trademark of mozilla.org. ThunderLook is not part of, endorsed by, sponsored by, or otherwise affiliated with Mozilla.org or any other Mozilla entity. ThunderLook is not affiliated with or endorsed by Microsoft either.

Mozilla a acceptat numele ThunderLook cu această declarație în descrierea extensiei (răspunsul e în `docs/mozilla-trademark-raspuns-2026-11.md`). Pe addons.thunderbird.net, descrierea trebuie să conțină textul de mai sus.
