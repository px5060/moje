# RULES — rodzina aplikacji SZUKAJ (stan ustaleń)

Ten plik jest wspólny dla repo: `szukaj50`, `szukaj60`, `szukaj50plus`, `szukaj60plus`, `szukajbust50`, `szukajbust60`.
Zapisuje reguły i ustalenia z rozmów, żeby przetrwały streszczenie (kompakcję) kontekstu i nowe sesje.

## Sposób pracy

- **Na ekranie zamiast „BUST” piszemy „LOST”** (BUST-y → LOST-y, busty → losty) we wszystkich SZUKAJ, MOJE i RAZEM 50/60 — tylko napisy (funkcja `LOSTIFY`), dane / zapisy / obliczenia bez zmian. Wyjątek: tabela i modele „BUST” w RAZEM T60 (BUST 012, BUST ODM, np. B0A). Nazwa appki SZUKAJ BUST, adres i ikona bez zmian.

- Rozmowa po polsku, prosto, bez żargonu. Symbole z `x` (np. `x1x`, `00x`) zostają — użytkownik je rozumie.
- **PR scalany dopiero po słowie „scal”** od użytkownika. Nigdy samodzielnie.
- Gałąź robocza: `ccr-70037d68-ntwxyk` (po scaleniu: odtworzyć od `origin/main`).
- Edytuje się `szukaj/szukaj_template.html`, potem build: `cd szukaj && python3 build_szukaj.py t50|t60` → `../index.html`.
  Para 50/60 ma identyczny szablon — zmiana w jednym = skopiować do drugiego (BUST i SZUKAJ+ mają własne szablony).
- Przy każdej zmianie podbić `APP_VER` (nagłówek pokazuje wersję; appka sama proponuje odświeżenie).
- Zmiana „dla wszystkich SZUKAJ” = SZUKAJ 50/60 + SZUKAJ+ 50/60 (+ BUST 50/60, jeśli funkcja tam istnieje).
- Test przed PR: Playwright z Chromium (`/opt/pw-browsers/chromium`), sprawdzić brak błędów JS i wynik na danych.
- Adresy: `https://px5060.github.io/<repo>/`. Kody wspólne z RAZEM (`t50razem_v1_added` / `t60razem_v1_added`).
- **T60 RAZEM: przełącznik „BET xx1 ⇄ / x1x”** — na xx1 widać PIKOFF, BUST, TRÓJKA, MIX3, SZUKAJ (tylko modele BET xx1); na x1x tylko TOP5 i TOP7.
- RAZEM: T50 = repo `all50` (src + build.py → `index.html`, `pages/t50razem/` kopiowane do repo `t50razem`), T60 = repo `all60` (sam `index.html`, appki jako JSON w `APPS = […]`).

## Model i gra

- Model: STEP (SERIA ×x albo UKŁAD p→q) → TRIGGER → zakład na wierszu TRIGGER + offset. SZUKAJ+: dodatkowo STEP2 i TRIGGER ×2/×3.
- Cel: T50 `x1x`; T60 `x1x` lub `xx1`. Kurs 3,0. WIN = +2 × stawka.
- Progresja K8 trwała: 8 · 8 · 16 · 32 · 64 · 128 · 256 · 512 zł. WIN → krok 1. **BUST = przegrany krok 8 (512 zł bez trafienia)** → krok 1.
- **Cykl** = gra modelu do WIN albo BUST (to NIE są wiersze; jeden cykl trwa różną liczbę wierszy).
- Kryteria (domyślne): do 200 cykli max 5 BUST, do 300 max 9, do 400 max 11, ponad 400 max 11, min. 100 cykli.
- Pula modeli liczona w chmurze (`search.py`); w telefonie każdy kod przelicza całą pulę. Szukanie w telefonie wyłączone.

## Ekran GRA (SZUKAJ / SZUKAJ+)

- „krok:” — **k1 8 zł, k2 8 zł, 16 … 512 zł** (k1…k8); domyślnie 64/128/256. Pokazuje modele po TRIGGERZE na wybranych krokach.
- „cykle:” — przedziały 100–200 · 201–300 · 301–400 · ★ 401+ oraz **BUST**.
- **BUST** (lista) — tylko modele, których **ostatni zakończony cykl to BUST i od BUST-u nie było WIN** (po WIN model znika).
  Filtrowana po krokach jak przedziały (zaraz po BUST-cie model jest na k1).
  - „poprz. BUST: **≤ 20 cykli**” / „**21–40 cykli**” — odstęp **w cyklach** od poprzedniego BUST-u modelu (model z jednym BUST-em nie wchodzi).
  - „**po BUST**” — model w cyklu zaraz po BUST-cie, GRA na następnym wierszu albo zakład za 2–3 wiersze.
  - Model z zakładem (na kroku) ma pod wierszem BUST-u kartę jak pozostałe (pomarańczowa przy GRA na następnym).
- Biało-czerwona ramka karty = model w cyklu zaraz po BUST-cie (`sinceB === 0`).
- Znaczki jak w RAZEM: **pomarańczowy** = ile modeli gra na następnym wierszu, **żółty** = GRA za 2–3 wiersze
  (przycisk BUST, „moje · busty”, dolny przycisk MOJE).

## MOJE

- **MOJE tylko w aplikacji MOJE**: w SZUKAJ, SZUKAJ+, SZUKAJ LOST i RAZEM 50/60 nie ma już zakładek MOJE / MOJE GRY / MOJE ZAKŁADY / „w grze” / „losty”. Zostaje tylko przycisk dodania modelu do MOJE (okno statystyk). Dane (listy, zakłady) bez zmian — czyta je aplikacja MOJE.

- „▶ moje” na GRA: podzakładki **gry** · **busty** · **w grze** (w BUST: „▶ MOJE”: gry · w grze).
- **gry** — modele dodane „▶ Gram ten model”, śledzone do WIN albo kroku 8.
- **busty** — BUST-y moich modeli od dodania; **zostają po usunięciu modelu z MOJE** (✕ usuwa wpis); znikają po WIN modelu.
- **w grze** — zapisane zakłady (MOJE ZAKŁADY): postawione i czekające na wynik + przegrane, gdy progresja modelu trwa.
- Dolny przycisk MOJE: żółty = za ile wierszy GRA w moich modelach, pomarańczowy = ile gra na następnym; świeci, gdy jest zakład.

## TABELA i inne

- TABELA chronologicznie; dotknięcie wiersza → łańcuch STEP/TRIGGER, ponowne → zamyka; przytrzymanie → STATYSTYKI.
- Dotknięcie wiersza WIN/przegrana → okienko z wynikami wszystkich modeli na tym wierszu.
- Po wpisaniu kodu na wierszu gry: okienko WIN/PRZEGRANA, przejście do tabeli i rozbłysk wiersza.
- Statystyki: pasek „Ostatnie N cykli” to cykle (W krok / BUST), nie wiersze.
- RAZEM: okno „Statystyki modelu” musi mieć białą czcionkę w każdej tabeli (TRÓJKA, 2-SLOT, MIX3 miały czarną — poprawione);
  T60 MIX3 → STATY w układzie TRÓJKI (T50Stat).

## Aplikacja MOJE (repo `moje`, adres `/moje/`)

- Na pasku aplikacji przycisk **📓 ZESZYT** (`/zeszyt/`, repo `zeszyt`) — karty z papierowego zeszytu TRÓJKA.

- Zbiera MOJE (modele, które gram) i MOJE ZAKŁADY ze wszystkich SZUKAJ / SZUKAJ+ / BUST, T50 i T60 — czyta wspólną pamięć telefonu, nic nie kopiuje.
- Przycisk w oknie statystyk SZUKAJ / SZUKAJ+ „⇢ Gram — dodaj do MOJE i otwórz” zastąpił dawne „Dodaj do RAZEM — zakładka SZUKAJ”.
- Poza tym przyciskiem aplikacji źródłowych **nie zmieniamy** pod MOJE.
- W aplikacji MOJE są też modele z MOJE GRY w RAZEM 50/60 (stan liczy RAZEM w ukrytej ramce).
- Wpis kodów w MOJE: przy każdej tabeli ostatni kod i kiedy wpisany („5 minut temu”, „2 dni temu”).

- **🙈 Ukryte w ZAKŁADACH (1.43.0)**: model z zakładami można ukryć z OCEN („🙈 Usuń analizę i ukryj w ZAKŁADACH”, z potwierdzeniem) — znika z wszystkich list ZAKŁADÓW, z TERAZ / LOST i ze znaczków, ale **wynik zostaje** (zakłady liczą się dalej, decyzja użytkownika). Lista `moje_v1_zakukr` [{u: uid, n, t}] jedzie w `stan.json`; „↶ Pokaż” w ZAKŁADY → 🙈 UKRYTE MODELE cofa.

## Kolejność stanów w MOJE (aplikacja MOJE)

- Grupy 🟧 GRAJ TERAZ, 🟨 ZA CHWILĘ, 🟦 CZEKAJĄ (i ✅ ZAKOŃCZONE, ⏸ CZEKAJĄ NA BANK) na TERAZ, LOST i BANK można zwijać i rozwijać (dotknięcie nagłówka). Stan każdej grupy jest zapamiętany (`moje_v1_fold`) i zostaje po wpisaniu kodu / odświeżeniu. Domyślnie: GRAJ TERAZ i ZA CHWILĘ rozwinięte, CZEKAJĄ na TERAZ zwinięte.

- Model po dodaniu: 🟦 CZEKAJĄ (na STEP / TRIGGER) → 🟨 ZA CHWILĘ (TRIGGER był) → 🟧 GRAJ TERAZ (zakład na następnym wierszu).
- Przegrany krok (np. k2 nie wszedł) → model wraca do CZEKAJĄ → ZA CHWILĘ → GRAJ TERAZ na kolejnym kroku (do k8).
- **WIN → ✅ ZAKOŃCZONE** (koniec gry modelu).
- **BUST (przegrany k8) → ✅ ZAKOŃCZONE (✖ BUST k8) i jednocześnie zakładka BUST** (biało-czerwona ramka), dopóki po BUST-cie nie ma WIN. W zakładce BUST model gra normalnie dalej na kolejnych krokach: 🟦 CZEKAJĄ → 🟨 ZA CHWILĘ → 🟧 GRAJ TERAZ (ten sam układ co TERAZ).
- Zakładka BUST ma dwie części: **💥 MOJE MODELE** (BUST-y modeli z SZUKAJ, SZUKAJ+, RAZEM) i **🅱 SZUKAJ BUST** (BUST-y modeli z aplikacji SZUKAJ BUST) — oddzielnie.

## Zakładka BANK (aplikacja MOJE) — bank +3 / +5

- **TERAZ albo BANK — nigdy oba.** Model jest albo na TERAZ / LOST (prosta progresja k1–k8, MOJE GRY aplikacji źródłowej), albo w BANK (`moje_v1_bank`). Model z listy BANK nie jest pokazywany na TERAZ / LOST (zapis w MOJE zostaje). Przełącznik przy modelu (ekran modelu z MOJE, ekran banku modelu, wyszukiwarka): **🏦 Przenieś do BANK** / **🟧 Przenieś do TERAZ** (model z wyszukiwarki → MOJE GRY aplikacji źródłowej, start = bieżący wiersz). „✕ usuń z BANK” usuwa całkiem (z BANK i z MOJE). Tryb gry TERAZ / BANK / OBA (1.18.0) wycofany.
- Na TERAZ grupy **🟥 PO BUST (LOST)** i **🏦 BANK +3** — zwijane jak pozostałe (domyślnie rozwinięte, stan zapamiętany); w środku tylko modele, które grają **na następnym wierszu** (LOST w wyglądzie jak na zakładce LOST, BANK jak na liście BANK); znaczki żółty / pomarańczowy w nagłówku. **Krótkie dotknięcie** nagłówka zwija / rozwija, **przytrzymanie** (~0,5 s) przenosi do zakładki LOST / BANK.
- Biorę po kolei wszystkie cykle modelu na całej tabeli (od Nr 1). **W** = krok, na którym model wygrał; LOST modelu = brak WIN w każdym oknie.
- **Bank +3** gra w każdym cyklu tylko pierwsze 3 zakłady modelu, **bank +5** — pierwsze 5.
- Model trafi w tych zakładach → **WIN banku na kroku = przeniesione kroki + W**, bank wraca na k1.
- Model nie trafi → bank przegrywa swoje 3 (5) kroki i **czeka** (dalszych zakładów modelu w tym cyklu nie gramy); w następnym cyklu gra dalej (+3 / +5). Przeniesienia się sumują.
- **Limit banku (1.69.0, prośba użytkownika; wcześniej bez limitu): +3 do k9, +5 do k10.** Przegrany krok limitu (+3: trzecie okno k7–k9, +5: drugie
  okno k6–k10) = **✖ LOST banku od razu** — kroków wyżej nie gramy i nie liczymy; bank czeka na koniec cyklu modelu i w następnym cyklu gra od **k1**.
  Przykłady: W7, W1 → +3: WIN k4, +5: WIN k6 · W5, W3 → +3: W6 · W4, W5, W2 → +3: W8 · W6, W7, W1 → +3: WIN k7, +5: LOST k10 (W6, W7), potem WIN k1.
- Stawki banku stałe: **8 · 8 · 16 · 32 · 64 · 128 · 256 · 512** (jak progresja modelu), k9 1024, k10 2048 (limit). Ramki zmiany stawek już nie ma. WIN zakładu = +2 × stawka; „seria” = wynik od k1 banku z przegranymi krokami.
- Szanse: z historii modelu; w bieżącym cyklu tylko cykle, w których model też przegrał już tyle zakładów (np. +5 po 3 przegranych: W4–W5 wśród cykli z W ≥ 4). „Do k…” = to okno albo następne.
- Wyników banku po kolei (kafelki W / L) nie pokazujemy — zostają okna z szansami i „Gdzie bank się zamykał” w %.
- Tabela szans: tylko okna, nie każdy krok — od obecnego okna banku: bank +3 3 okna (np. k4–6 · k7–9 · k10–12), bank +5 2 okna (np. k1–5 · k6–10); przy oknie stawki (od–do), szansa zamknięcia w tym oknie i łącznie, który to cykl modelu (ten / następny / za 2 cykle). „Gdzie bank się zamykał” = % WIN-ów banku w oknach k1–3 · k4–6 · k7–9 … (dla +5: k1–5 · k6–10 …). Przy szansie w nawiasie, jasnoniebieskim, **(od k1)** = od początku gry: % serii banku zamkniętych na krokach k1 do końca tego okna (suma okien, np. k1–6 = k1–3 + k4–6).
- **🔎 Wyszukiwarka** (na górze BANK): nazwa modelu z SZUKAJ / SZUKAJ+ / SZUKAJ LOST (np. P1037; „S+…”, „L…”, „S…” zawęża aplikację) → statystyki modelu, ostatnie cykle i bank +3 / +5. Pule wczytywane na żądanie z aplikacji (ten sam adres, `const POOLS`), więc nazwy zgadzają się z bieżącą wersją SZUKAJ.
- Lista jak na TERAZ (zwarte wiersze: model, krok i stawka banku), osobno dla **BANK +3 / BANK +5** (przełącznik, `moje_v1_bkw`). Stany wybranego banku: 🟦 **CZEKAJĄ** (okno trwa, model czeka na STEP / TRIGGER; podgrupy wg kroku banku) → 🟨 **ZA CHWILĘ** (zakład banku za 2+ wiersze) → 🟧 **GRAJ TERAZ** (zakład banku na następnym wierszu, „razem … zł”). WIN → bank od k1 → CZEKAJĄ. Okno przegrane w tym cyklu → **⏸ CZEKAJĄ NA BANK** (model gra dalej bez banku), aż model skończy cykl (WIN albo LOST) → znowu CZEKAJĄ na kolejnym oknie. Znaczki jak na TERAZ (żółty = za ile wierszy, pomarańczowy = ile na następnym) przy BANK, T50 / T60 i +3 / +5. Dotknięcie wiersza → ekran banku modelu.
- Model po LOST-cie (ostatni zakończony cykl to LOST, od niego bez WIN — `sinceB === 0`) ma w BANK **biało-czerwoną ramkę** jak na LOST (wiersz listy i ekran banku modelu) oraz dopisek „po LOST (Nr …)”.

## Praca bez internetu (od 1.30.2)
- Prośba użytkownika: MOJE działa offline. `moje-sw.js` (generowany przez build.py): każde pobranie z tego samego adresu — strona MOJE
  i pule modeli z SZUKAJ / SZUKAJ+ / SZUKAJ LOST — najpierw z sieci (zawsze najnowsza wersja), kopia w pamięci `moje-offline-v1`;
  bez sieci — kopia. Wystarczy raz otworzyć MOJE z internetem. Kody i tak są w pamięci telefonu, więc wpisywanie offline działa.
- Po starcie zielony komunikat na 3,5 s: „✓ Pobrane — działa też bez internetu”, a bez sieci „📴 Bez internetu — działa z pamięci telefonu”.

## Ekran modelu: 📊 Statystyki ⇄ 📓 Zeszyt (1.31.0)
- Pod „Jak gra ten model” dwa przyciski: Statystyki (statystyki + ostatnie 20 wierszy) albo Zeszyt — bieżąca gra na kartach ZESZYTU (ramka `/zeszyt/…?znacz=`), z nazwami meczów. Jak w S+50 / S+60.
- Tylko modele z SZUKAJ / SZUKAJ+ / LOST (nie karty RAZEM). W trybie zeszytu bez odświeżania co 30 s (ramka by się przeładowywała).
- Modele RAZEM (R50 / R60) też mają przełącznik (1.32.0): łańcuch zakładu z RAZEM (`UT.znacz(mi)` w ramce tabeli) → ZESZYT `?znacz=`.

## ☁ Kopia w GitHub — dla Claude i drugiego urządzenia (1.33.0)
- Prośba użytkownika: Claude ma widzieć dopisywane kody i modele z telefonu bez ręcznych eksportów. KODY → „☁ Kopia w GitHub”:
  repo (domyślnie `px5060/kody`, **prywatne**) + klucz *fine-grained* tylko do tego repo (Contents: Read and write). Klucz tylko w telefonie
  (`moje_v1_gh`), nigdy nie jest wysyłany.
- Plik `stan.json`: `t50` / `t60` = `{n, kody}` (pełny ciąg od Nr 1, 3 cyfry na kod), `modele` (lista MOJE: tabela, app, cel, nazwa, id, model `m`,
  krok, faza, Nr zakładu, bank, lost), `storage` = kopia pamięci px5060.github.io (MOJE GRY, BANK, ZAKŁADY, RAZEM, ZESZYT…) bez klucza GitHub
  i bez ustawień ekranu; od 1.33.1 też bez `oc_v1/…` (zapamiętane oceny GRAĆ / OBSERWUJ w SZUKAJ — appka je przelicza; ok. 1/4
  pliku mniej danych przy każdej wysyłce). Wysyłka sama: po zmianach (15 s po ostatniej, przy każdym `reload`) i przy otwarciu, tylko gdy stan się zmienił (skrót).
  Przy wyjściu z MOJE (`visibilitychange` → ukryta, `pagehide`) czekająca wysyłka idzie od razu.
- **Poprawki kodów** (prośba użytkownika: poprawiony kod ma trafić do repo): cofnięty i wpisany na nowo kod (MOJE ↶, RAZEM ⟲), zmiana kodu
  w ZESZYCIE (dopisany kod — wspólna lista; kod z bazy — `zeszyt_v1_poprawki_<t>`) zmieniają stan → wysyłka jak wyżej. Każde urządzenie pamięta
  **bazę** (`moje_v1_gh.base`: n, skrót ciągu, ostatnie 600 kodów, poprawki ZESZYTU — to, co ostatnio wysłało albo wczytało) i względem niej
  opisuje zmiany: `stan.json → zmiany` (ta wysyłka), dziennik `moje_v1_kodzm` (ostatnie 100, jedzie w `storage`), opis zapisu w GitHub
  („poprawka T50 Nr …: 001→010”) i dymek „☁ Poprawka kodu wysłana”. KODY pokazują 3 ostatnie poprawki.
- Konflikt (plik w GitHub zapisało inne urządzenie, 409/422): nadpisuję tylko, gdy ostatni zapis jest z tego urządzenia (`urzadzenie.id`,
  `moje_v1_ghid` — nie jedzie w `storage`) albo kody w GitHub = baza (zmiany są tylko tutaj). Inaczej, gdy w GitHub są kody, których tu nie
  ma (więcej kodów, inny kod w tym samym Nr, inne poprawki ZESZYTU) — auto: nie nadpisuje (błąd w KODY), ręcznie: pyta z listą różnic.
  Urządzenie ze starszymi kodami nie skasuje więc poprawki z telefonu. „⬇ Przywróć z GitHub” wczytuje stan na tym urządzeniu (np. komputer),
  ustawia bazę i sha, a przed podmianą pokazuje, co zniknie (więcej kodów albo inne kody tutaj). „✕ Usuń klucz” zatrzymuje wysyłkę.
- Claude czyta `stan.json` w projekcie `all50/analiza` (narzędzia przyjmują `--stan`).

## ☁ Kilka urządzeń — łączenie zmian (1.35.0)
- Prośba użytkownika: telefon, tablet i komputer mają mieć te same modele (MOJE, ZESZYT…) i kody — dodane gdziekolwiek trafiają na resztę.
  Na każdym urządzeniu MOJE z tym samym repo i kluczem; nic nie trzeba instalować (appki z px5060.github.io w przeglądarce).
- Synchronizacja (`ghSend`): najpierw mały zapytanie o ostatni commit `stan.json` (`/commits?path=…&per_page=1`); ten sam co po ostatniej
  synchronizacji → bez pobierania. Inny (zapisało inne urządzenie, albo pierwsza synchronizacja tutaj) → pobierz i połącz trójstronnie:
  baza `moje_v1_ghbase` (storage po ostatniej synchronizacji, nie jedzie w stan.json) / tutaj / GitHub. Listy (tablice obiektów: MOJE GRY,
  BANK, ZAKŁADY, ZESZYT, rodziny, RAZEM…) element po elemencie — dodane tu i tam zostają, usunięte po jednej stronie znikają; obiekty
  (decyzje 📥, poprawki ZESZYTU) klucz po kluczu; kody: dłuższy ciąg, gdy drugi jest jego początkiem, poprawka po jednej stronie wygrywa,
  różne kody po obu stronach = konflikt (auto nie wysyła, ręcznie pyta — jak dotąd); inne wartości: zmiana z jednej strony wygrywa.
  Potem wysyłka połączonego stanu z sha z GitHub; 409 (ktoś zapisał w międzyczasie) → raz od nowa. Dymek „☁ Z Android: T50 +2 kodów …”.
- Kiedy: po zmianach (15 s), przy otwarciu i powrocie do MOJE (2–3 s), co 3 min, gdy MOJE jest na ekranie. Nowe urządzenie: repo + klucz →
  „Zapisz i wyślij” pobiera wszystko (baza pusta = suma list). „Przywróć” zostaje jako ręczne zastąpienie bez łączenia.

## 📅 TYDZIEŃ: modele usunięte przez Claude — podświetlone (1.82.1)
- Prośba użytkownika: Claude usuwa na prośbę modele, które zrobiły swoje (np. 🟣 fioletowe po WIN, 🔴 czerwone po pierwszym WIN od LOST-u):
  zmienia listy w `stan.json` (jak drugie urządzenie — telefon łączy to przy synchronizacji) i dopisuje do dziennika modeli (`moje_v1_dz`) wpis
  usunięcia z polem **`cl`** (opis, np. „🟣 model fioletowy — usunięty przez Claude po WIN k2 Nr 15 758”); telefon nie dopisuje wtedy własnego wpisu.
- W 📅 TYDZIEŃ (🗑 USUNIĘTE, 👻 USUNIĘTE WCZEŚNIEJ) taki model jest **podświetlony** (🟣 ramka i tło fioletowe, 🔴 czerwone) z opisem; nad listą
  „usunięte przez Claude: N”.
- 1.82.2 (zgłoszenie użytkownika: w T60 nie było widać podświetlenia — grupa ✔ WIN zwinięta): sekcja 🗑 / 👻 i podgrupy (✔ WIN, ⏳ w grze …)
  z takimi modelami są **domyślnie rozwinięte** (dopóki ich nie zwiniesz) i mają na nagłówku znaczek **🟣 N** / **🔴 N**.

## 🔴 OCENY: modele czerwone (1.82.0)
- Prośba użytkownika: wyszukiwanie „modele czerwone” (jak 🟣 fioletowe) = modele z pul SZUKAJ / S+ / LOST **po LOST-cie** (od LOST-u bez WIN), teraz
  na k1–k3 (jak fioletowe), z najwyższą wygraną od obecnego kroku do k5 w historii (T50 x1x, T60 xx1); liczy `all50/analiza/narzedzia/czerwone.py`.
- Ocena z polem `czerwony` (opis wyboru) → w OCENY **na czerwono**: linijka (ramka, tło, 🔴 przed nazwą) i karta (ramka, 🔴, opis). Fioletowy
  ma pierwszeństwo, gdy ocena ma oba pola. Kafelki MOJE: model po LOST-cie ma czerwoną ramkę i tło (1.81.9), więc czerwony model po dodaniu też jest na czerwono.
- 1.82.3 (prośba użytkownika): czerwony model ma w MOJE **🔴 przed nazwą** — karty i wiersze (TERAZ, LOST, BANK), tabela 📊 MOJE MODELE (`mtCz`),
  📅 TYDZIEŃ, statystyki modelu i zakłady (`czO` / `czN`: ocena z polem `czerwony`, bez `fiolet`; klucz jak 🟣 — pula, tabela, cel, P). Tak odróżnia się go
  od zwykłego modelu po LOST-cie (czerwoną ramkę i tło mają wszystkie po LOST-cie, 1.81.9). Modele RAZEM i ZESZYTU — bez 🔴 (czerwone liczone tylko z pul S / S+ / LOST).
- 1.82.3, druga prośba: **czerwone tło tylko model czerwony** (🔴, póki jest po LOST-cie — `poL`), **reszta modeli po LOST-cie — sama czerwona obwódka**
  (`.plo` bez tła, `.plo.czb` z tłem). 🔴 też tylko póki model jest po LOST-cie (po WIN znika razem z tłem; ocena w OCENACH zostaje). Legenda tabeli i POMOC.
- 1.82.4 (prośba użytkownika, ostatecznie): **model czerwony — samo czerwone tło** (z obwódką), wszędzie, także w zakładce LOST; **bez 🔴 przed nazwą**.
  **Pozostałe modele po LOST-cie — bez tła i bez czerwonej obwódki**: oznaczenia LOST jak dotąd (biało-czerwona ramka w LOST / PO LOST, czerwony pasek w tabeli,
  „LOST Nr …”). `plo` = `poL(it) && czO(it)` → ` plo czb`; `czN` / `mtCz` usunięte.
- 1.82.5 (prośba użytkownika — „uporządkuj LOST-y”): **jedno oznaczenie w całym MOJE** — każdy model po LOST-cie (`poL`) ma **cienki czerwony pasek po lewej**
  (karty `.mc` / wiersze `.rw`: lewa krawędź `#c0392b`; tabele 📊 na TERAZ, w LOST, TYDZIEŃ: `td.m.plo` inset 4px), model czerwony — **do tego czerwone tło** (`.plo.czb`).
  Żadnych czerwonych obwódek (dawne `box-shadow 0 0 0 2px`). Model po LOST-cie i czerwony różnią się tylko tłem. W zakładce LOST karty mają nadal
  biało-czerwoną ramkę (`.abust`, wszystkie tak samo). `plo` = `poL(it) ? (czO(it) ? ' plo czb' : ' plo') : ''`.
- 1.82.6 (prośba użytkownika — „ustandaryzuj”: modele SZUKAJ LOST z czerwoną nazwą i wygraną do k5 też mają mieć tło): **czerwone tło liczy MOJE na żywo**,
  jedna reguła dla każdego modelu po LOST-cie: w całej historii ≥ 100 cykli (`CZMIN`) i WIN k1–k5 w ≥ 90% cykli (`CZPR`) — `czK5(it)` z `it.r.wk` / `it.r.nbu`.
  Dawniej tło = ocena 🔴 (czerwone.py: 3 najlepsze na tabelę, ≤ 2 LOST-y) — SZUKAJ LOST (kilka LOST-ów) nigdy go nie dostawały. Ocena 🔴 w OCENACH zostaje
  (wskazanie Claude), ale tła już nie steruje. Fioletowy 🟣 wygrywa; RAZEM i ZESZYT (bez historii kroków w MOJE) — bez tła.
  Kolor nazwy bez zmian: czerwona — SZUKAJ LOST (pula modeli z LOST-em k8), niebieska — BANK, biała — reszta.

## 🔍 OCENY: znaczek sposobu gry przy ocenie — TERAZ / LOST / BANK i przewaga banku (1.78.0)
- Prośba użytkownika: przy każdej ocenie modelu z SZUKAJ (nie ZESZYTU) oznaczenie, czy grać go na TERAZ, w BANK (+3 / +5), i czy bank ma przewagę.
- **Przy karcie modelu** (TERAZ / LOST / BANK, `clTag`): „🔍 GRAĆ · 🟧” (TERAZ), „· 🟥” (LOST — po LOST-cie), „· 🏦+3 / 🏦+5” (BANK);
  **⇄** = model stoi gdzie indziej niż sugestia (w BANK, a sugestia TERAZ — albo odwrotnie). Szczegóły w podpowiedzi (title).
- **W linijce listy OCEN** (`graWi`): ten sam znaczek po werdykcie. **Na karcie oceny** (też na ekranie statystyk z OCEN): pasek
  „🟧 TERAZ · bez przewagi banku (+3 −1,1 pp · +5 −1,6 pp)” albo „🏦 BANK +3 · przewaga banku +2,4 pp”, „⇄ przenieś” przy Twoim modelu w innym miejscu.
- Przewaga banku = WIN do k8 w seriach banku (WIN-y i LOST-y banku, limit +3 k9 / +5 k10) − WIN do k8 w cyklach prostej progresji, na całej
  historii; ≥ 30 serii, inaczej „za mało serii” (`bankPP`, tak samo `ocena.py` → pole `gra.pp`; ocena z `gra.pp` — jej liczby, starsza — liczone w MOJE).
  Sugestia (TERAZ / LOST / BANK) — z oceny Claude (`gra.zalecana`): BANK tylko przy przewadze ≥ 2 pp, skali banku ≥ 7 i kroku banku ≤ k5.

## 🔍 OCENY — propozycje i oceny od Claude (1.36.0, zastępuje 📥 Od Claude z 1.34.0)
- Prośba użytkownika: Claude ocenia modele bardziej zaawansowanie i każda ocena trafia do MOJE z decyzją użytkownika. Dwa rodzaje:
  - **propozycja Claude** (`rodzaj: propozycja`): Claude wybiera modele z pul SZUKAJ / S+ / LOST i z ZESZYTU wg kryteriów, każdy kandydat
    przechodzi pełną ocenę, do telefonu idą najlepsi → **＋ Dodaj do MOJE / ZESZYTU** (zapis jak „Gram — dodaj do MOJE” / „Przenieś do
    zeszytu”, `inDodajP`) albo **Usuń analizę**;
  - **ocena Twojego modelu** (`rodzaj: moj`): użytkownik sam dodał model do MOJE / ZESZYTU i poprosił o ocenę → **Zostaw w MOJE** albo
    **Usuń z MOJE** (z listy MOJE GRY appki i z BANK albo z ZESZYTU, po potwierdzeniu, `ocUsun`).
- Plik `oceny.json` w tym samym repo (pisze `all50/analiza/narzedzia/ocena.py`); MOJE pobiera go przy otwarciu (co najmniej 2 min przerwy)
  i przyciskiem „🔍 Sprawdź propozycje i oceny od Claude” w KODY. Ocena: `{id, rodzaj, nazwa, gdzie, tabela, …model…, data, kody_do, krok,
  stawka, zaklad, werdykt (GRAĆ / OBSERWUJ / NIE GRAĆ), krotko, sekcje: [{tytul, wiersze}], liczby}`; zła ocena → komunikat i „Usuń analizę”.
- Zakładka **OCENY**: „📥 Propozycje Claude”, „🔍 Oceny Twoich modeli”, na dole „Załatwione”. Karta: werdykt (kolor), kiedy i na jakich kodach,
  krok „teraz” liczony przez MOJE (SZUKAJ), jedna linia, „Cała ocena” (stan, historia do k8 / limitu i w 3 krokach, uczciwa szansa,
  symulacja, nakładanie, czym się kierował), decyzja. TERAZ: pasek „📥 Od Claude: … czeka na decyzję — OCENY ›”; na przycisku OCENY liczba
  czekających.
- Decyzje `moje_v1_ocdec` `{id|data: {d: 'dodane' | 'usunieta' | 'zostaw' | 'usuniety', t}}` jadą w stan.json (łączone między urządzeniami,
  Claude je widzi); pobrany plik (`moje_v1_ghoc`) nie jedzie. Nowa ocena tego samego modelu (inna data) znowu czeka na decyzję. Nic nie
  dodaje się ani nie usuwa samo; zakładów Claude nie ustawia. Dolny pasek: 7 przycisków, szerokość wg napisu (12 px) — mieści się na 360 px.

## 🔍 OCENY: dotknięcie karty → statystyki jak w BANK (1.39.0)
- Prośba użytkownika: dotknięcie modelu w OCENACH otwiera jego statystyki tak jak w BANK (z rozpisaniem procentowym banku +3 / +5), jakby
  model był w BANK; „🔍 Cała ocena Claude” (rozwijane na karcie) pokazuje pełną ocenę Claude.
- Widok `ocm` (`ocModel`): model z oceny (`inOpis` → `mkItem`, `classify`, `bankOf` +3 / +5) → nagłówek z werdyktem, sugestią i „Cała ocena”,
  dalej `bqDet` (bez przycisków Przenieś — decyzja na karcie oceny) i `rows20(it, 1)` jak `bankModel`. „← wróć do OCEN”.
- Dotyka się karty modelu z SZUKAJ (ZESZYT — bez zmian); przyciski i „Cała ocena” na karcie nie otwierają statystyk.

## 🔍 OCENY: sposób gry — prosta progresja czy BANK (1.38.0)
- Prośba użytkownika: po ocenie modelu sugestia, czy lepiej grać go bankiem, czy prostą progresją, i wybór, gdzie zapisać: MOJE (TERAZ),
  LOST (tylko model po LOST — od LOST-u bez WIN) albo BANK.
- ocena.py (modele SZUKAJ / S+ / LOST) liczy sekcję „Sposób gry” jak MOJE: prosta progresja (krok, do k8, skala 9 pkt) i BANK +3 / +5
  (`bankOf`: krok banku teraz z przeniesionymi krokami, okno, szansa w oknie i w 2 oknach, ile serii wygranych w 1. oknie, najdłuższa seria,
  serie > k9 / k10, skala 9 pkt banku). Sugestia BANK +w **tylko przy lepszych szansach banku jako modelu** (prośba użytkownika): w całej historii
  seria banku kończy się WIN do k8 częściej niż cykl prostej progresji o ≥ 2 pp (≥ 30 serii), skala banku ≥ 7 i nie niższa niż prostej, krok banku
  teraz ≤ k5; inaczej prosta progresja (TERAZ, a model po LOST — LOST). Zwykle bank przekracza k8 częściej (i gra dalej: 1024, 2048 zł). W ocenie pole `gra: {zalecana: TERAZ | LOST | BANK, bank: 3 | 5, po_lost, tx}`.
- Karta OCENY: ramka „▶ Sugestia: …” (i gdzie model jest teraz). Propozycja: **＋ Do MOJE (TERAZ)** albo **＋ Do LOST** (model po LOST —
  liczone w telefonie, `r.sinceB === 0`; trafia do MOJE GRY i sam jest w zakładce LOST) i **＋ Do BANK** (`moje_v1_bank`; którym bankiem
  prowadzić listę — przełącznik +3 / +5 w BANK); sugestia podświetlona. Twój model (1.38.1, prośba użytkownika — jak przy propozycji):
  na TERAZ / LOST — **✓ Zostaw w MOJE (TERAZ)** (albo w LOST) i **🏦 Do BANK**; w BANK — **🟧 Do MOJE (TERAZ)** (albo LOST) i **✓ Zostaw w BANK**;
  podświetlona ta zgodna z sugestią; obok ✕ Usuń z MOJE. Przeniesienie — `moveTo`. Decyzje: `dodane_bank`, `do_banku`, `do_teraz`.
- ZESZYT bez zmian (bank jest tylko dla modeli SZUKAJ). Stara ocena bez `gra` — jak dotąd (jeden przycisk „＋ Dodaj do MOJE”).

## 🔍 OCENY bez powielania (1.37.0) — prośba użytkownika: „żeby nam się te oceny nie powielały”
- **Jedna ocena na model**: stałe id (`app|tabela|cel|P{nr}`, ZESZYT `Z|t50|…` / `Z|t60|…` jak `zid` w ocena.py); ocena.py `nowe` ocenia tylko
  modele z telefonu bez oceny, ponowna ocena tylko na prośbę.
- **Decyzje tylko w MOJE → OCENY.** ZESZYT (1.26.0) pokazuje przy modelu werdykt i „Całą ocenę” tylko do odczytu (czyta `moje_v1_ghoc`).
- **Zamykanie samo** (`ocStan`, bez zapisu w `moje_v1_ocdec`): ocena Twojego modelu, którego już nie ma w MOJE GRY / BANK / ZESZYCIE
  (usunięty poza OCENAMI) → Załatwione „nie ma go już”; propozycja, której model dodano samodzielnie → Załatwione „＋ dodany — poza OCENAMI”.
  Model wraca → ocena znowu czeka. Liczy się bez symulacji (porównanie modelu), pamięć `_ocC` czyszczona przy reload / zmianie ocen / decyzji.
- **Znaczek 🔍 GRAĆ / OBSERWUJ / NIE GRAĆ** przy karcie modelu (TERAZ / ZAKŁADY / LOST, BANK, lista BANK) — najnowsza ocena tego modelu (`clTag`).
- „＋ Dodaj do ZESZYTU” zaznacza nowy model na karcie i otwiera listę „Modele” (jak „Przenieś do zeszytu”); „Usuń z MOJE” (ZESZYT) usuwa go też
  z zaznaczonych.
- Sprzątanie `oceny.json` na starcie sesji: `ocena.py wyczysc` (decyzje starsze niż 14 dni i oceny Twoich modeli, których nie ma już w telefonie).

## OCENY: pełne statystyki modelu (1.40.0)
- Dotknięcie karty oceny otwiera ten sam ekran co model w TERAZ / LOST (`modelPelne(it, true)`): Teraz (faza), Jak gra, 📊 Statystyki / 📓 Zeszyt, statystyki całej tabeli (ocena pkt, WIN na kroku, ostatnie cykle — kwadraciki, LOST-y), BANK +3 / +5 z szansami, ostatnie 20 wierszy, linki do SZUKAJ. Bez zapisu zakładu, przenoszenia, historii zakładów i usuwania — przenosi się na karcie oceny. Na górze ocena Claude.

## OCENY: modele ZESZYTU też otwierają statystyki (1.41.0)
- Karta oceny modelu ZESZYTU (T50 / T60) → ekran z oceną Claude i ramką SZUKAJ W ZESZYCIE `?m=<kod>` (pełne statystyki: kwadraciki, LOST-y, podgląd zeszytu) + „🔎 Otwórz w SZUKAJ W ZESZYCIE”. MOJE nie liczy ZESZYTU.

## Karty RAZEM w MOJE: krok i cel (1.41.1)
- Krok z tekstu GRA także w zapisie „krok 4” (TRÓJKA), nie tylko „K4” / „krok gry 4” — wcześniej TRÓJKA pokazywała k1 przy „krok 4 · 64 zł”.
- Cel (x1x / xx1 / 1xx): z tekstu GRA, reguły albo nazwy tabeli RAZEM (np. „TRÓJKA xx1 V1.3”) — wcześniej zawsze x1x (też przy rozliczaniu zakładów).

## Karty RAZEM w MOJE: krok, gdy karta go nie pisze (1.47.1)
- Zgłoszenie użytkownika: 200 M4 po przegranym k5 (Nr 15 519) — w MOJE „cykl trwa: teraz k1 (8 zł)” i formularz k1 · 8 zł, a RAZEM liczy k6 · 128 zł.
  Przyczyna: karta RAZEM, gdy model czeka na STEP / T1 / TRIGGER, nie pisze kroku („T1 jeśli wpadnie 001 → potem T2 x0x”), a MOJE wtedy brało k1.
  To samo w T60 TOP5 / TOP7 (np. TOP7 M2 po przegranym k6 → k7).
- Teraz (`rzLast`): karta bez kroku → krok z tabeli modelu w RAZEM (`UT.A.cell`, wiersze gry wstecz): ostatni przegrany kN → k(N+1), stawka tą samą
  progresją co postawiona (TRÓJKA 8 · 16 · 32…, reszta 8 · 8 · 16…); WIN / BUST / LOST albo przegrany k8 → k1. Sprawdzone na wszystkich modelach
  RAZEM T50 (1T / 200 / 2T — z krokiem silnika) i T60 TOP5 / TOP7 (`live.nextK`): 0 różnic.

## Karty RAZEM: krok wprost z tabeli — PIKOFF, MIX3, 2-SLOT (1.58.0)
- Prośba użytkownika: PIKOFF, MIX3 i 2-SLOT mają dawać krok jak 1T / TOP / BUST. Tabele RAZEM (T60 RAZEM 2.20.0: PIKOFF 1.2.7, MIX3 1.1.1;
  T50 RAZEM 1.24.0: 2-SLOT) podają na karcie modelu pola **`krok` / `stawka` / `okno`**, a w statystykach wiersz „Stan teraz”
  (okno w grze · krok gry n/8 · stawka albo „bez okna — następne okno od k1”). Okno w grze: PIKOFF krok_gry + 1, MIX3 armed n / wait n+1,
  2-SLOT K bazy + pozycja slotu (jak prognoza tabeli); bez okna → k1 (każde okno od k1).
- MOJE (`rzItems`): pole `krok` na karcie ma pierwszeństwo przed napisami i `rzLast`. Tabela bez pola — jak dotąd (napis, TRÓJKA baza, wiersze GRA).
  Przy okazji: „krok n/offset” na karcie 2-SLOT przed START to odliczanie WIN-ów — z polem `krok` MOJE już go nie myli z krokiem gry.
- Sprawdzone: 65 modeli RAZEM w MOJE (stan z telefonu) — 53 z krokiem w RAZEM zgodne (TOP5 / TOP7 osobno przez `live.nextK`, 12 zgodnych);
  okna PIKOFF / 2-SLOT w grze na cofniętych kodach — pole `krok` = napis „krok n/8” na karcie (3 z 3).

## Karty RAZEM: krok z każdej linijki karty, TRÓJKA — krok bazy i jej stawki (1.57.1)
- Zgłoszenie użytkownika: R60 · TRÓJKA **COMBO +8&+9** — postawiony k6 (256 zł) na Nr 13 217 przegrany, a MOJE „teraz k1 (8 zł)”; RAZEM: „gra w toku ·
  zakład dopiero po SPRAWDŹ (krok 7)”, „Baza teraz: cykl otwarty K=7”. MOJE czytało krok tylko z wybranej linijki („★ START za 1 cykl”, bez kroku),
  a `rzLast` szukał wierszy GRA modelu (ostatni: WIN K2 na Nr 13 153) → k1.
- Teraz: krok z pierwszej linijki karty, która go podaje (najpierw wybrana, potem wg priorytetu p); TRÓJKA bez kroku na karcie → „Baza teraz … K=N”
  ze statystyk tabeli (`A.stats`, ok. 0,1 s — tylko wtedy, raz na kod), bo TRÓJKA gra krokiem bazy. Stawka bez „zł” w tekście — progresją tabeli
  (`rzProg`: TRÓJKA 8 · 16 · 32 … 1024, reszta 8 · 8 · 16 … 512) — wcześniej TRÓJKA k7 dostawała 256 zł zamiast 512.
- „off +7 · K8” na karcie (TRÓJKA T50, model bez otwartego okna) to **limit**, nie krok — pomijany (wcześniej TRÓJKA T50 T2 pokazywała k8 · 1024 zł przy bazie K=2).
- Sprawdzone na wszystkich 65 modelach RAZEM (T50 31, T60 34 — w teście wszystkie dodane do MOJE GRY) z krokiem RAZEM: 1T / 200 / 2T (Stan teraz, 19),
  TRÓJKA T50 i T60 (Baza teraz, 5), BUST (Stan teraz, 3), TOP5 / TOP7 (`live.nextK`, 12) — 39 zgodnych, 0 różnic. MIX3 / 2-SLOT / PIKOFF nie podają
  kroku do porównania („Baza teraz … K=” to licznik bazy / slotów): w otwartym oknie krok z karty („krok gry 3/8 · 16 zł”), poza oknem k1 (każde okno od k1).

## Modele RAZEM w MOJE: wszystkie gry, słupki i kwadraciki (1.42.0)
- Ekran modelu RAZEM (R50 / R60) w MOJE, pod „Statystyki modelu (RAZEM …)”: ramka **Wszystkie gry modelu** — cykle / WIN / LOST,
  słupki „na którym kroku przychodził WIN” (k1–k8 i LOST), ostatnie 24 cykle jako kwadraciki (dotknij — powiększ; jeszcze raz — co było po takim wyniku)
  i wiersze ostatnich LOST — tak samo jak przy modelach SZUKAJ / LOST.
- Cykle bierzemy z tabeli RAZEM (to samo, co liczy ocenę: `window.top.__relG = [{K, er}]`, K = krok WIN, 9 = LOST). Liczenie modeli w RAZEM bez zmian.

## ZAKŁADY: „Pozostałe zakłady” i statystyki modelu po dotknięciu (1.44.0)
- Lista **📋 POZOSTAŁE ZAKŁADY** (dawniej „Wszystkie zakłady”) pokazuje tylko zakłady modeli, których nie ma w innych sekcjach / zakładkach
  (model usunięty z MOJE). Modele z MOJE są wyżej (GRAJ TERAZ, ZA CHWILĘ, CZEKAJĄ, ZAKOŃCZONE), zakłady banku — w BANK.
- Pod zakładem: **teraz: 🟧 do grania TERAZ / 🟨 do grania ZA CHWILĘ / 🟦 czeka (kN)** — etap modelu teraz; dalej „▶ do …” przywraca model.
- Dotknięcie zakładu → pełne statystyki modelu (jak w TERAZ: słupki kroków, kwadraciki, bank, zeszyt) — widok `zakm`, bez zapisu zakładu.
  Model RAZEM usunięty z MOJE — statystyki w RAZEM (MOJE nie ma jego karty).

## ZAKŁADY → 📓 ZESZYT: zakłady z ZESZYTU monitorowane w MOJE (1.45.0)
- Prośba użytkownika: zakłady postawione w ZESZYCIE 50 / 60 „giną po postawieniu” — MOJE ma je pilnować jak zakłady SZUKAJ / RAZEM:
  oznaczone jako zakłady zeszytu, rozliczane, z kolejnym krokiem (wyższa kwota) i informacją, kiedy jest do grania.
- Źródło: listy ZESZYTU `zeszyt_v1_zaklady` (T50) / `zeszyt_v1_zaklady60` (T60) — `{mid, nazwa, m, nr, krok, zl, t}`. MOJE czyta i dopisuje
  (ten sam zapis co „💰 Zapisz zakład” w ZESZYCIE), więc zakład zapisany w MOJE widać w ZESZYCIE → 💰 Zakłady i odwrotnie.
- Stan modelu liczy **silnik ZESZYTU** (`/zeszyt/silnik.js`, `/zeszyt/silnik60.js`, wczytany `fetch` + `new Function` w osobnym zakresie — te same
  pliki co w appce ZESZYT; bez internetu z kopii MOJE) na kodach z poprawkami ZESZYTU (`zeszyt_v1_poprawki_<t>`). Wynik zakładu jak w ZESZYCIE
  (T50: + w kolumnie gry, T60: `trafia`). Sprawdzone 1:1 z zakładką 💰 Zakłady ZESZYTU (wynik, „Dalej”, Nr i krok kolejnego zakładu).
- Podzakładka **📓 ZESZYT** (obok RAZEM / SZUKAJ / SZUKAJ LOST / RODZINY), znaczek **Z50 / Z60**. Model = ostatni zakład modelu (`mid`):
  - postawiony, czeka na wynik → 🟧 GRAJ TERAZ (Nr = następny wiersz) / 🟨 ZA CHWILĘ (za 2–3) / 🟦 CZEKAJĄ (później), „✓”;
  - przegrany, gra modelu trwa (krok ≤ limit) → ta sama droga z **kolejnym krokiem**: Nr, miejsce na karcie (karta · L/P · w. / strona · w.),
    kwota = ostatnia kwota × 2 na krok (jak progresja, jak „Dalej” w ZESZYCIE), **💰** → formularz (Nr, krok, zł; zmiana kroku przelicza kwotę);
  - seria zamknięta → **✅ ZAKOŃCZONE**: ✔ WIN na zakładzie, WIN modelu bez zakładu (krok, Nr), ✖ LOST (k limitu przegrany), „model nie grał”;
    pod spodem **„teraz:”** — 🟧 do grania TERAZ / 🟨🟦 do grania za N w. (nowa gra, 💰 z kwotą od Twojej ostatniej) / czeka na pustą trójkę
    (stronę) / po LOST (kroki za limitem). 🗑 chowa wpis (`moje_v1_zzukr`: `uid@czas ostatniego zakładu`) — kolejny zakład modelu go przywraca.
  - **📋 WSZYSTKIE ZAKŁADY ZESZYTU**: każdy zakład, wynik, gdzie jest model, „model nie grał w tym wierszu” / „w ZESZYCIE to krok N”, ✕ usuń (↶ Przywróć).
  - Suma na górze: wynik łącznie, postawione (rozliczone), dziś — tylko zakłady ZESZYTU tej tabeli.
- Monitorowanie poza podzakładką: modele ZESZYTU z serią w toku są w znaczkach (T50 / T60 w ZAKŁADACH i na TERAZ, dolny ZAKŁADY, przycisk
  📓 ZESZYT), na TERAZ w pasku **💰 ZAKŁADY** (na następnym wierszu i za 2–3), a po wpisaniu kodu okienko pokazuje wynik zakładów ZESZYTU na tym
  wierszu i „▼ 📓 Z50 … GRAJ Nr …” dla tych, które grają na następnym — z wibracją.
- ZESZYT (1.32.0) ma odnośnik „MOJE pilnuje kolejnego kroku ›” → `/moje/?zak=t50|t60` (MOJE otwiera ZAKŁADY → 📓 ZESZYT tej tabeli).
- Silnik ZESZYTU nie wczytany (pierwsze otwarcie bez internetu) → wynik zakładów jest, kolejny krok — komunikat; ZESZYT nie może zmieniać nazw
  `buildBook`, `liczModel`, `modDef`, `STAWKI`, `partsOf` ani budowy wyniku `liczModel` (`gry`, `teraz`, `otw`, `pol` / `rs`) bez zmiany w MOJE.


## Historia zakładów: cykl każdego zakładu (1.46.0)
- W „💰 Historia zakładów na tym modelu” pod wynikiem zakładu jest okienko jego cyklu modelu:
  **cykl zakończony: ✔ WIN kN** (zielone) / **✖ LOST k8** (czerwone) · Nr zamknięcia, albo **cykl trwa: teraz kN** (pomarańczowe).
- „nie postawione N kroków (kA–kB)”: kroki tego cyklu ponad najwyższy krok, który postawiłem w tym cyklu (do WIN / LOST albo do bieżącego kroku).
- „model był tu na kN”, gdy zapisany krok jest inny niż krok modelu w tym wierszu (SZUKAJ / S+ / LOST). RAZEM: cykle z tabeli RAZEM (`__relG`), krok bieżący z karty.
- Zakłady banku (+3 / +5) bez tego okienka (bank ma swoje cykle w BANK).
- Ramka „Jak gra ten model” (modele MOJE / RAZEM / LOST / OCENY) jest zwijana; domyślnie zwinięta, stan zapamiętany (`data-fold="jak"`).

## Historia zakładów: postawione i nie postawione kroki cyklu (1.47.0)
- W okienku cyklu: **postawione: k1, k4, k7** (moje zakłady w tym cyklu) · **nie postawione N kroków: k2, k3, k5, k6** —
  kroki cyklu od k1 do kroku WIN / LOST (zakończony) albo do kroku przed bieżącym (cykl trwa), na których nie było mojego zakładu.

## 📓 Model ZESZYTU: statystyki i historia zakładów (1.48.0)
- Prośba użytkownika: dotknięcie modelu ZESZYTU w MOJE (karta w ZAKŁADY → 📓 ZESZYT, w pasku 💰 ZAKŁADY na TERAZ, wiersz w „Wszystkie zakłady
  ZESZYTU”) otwiera ekran modelu (`zzm`), jak przy modelach SZUKAJ / RAZEM:
  - nagłówek: Z50 / Z60, nazwa, opis (cel, wiersze, start, limit), **Teraz** (kolejny krok, kwota, Nr, miejsce na karcie albo etap po zamkniętej
    serii), formularz zakładu (zapis do ZESZYTU), odnośnik do ZESZYTU;
  - **💰 Historia zakładów na tym modelu** (jak 1.47.0): postawione, wynik, WIN, przegrane; przy każdym zakładzie wynik, miejsce na karcie i ramka
    gry modelu — „cykl zakończony: ✔ WIN kN / ✖ LOST k(limit) · Nr …” albo „cykl trwa: teraz kN (kwota)”, „postawione / nie postawione” kroki
    tej gry, „w ZESZYCIE to kN”, gdy krok zakładu inny, „model nie grał w tym wierszu”; ✕ usuwa zakład;
  - **📊 Statystyki** z silnika ZESZYTU: gry, WIN, LOST, bilans (stawki 8 · 8 · 16 …, kurs 3), najdłuższa gra, słupki „WIN na kroku k1…k(limit) + LOST”,
    ostatnie 24 gry (kwadraciki; LOST w `cyPanel` ma kod 99, bo ZESZYT ma W9, W10…), LOST w wierszach; pod spodem pełne statystyki z SZUKAJ W ZESZYCIE
    (ramka `?m=`) — zgodne z naszymi liczbami;
  - **📓 Zeszyt — ten model**: ramka ZESZYTU `?podglad=<kod>` (wiersze modelu i gra na kartach, z nazwami meczów).
- Poprawka liczenia: gra w toku obejmuje też wiersze bieżącej połowy karty (`teraz.rs`) — wcześniej zakład w tej połowie (np. 4·9·22 k7 na Nr 15 520)
  był opisany „model nie grał w tym wierszu”.


## Historia zakładów: numer cyklu (1.49.0)
- Okienko cyklu zaczyna się od **cykl #N** — numer cyklu modelu od początku tabeli (zakończone cykle po kolei, bieżący = następny).
  Ten sam numer przy dwóch zakładach = ten sam cykl.

## 📰 RAPORT w TERAZ (1.50.0)
- Na samym dole TERAZ (pod ZAKOŃCZONE), osobno T50 / T60: co się zmieniło w modelach po nowych kodach (wpisanych tu albo w innej appce —
  zmiany wpadają przy najbliższym otwarciu MOJE). MOJE pamięta stan każdego modelu (`moje_v1_raport_snap`: Nr, krok, za ile gra, banki) i porównuje.
- Wpisy (`moje_v1_raport`, max 400), pogrupowane po Nr kodu, najnowszy na górze, kolor z lewej:
  **✔ WIN kN · cykl #N → nowy cykl od k1** (zielony) · **✖ LOST k8 · cykl #N → zakładka LOST** (czerwony) · **✗ przegrana kN → dalej kN+1** ·
  **🟦 CZEKAJĄ → 🟨 ZA CHWILĘ** (żółty) · **→ 🟧 GRAJ TERAZ · Nr · kN · zł** (pomarańczowy) · banki: **🏦 BANK +3 / +5** WIN / przegrana / GRAJ TERAZ.
- Modele: moje z MOJE (SZUKAJ, S+, LOST, RAZEM — RAZEM z kart i cykli tabeli RAZEM), PO LOST, BANK. Pierwsze uruchomienie i nowy model — tylko zapamiętanie stanu.
- Cofnięcie kodu (↶) usuwa wpisy z dalszych Nr. ✕ zamyka wpis, „🧹 Wyczyść raport T50 / T60” — wszystkie.
- Dotknięcie wpisu → statystyki modelu: pasek „📰 Z raportu · Nr …”, kwadracik tego cyklu (WIN / LOST) powiększony z żółtą obwódką;
  historia zakładów jak zawsze (cykl #N, postawione / nie postawione kroki). Model z BANK → ekran BANK.
- **Przytrzymanie** wpisu raportu → zakładka, w której model jest teraz (TERAZ / 🟥 LOST / 🏦 BANK, tabela T50 / T60 wpisu);
  grupa z modelem się rozwija, ekran przewija do jego kafelka, kafelek miga żółtą ramką. Dotknięcie — jak dotąd statystyki.
- Przytrzymanie (test 1.50.0): TERAZ, LOST (właściwa podzakładka: 💥 MOJE MODELE albo 🔻 SZUKAJ LOST), BANK (wiersz `data-bkm`), tabela T50 / T60 wpisu,
  model usunięty → komunikat. Mignięcie trzyma się ~3,5 s także po odświeżeniu ekranu (np. gdy doczyta się RAZEM / ZESZYT).
- **Kilka kodów naraz** (1.50.0): raport liczy każdy model **kod po kodzie** (stan po każdym Nr) — nic po drodze nie ginie (GRAJ TERAZ, przegrana, WIN…).
  Import ponad 40 kodów — tylko zamknięte cykle i stan na koniec. RAZEM: zamknięte cykle z tabeli RAZEM (`__relG`, ten sam cykl# co w RAZEM) + stan na koniec.
- **Jedna karta na model**: droga zmian po kolei („Nr kod → zdarzenie → …”, ostatnie 14), na końcu **teraz:** stan modelu.
  Kolejność: karty z NOWYMI na górze, w nich LOST, WIN, GRAJ TERAZ, ZA CHWILĘ, reszta. ✕ usuwa kartę modelu.
- **NOWE**: zdarzenia od ostatniego „✓ Przejrzane” (`moje_v1_raport_seen` per tabela) — żółta obwódka, znaczek NOWE, liczba NOWYCH w nagłówku.
  Dotknięcie karty — statystyki z podświetlonym ostatnim WIN / LOST z nowych; przytrzymanie — zakładka modelu.

## RAPORT zawsze widoczny (1.50.1)
- Ramka 📰 RAPORT jest na TERAZ zawsze (także bez wpisów): „Śledzę zmiany od Nr … (data). Ostatni sprawdzony kod: Nr … — bez zmian w modelach /
  jeszcze nie było nowych kodów”. Start śledzenia per tabela: `moje_v1_raport_od`. Wpis powstaje tylko, gdy kod coś zmienił w modelu.

## Numer cyklu wszędzie (1.50.2)
- Linijka „Teraz:” na ekranie każdego modelu (MOJE / RAZEM / BANK / ZESZYT) zaczyna się od **cykl #N** — numer bieżącego cyklu (zakończone + 1).
- Historia zakładów modelu ZESZYTU: okienko gry też z **cykl #N** (gra modelu w ZESZYCIE = cykl), jak przy modelach MOJE / RAZEM.

## RAPORT: modele ZESZYTU (1.50.3)
- Raport liczy też modele ZESZYTU T50 / T60: z list ZESZYTU (`zeszyt_v1_modele` / `zeszyt_v1_modele60` — Modele i Modele LOST) i z zakładów ZESZYTU.
  Silnik ZESZYTU wczytuje się także wtedy, gdy są tylko modele na listach. Wpisy: ✔ WIN kN · cykl #N (gra = cykl), ✖ LOST k-limit
  (Nr przegranego kroku limitu), ✗ przegrana kN → kN+1, 🟣 pusta trójka → gra od k1, → 🟧 GRAJ TERAZ. Zamknięcia gier z dokładnym Nr; kroki — stan na koniec.
- Dotknięcie karty ZESZYTU → ekran modelu ZESZYTU w MOJE (gdy ma zakłady) z podświetlonym kwadracikiem, inaczej ZESZYT z tym modelem (`?m=`).
  Przytrzymanie → ZAKŁADY → 📓 ZESZYT (kafelek miga) albo ZESZYT z modelem.
- TERAZ bez modeli MOJE / BANK też pokazuje RAPORT.

## 📓 Zeszyt — wszystkie gry modelu (1.51.0)
- Na ekranie modelu MOJE / RAZEM / BANK przycisk **📓 Zeszyt — wszystkie gry**: cała historia modelu od Nr 1 (STEP, TRIGGER, kroki ✗, WIN, BUST,
  zakład do gry), nie tylko bieżąca gra. Otwiera się na bieżącej grze, ◀ cofa do wcześniejszych.
- Znaczków jest za dużo na adres strony → MOJE kładzie je w `window.__ZNACZ`, ramka ZESZYTU `?znacz=@` (ZESZYT ≥ 1.33.0) czyta je od rodzica.
- SZUKAJ / S+ / LOST / BANK: z oznaczeń wierszy (K) całej tabeli. RAZEM: z opisów wierszy tabeli RAZEM (`A.cell`: STEP, TRIGGER, WIN / LOSS / BUST)
  + bieżąca gra z RAZEM (`U.znacz`, zakład do gry).
- RAZEM — rozpoznanie z kolumny GRA każdej tabeli (1T, 200, 2T, TRÓJKA, 2-SLOT, PIKOFF, TOP5, TOP7, BUST, TRÓJKA T60, MIX3): WIN (✓ WIN / → WIN / WIN K…,
  nie „(+3 WIN)” z opisu triggera), ✗ LOSS / pudło / przegrana, ○ bez rozstrzygnięcia, TRIGGER / START; LOST dokładnie z cykli RAZEM (`__relG`).
  STEP z kolumny stanu tylko, gdy to STEP modelu (≈ tyle co TRIGGERÓW). Test: liczba WIN i LOST na zeszycie = cykle RAZEM we wszystkich 11 tabelach.

## 🔎 Wyszukaj najlepsze (1.52.0)
- Prośba użytkownika: **tylko na prośbę** (nic nie liczy się samo) — przycisk **🔎 Wyszukaj najlepsze** na górze OCENY.
- Po naciśnięciu MOJE wysyła stan (`stan.json`, jak „Wyślij teraz”) i zapisuje prośbę **`szukaj.json`** (`{t, zlecono, urzadzenie, wersja}`) w tym samym
  prywatnym repo. Zadanie GitHuba w tym repo (`.github/workflows/najlepsze.yml`, uruchamia się tylko przy zmianie `szukaj.json`) liczy narzędziem
  `all50/analiza/narzedzia/najlepsze.py` i zapisuje wynik w `oceny.json`: oceny z `auto: "najlepsze"` + `najlepsze: {zlecono, zrobiono_t, znaleziono, grupy}`.
- Szukanie: modele z pul SZUKAJ / S+ / LOST i z ZESZYTU, które grają teraz — na **k1–k3** wg wygranej do k3, na **k4–k6** wg wygranej do k6
  (k7–k8 pomija); każdy z pełną oceną do k8 / limitu; do OCENY najlepsze z GRAĆ, najwyżej 1 na grupę (SZUKAJ T50 / T60, ZESZYT T50 / T60) w każdym
  zakresie. Nowa prośba podmienia propozycje bez decyzji. Karty jak inne propozycje (＋ Dodaj / Usuń analizę), opis zaczyna się od „🔎 Najlepsze k1–k3 / k4–k6”.
- Stan prośby (`moje_v1_szn`, tylko to urządzenie, nie jedzie w `stan.json`): „⏳ szukam…” (przycisk wyłączony do wyniku, najwyżej 20 min) → MOJE sama
  sprawdza `oceny.json` po 2,5 / 4 / 6 / 9 / 13 min → dymek „🔎 Wyszukaj najlepsze: N propozycji z GRAĆ” i „ostatnio …” + „co znalazłem ostatnio” (grupy).
- **Lista rozwijana najlepszych (1.53.0)**: propozycje z szukania (czekające na decyzję) są pod przyciskiem w zwijanej liście
  „🔎 Najlepsze z ostatniego szukania (N)” — osobno **k1–k3** (wygrana do k3) i **k4–k6** (wygrana do k6), z grupami bez GRAĆ w nagłówku zakresu.
  Linijka na model: grupa · model · krok i stawka (SZUKAJ: teraz, na bieżących kodach; ZESZYT: z oceny) · Nr · wygrana do k3 / k6 (% i w/r) · werdykt;
  dotknięcie → pełna karta oceny z przyciskami. Na głównej liście „📥 Propozycje Claude” ich nie ma. Stan rozwinięcia zapamiętany
  (`moje_v1_fold`: `ocnaj`, `ocw:<id>`); po nadejściu wyniku szukania lista sama się rozwija.
- **Wszystkie listy OCEN zwijane (1.53.0)**: 📥 Propozycje Claude (szukania Claude na Twoją prośbę w rozmowie), 🔍 Oceny Twoich modeli i Załatwione —
  tak samo: linijka na model (historia do k8 / limitu), dotknięcie → pełna karta; domyślnie zwinięte, stan zapamiętany (`ocprop`, `ocmoj`, `oczal`).
- **Znaczki gry przy ocenach (1.53.0)**: jak w MOJE — pomarańczowy **TERAZ** = model z oceny gra na następnym wierszu, żółty **za 2 / za 3** = gra
  za chwilę; takie linijki na górze listy, a w nagłówku listy liczba („1 TERAZ”, „2 za chwilę”). Stan liczy MOJE na bieżących kodach (SZUKAJ: silnik
  modelu; ZESZYT: silnik ZESZYTU, wczytywany też dla propozycji ZESZYTU). Załatwione bez znaczków.
- **🗑 Usuwanie i ↶ przywracanie w OCENACH (1.54.0)** — prośby użytkownika:
  - **Załatwione**: przy każdej linijce **🗑 Usuń** (ocena znika z listy) i — gdy coś to zmienia — **↶ Przywróć do decyzji** (cofa decyzję: ocena
    wraca do 📥 Propozycji / 🔍 Ocen Twoich modeli / 🔎 Najlepszych i znowu czeka; propozycja, której modelu nie ma w telefonie, albo Twój model,
    który jest w telefonie). W nagłówku **🧹 Wyczyść** (z potwierdzeniem) — usuwa wszystkie naraz.
  - **🗑 Usunięte** (zwijana lista na dole): przy każdej **↶ Przywróć** (wraca do Załatwionych), w nagłówku **↶ Przywróć wszystkie**.
  - Usuwanie tylko chowa: oceny zostają w `oceny.json` (znaczek 🔍 przy modelu, Claude wie, że model jest oceniony). Schowane: `moje_v1_ocschow`
    {klucz oceny: czas}, jedzie w `stan.json` (te same listy na każdym urządzeniu). Oceny modeli, których nie ma w telefonie, usuwa z pliku Claude (`ocena.py wyczysc`).

## RAPORT: wiersz zakładu zamiast samego „za N w.” (1.55.0)
- Prośba użytkownika: kierować się **numerem wiersza**, a odległość ma się zmieniać po kolejnych kodach.
- Wpisy 🟨 ZA CHWILĘ / 🟧 GRAJ (też BANK i ZESZYT: pusta trójka, GRAJ) pokazują **Nr wiersza zakładu** wyraźnie (pogrubiony, większy) i ile wierszy
  zostało **teraz**, liczone na bieżących kodach: wpis z Nr 15 548 „za 4 w.” po dwóch kodach pokazuje „Nr 15 552 · za 2 w.”, na następnym wierszu „TERAZ”,
  po zagranym wierszu sam Nr. Wpis pamięta wiersz zakładu (`zn`); starsze wpisy — Nr z opisu albo Nr wpisu + „za N w.”.
- Linijka „teraz:” też z Nr: „🟥 LOST · czeka na WIN (k7) · zakład **Nr 15 552** · za 2 w.”, „🟨 ZA CHWILĘ **Nr …** · za N w. · kX”, „🟧 GRAJ TERAZ **Nr …** · kX · stawka”,
  ZESZYT „🟨 gra **Nr …** · za N w. · kX”.
- **✕ Rezygnacja w linijce (1.56.0)**: przy każdej czekającej propozycji (🔎 Najlepsze, 📥 Propozycje Claude) w prawym rogu linijki ✕ — to samo co
  „Usuń analizę” w karcie (decyzja `usunieta`): propozycja przechodzi do Załatwionych, tam ↶ Przywróć do decyzji. Bez potwierdzenia, nie rozwija linijki.
  Przy 🔍 Ocenach Twoich modeli ✕ nie ma (tam Zostaw / Usuń z MOJE w karcie).
- **Dotknięcie modelu w OCENACH → statystyki (1.57.0)**: prośba użytkownika — każda linijka na każdej liście (🔎 Najlepsze, 📥 Propozycje Claude,
  🔍 Oceny Twoich modeli, Załatwione, 🗑 Usunięte) po dotknięciu otwiera **statystyki modelu** (dopisek „statystyki ›”): SZUKAJ — pełne jak w TERAZ / LOST
  (z bankiem +3 / +5), ZESZYT — z SZUKAJ W ZESZYCIE. Na górze ekranu **pełna karta oceny z decyzjami** (＋ Do MOJE / BANK / ZESZYTU, Usuń analizę,
  Zostaw / Usuń z MOJE, sugestia, Cała ocena), więc decyzja bez wracania; „← wróć do OCEN” — listy w tym samym stanie. Przyciski w linijce (✕, 🗑, ↶) nie otwierają statystyk.

## OCENY: stan gry także w Załatwionych i 🗑 Usuniętych (1.59.0)
- Prośba użytkownika: oceny usunięte (71) i załatwione też mają pokazywać, czy model gra teraz, za chwilę, czy czeka — żeby wrócić do dobrze
  ocenionego modelu i zagrać go, gdy jest w grze.
- Każda linijka oceny (wszystkie listy) ma znaczek stanu liczony na bieżących kodach (`ocTeraz`, jak w Propozycjach): **TERAZ** (gra na następnym
  wierszu) · **za 2 / za 3** · **za N w.** (Nr zakładu znany, np. TRIGGER był albo ZESZYT w grze) · **czeka na grę**; obok krok, stawka i Nr zakładu.
- Załatwione i 🗑 Usunięte: kolejność TERAZ → za 2–3 → za N w. (od najbliższego) → czeka; w nagłówku listy „N TERAZ · N za chwilę”.
- `ocTeraz` zapamiętany do następnego kodu (klucz: ocena + liczba kodów + koniec ciągu + stan silnika ZESZYTU) — 71 ocen liczy się ok. 20 ms.

## 💾 Kopia całego stanu do pliku · 📂 Przywróć z pliku (1.60.0)
- Prośba użytkownika: kopia zapasowa niezależna od GitHuba — gdyby zniknęło konto, ma się dać odbudować appki i dalej grać modele w toku.
- KODY → **💾 Zapisz pełną kopię do pliku**: `moje_kopia_<data>_T50-<Nr>_T60-<Nr>.json` w Pobranych. Format = `stan.json` (`ghSnap`: kody od Nr 1,
  modele z krokiem, cała pamięć appek z px5060.github.io bez kluczy GitHub i ustawień ekranu) + `oceny` / `najlepsze` (oceny Claude, które
  w `stan.json` nie jadą). Ostatni zapis `moje_v1_ghplik` (tylko to urządzenie).
- **📂 Przywróć z pliku**: przyjmuje kopię MOJE, `stan.json` (repo z kodami, paczka kopii zapasowej) albo sam `oceny.json`. Potwierdzenie z opisem
  (data, urządzenie, modele, BANK, ZESZYT, oceny, kody, inne kody w tych samych Nr). Listy z pliku zastępują tutejsze (jak „Przywróć z GitHub”).
  Kody: zostaje dłuższy ciąg, gdy krótszy jest jego początkiem — starsza kopia nie kasuje nowszych kodów; kody z pliku muszą zaczynać się od bazy appki.
- Działa bez GitHuba i pod każdym adresem: pamięć appek jest przypisana do adresu, więc po przenosinach (np. nowe konto `<konto>.github.io`) telefon
  startuje pusty — wtedy „Przywróć z pliku”. Sprawdzone: zapis → pusta pamięć → przywrócenie = ten sam stan (23 modele z krokami, BANK, 14 zakładów,
  ZESZYT, 75 ocen, 71 usuniętych, 164 decyzje).
- ☁ Kopia w GitHub włączona → flaga `plik` w `moje_v1_gh`: przy następnej synchronizacji baza = stan z GitHub (bez kluczy kodów), więc wygrywa
  przywrócony stan; kody — dłuższy ciąg. Flaga znika po udanej synchronizacji.
- Przypomnienie na TERAZ, gdy ostatnia kopia do pliku ma ponad 7 dni (albo nie było żadnej): 💾 Zapisz teraz · później (24 h) · KODY.
- Pełna kopia appek (13 repo z historią) — osobno: paczka `px5060_kopia_<data>.zip` z `ODBUDOWA.md` (Claude: „zrób kopię zapasową”).

## RAPORT: WIN na zielono, LOST na czerwono (1.60.1)
- Prośba użytkownika: w RAPORCIE znaczek **✔ WIN** ma pełne zielone tło, a przejście do **✖ LOST** — czerwone (białe pogrubione napisy;
  „nowe” — obwódka w tym samym kolorze zamiast żółtej). Pozostałe znaczki (✗ kN → kN+1, GRAJ, ZA CHWILĘ, BANK) bez zmian.

## WIN na zielono, LOST na czerwono — w całym MOJE (1.61.0)
- Prośba użytkownika („dla całego MOJE tak zrób”): każde oznaczenie zakończenia WIN-em ma zielony znaczek (`WC`, klasa `wnc`), a przejście do
  LOST — czerwony (`LC`, `lsc`); białe pogrubione napisy, w okienku po kodzie z białą obwódką.
- Gdzie: okienko po wpisaniu kodu (WIN / BUST, zakłady ZESZYTU), TERAZ → ZAKOŃCZONE, zakładka LOST (karty „LOST Nr …”, ZAKOŃCZONE, historia
  LOST-ów), ZAKŁADY (WIN na zakładzie, WIN modelu bez zakładu, bank), historia zakładów na modelu (wynik i ramka „cykl zakończony”), ZESZYT
  (karty i ekran modelu), ekran modelu („Moja gra”, „Od dodania”, faza), tabela ostatnich wierszy (WIN kN, BUST k8), BANK (WIN banku), RAPORT.
- Bez zmian: przegrany pojedynczy krok / zakład („✗ przegrana”, „✖ przegrany” — czerwony tekst), liczniki WIN / LOST w statystykach, kwadraciki.


## RAPORT po poprawce kodu (1.63.0)
- Problem użytkownika: w RAPORCIE modele miały „✔ WIN kN”, a dalej „✗ kN → kN+1” tej samej gry. Przyczyna: WIN zapisany na kodzie, który
  potem poprawiono (np. T50 Nr 15 665: 010 → 001; Nr 15 666: 010 → 000 → 001). Silnik liczył już dobrze (na poprawionych kodach), ale
  stare wpisy RAPORTU zostawały.
- Od 1.63.0 RAPORT pamięta „odcisk” końcówki kodów każdej tabeli (`moje_v1_raport_od` → `fp`: kody MOJE i — dla modeli ZESZYTU — kody
  ZESZYTU z jego poprawkami). Gdy któryś kod w środku się zmienił: wpisy od pierwszego zmienionego Nr są usuwane, a stan modeli cofany
  do Nr przed nim (`{n, stary}` w `moje_v1_raport_snap`) i liczony od nowa na poprawionych kodach (`rpStan` — SZUKAJ / BANK,
  `zzStanK` — ZESZYT, RAZEM — ostatni krok z cyklu). Na górze RAPORTU przez 3 dni: „✎ Raport przeliczony od Nr X — poprawiony kod”.
- Dodatkowo (sprzątanie wpisów sprzed 1.63.0): WIN, który nie zgadza się z obecnym kodem na swoim Nr (`rpTrafia` — ZESZYT: pole celu
  z karty, SZUKAJ / BANK: cyfra celu), albo WIN na Nr poprawionym później (dziennik poprawek `moje_v1_kodzm`), jest usuwany i liczony od
  nowa od tego Nr. RAZEM — bez tego sprawdzenia (cykle liczy appka RAZEM).
- ZESZYT: przegrane kroki pokazywane każdy na swoim Nr (✗ k4 → k5 @ Nr A, ✗ k5 → k6 @ Nr B …), nie zbiorczo na ostatnim kodzie.
- Model usunięty z listy ZESZYTU — jego stare wpisy po poprawionym Nr znikają, nowych już nie ma (model nie jest liczony).

## 🧭 SKARBEK — trener zakładów (1.64.0; nazwa „Skarbek” od 1.64.3, prośba użytkownika)
- Prośba użytkownika: „będę wpisywał wszystko, co gram, w kwotach rzeczywistych — poddawaj to pod ocenę i pisz: zagrałeś zakład, zbliża się
  następny dla tego modelu, werdykt”. Zakłady zapisane wcześniej (niepewne) Skarbek pomija: liczy od startu `moje_v1_tr.od` (pierwsze
  otwarcie 1.64.0; „↺ licz od teraz” w ⚙).
- **Zasady** (ustalone z użytkownikiem; progi w ⚙ — `moje_v1_tr`: `p`, `r`, `baza`, `max5`, `wej`, `mecz`):
  1. jeden zakład na cel (x1x / xx1 …) na mecz (Nr) — albo na cały mecz (⚙); gdy kilka modeli gra na tym samym meczu, GRAJ dostaje jeden:
     już postawiony, potem seria w toku, potem lepsza historia — pozostałe dostają **INNY** (1.64.4: znaczek 🧭INNY / „GRA INNY”, nie
     „NIE”: model może być w porządku, tylko ten sam cel na tym meczu gra już inny; OCENY oceniają każdy model osobno, więc mogą dawać GRAĆ
     przy 🧭INNY). Dotknięcie znaczka 🧭 (albo werdyktu na karcie Skarbka) → dymek „dlaczego” (1.64.5): każda zasada osobno
     ✔ / ✖ / ↔ (wiersz modelu, historia od kroku do k8 z progiem, serie na k5+, kto jeszcze gra ten cel na tym meczu, stawka planu) i dla
     porównania punkty OCEN. Skarbek OCEN nie używa — model z OCENAMI „NIE GRAĆ” dostaje GRAJ, gdy spełnia zasady (i odwrotnie);
  - **Ocena ważona** (1.64.6): % serii zamkniętych w historii, które od tego kroku wygrały do k8 / limitu, liczony ostrożnie — dolna granica
    przedziału 95% (Wilson): im mniej serii, tym niżej (119/123 = 97% → 92%, 53/54 = 98% → 90%). Zasada 1 wybiera: postawiony zakład →
    Twoja seria w toku → najwyższa ocena ważona → więcej serii. W dymku i propozycjach także „trafienie na kroku k” (seria wygrana dokładnie
    na tym kroku / serie, które do niego doszły).
  2. tylko na wierszu zakładu modelu (SZUKAJ / BANK — z oznaczeń wierszy, ZESZYT — z silnika; RAZEM — krok z zapisu appki RAZEM);
  3. od kroku do k8 (ZESZYT: do limitu) w historii modelu ≥ `p`% zamkniętych serii przy ≥ `r` seriach (95% / 20) — **przy wejściu w serię**
     (pierwszy mój zakład w bieżącym cyklu modelu; potem kontynuacja do k8 bez sprawdzania) albo przed każdym krokiem (⚙). Wejście
     niezgodne z kryterium → każdy krok sprawdzany osobno. **Pominięty krok modelu nie zamyka serii** (1.64.2, prośba użytkownika: „pominięcie
     kroku nie zamyka serii … jak jest kolejny krok zagrany, to seria jest kontynuowana, ale brak zagrania jej nie wydłuża”): seria trwa
     do końca cyklu modelu (WIN / LOST k8 / limit), kolejny zakład to dalej ta sama seria (kontynuacja wg wejścia), krok i stawkę planu liczy
     model (po pominiętym k3 gram k4 ze stawką k4), limit k8 / limit banku / ZESZYTU się nie przesuwa; seria z pominiętym krokiem dalej
     liczy się do zasady 6;
  4. stawka planu przy stałej bazie: k1 = `baza` zł (8), dalej jak progresja modelu (SZUKAJ / BANK 8·8·16…, ZESZYT 8·8·16…, TRÓJKA 8·16·32…);
     odchyłka > 10% (min. 1 zł) — „dołożone” albo „żeton”;
  5. po przegranej dalej wg 3;
  6. nowej serii (k1) nie zaczynam, gdy `max5` (5) moich serii **tej tabeli** jest na k5+ — T50 i T60 liczone osobno (1.64.1, prośba
     użytkownika); liczą się serie z moim zakładem w bieżącym cyklu, bez ZESZYTU
     (ZESZYTU ta zasada nie dotyczy);
  - BANK: twardy limit kroku banku — **+3 do k9, +5 do k10**; wyżej NIE GRAJ.
- **🧭 Skarbek proponuje** (1.64.6, prośba użytkownika: „żeby sam proponował zakłady do gry spełniające warunki … z modeli, które mam w MOJE,
  i ustalał hierarchię, który zakład historycznie ma większe szanse”): na górze ramki — każdy mecz, na którym zakład modelu jest już znany (TERAZ i dalej: po TRIGGERZE, także dalej niż 3 mecze — 1.65.1), na każdym
  zakłady z modeli w MOJE (SZUKAJ / S+ / LOST / RAZEM / BANK / ZESZYT), które spełniają zasady, od najwyższej oceny ważonej; przy każdym
  seria do k8, ocena ważona, trafienie na kroku, kwota planu, „jeśli nie trafi, seria idzie dalej: k… zł” (kolejne kroki do k8 / limitu) i 💰 (zapis zakładu z kwotą planu; ZESZYT — zapis w ZESZYCIE); niżej
  „↔ zamiast” (ten sam cel na tym meczu, wybrany wyżej) i „nie spełniają zasad” — dotknięcie 🧭 → dymek „dlaczego”. Mecz bez zakładu
  spełniającego zasady: „na tym meczu nie grasz”.
- **Wygląd propozycji** (1.65.2, prośba użytkownika: „trochę nieczytelne … od podpunktu … nie wymieniaj tych nie grać, interesują nas tylko do
  grania; kliknięcie w model → od razu model”): w „Skarbek proponuje” i w ZAKŁADACH tylko zakłady do zagrania (bez NIE, bez „zamiast”, bez
  meczów bez zakładu), jedna numeracja 1, 2, 3… od najbliższego meczu; każdy punkt: Nr i kiedy (TERAZ / za n w., ▶ Twoja seria), model · cel ·
  krok · kwota planu, „historia: x z y serii wygranych do k8 · ocena …%”, „jeśli nie trafi: k… zł”; z prawej 💰 zapisz (ZAKŁADY: ✓ zagrałem /
  ✕ nie gram) i ⓘ dlaczego. Dotknięcie punktu → ekran modelu (bank / ZESZYT — ich ekran). Odrzucone i NIE widać dalej po dotknięciu 🧭 przy
  modelach (TERAZ, 💰) i w dymku „dlaczego”.
- **🧭 SKARBEK w ZAKŁADACH** (1.65.0, prośba użytkownika: „sam hierarchizuje rozsądniejsze do grania, gdy kilka gra na jednym kroku — wybiera
  na podstawie historii — i od razu dodaje do ZAKŁADÓW z oznaczeniem GRAJ i że to Skarbek”): wybór Skarbka na meczach ze znanym zakładem (TERAZ i dalej — 1.65.1; GRAJ po
  wszystkich zasadach; domyślnie **jeden zakład na cały mecz** — z kilku zostaje ten z najwyższą oceną ważoną; „na cel na mecz” w ⚙) zapisuje
  się w `moje_v1_trprop` (jedzie w stan.json) i stoi na górze ZAKŁADÓW (każda tabela, każda podzakładka) jako **🧭 SKARBEK — do zagrania**.
  Propozycja to **nie zakład**: do bilansu / oceny wchodzi dopiero po **✓ zagrałem** (pytanie o prawdziwą kwotę → zwykły zapis zakładu;
  ZESZYT — zakład ZESZYTU); **✕ nie gram** — odrzucona. Przyszłe propozycje, których Skarbek już nie proponuje (zmiana po kodzie), znikają;
  po meczu zostaje **historia propozycji**: czy trafiłaby, wynik wg planu (WIN +2× / przegrana −1× kwoty planu), zagrana / odrzucona / nie
  zagrana — żeby było widać, jak wybory Skarbka wypadają naprawdę. Stan propozycji: `p` proponowana, `z` zagrana, `x` odrzucona.
- **Gdzie**: TERAZ → ramka **🧭 SKARBEK** (pod polem kodu; działa sam po otwarciu MOJE, nie trzeba go uruchamiać): modele, na których grałem od startu, z zakładem w najbliższych 3 wierszach —
  werdykt GRAJ / NIE GRAJ / ✓ POSTAWIONY, Nr, krok, kwota planu, „Zagrałeś: …” (ostatni zakład z oceną), co się stało potem (trafiony,
  model wygrał bez Ciebie, pominięte kroki, LOST), „Dlaczego”, ile do k8 / limitu; „Twoje pozostałe modele” (czekają na TRIGGER — werdykt
  na zapas), „Twoje zakłady od …” (postawione, bilans, ile wg zasad, ostatnie 40 z oceną), ⚙ zasady. ✕ chowa model do kolejnego zakładu
  (`moje_v1_trukr`).
- Znaczek **🧭GRAJ / 🧭NIE / 🧭✓** przy każdym modelu w GRAJ TERAZ / ZA CHWILĘ / PO LOST i w liście 💰 (następny wiersz) — te same zasady
  1, 3, 6 dla wszystkiego, co gra na tym meczu (moje modele, banki, ZESZYT).
- Okienko po kodzie: moje zakłady na tym wierszu (wynik) i werdykty najbliższych zakładów modeli, na których gram. Dymek po zapisaniu
  zakładu (MOJE, BANK, RAZEM, ZESZYT): „🧭 zgodnie z zasadami” albo lista ⚠.
- Uczciwie: Skarbek pilnuje planu i ogranicza straty głównie tym, że każe grać mniej — nie zmienia szans pojedynczego zakładu (kody bez pamięci).

## 📈 Licznik użycia i 💬 Uwagi do appki (1.66.0)
- Prośba użytkownika: „agent, który podgląda, jak gram w appce, z czego korzystam, a z czego nie, i na bieżąco ją optymalizuje, żeby była jak
  najczytelniejsza do grania” — zaczynamy od MOJE („tam najczęściej teraz zaglądam”); uwagi do appki „żeby można było wprowadzać treść głosowo”.
  Szukanie modeli użytkownik często zleca Claude w rozmowie (albo robi w appce) — małe użycie 🔎 / OCEN w MOJE nie znaczy, że są zbędne.
- **Licznik** (`moje_v1_uz`, jedzie w `stan.json`): na urządzenie (`ghDev().id`) — dni (ostatnie 28) → `e` dotknięcia `ekran|akcja`
  (najwyżej 200 różnych na dzień, reszta `(inne)`), `s` sekundy na ekranie (co 10 s, gdy MOJE na wierzchu; `uwagi` = okno 💬), `n` otwarcia;
  `ost` = ostatni dzień każdej akcji (najwyżej 800). Akcja: zakładka dolnego paska `nav:…`, pasek aplikacji `app:…`, nazwa `data-…`
  (wartość tylko gdy to słowo, np. `go:zak`), przycisk / grupa po napisie (cyfry → `#`), przytrzymanie `przytrz:…`. **Bez kodów, kwot i modeli.**
  Z pamięci w MOJE do telefonu tylko przy wyjściu z MOJE i przed wysyłką (zapis budzi inne otwarte appki px5060.github.io). Każde urządzenie
  pisze tylko swój wpis — łączenie kilku urządzeń (klucz po kluczu) ich nie gubi.
- **Wysyłka**: zmiana samego licznika nie wywołuje wysyłki `stan.json` częściej niż co 6 h (`UZ_SEND`; skrót `h` i porównanie z GitHub bez
  `moje_v1_uz`, w `moje_v1_gh.last`: `uh` skrót wysłanego licznika, `uzt` czas) — licznik jedzie przy okazji innych zmian (kody, zakłady,
  listy). „Wyślij teraz” wysyła zawsze.
- **💬 Uwagi do appki**: przycisk 💬 na górnym pasku (obok ☀️ / 🌙) na każdym ekranie, też „💬 Dodaj uwagę” w POMOC. Okno od dołu: ekran
  i kontekst (tabela, model), pole tekstu, **🎤 Mów** (rozpoznawanie mowy przeglądarki, `pl-PL`, Chrome na Androidzie — usługa Google, potrzebny
  internet; jedno dotknięcie = jedna wypowiedź, wpisuje się po chwili ciszy, kolejna wypowiedź = nowe zdanie; bez obsługi mowy / bez zgody na
  mikrofon — podpowiedź „🎤 na klawiaturze telefonu”), **💾 Zapisz uwagę** (→ wysyłka do GitHub po 1 s), lista uwag z odpowiedziami, ✕ usuwa uwagę.
  Zapis: `moje_v1_uwagi` = `[{id, t, ekr, kon, tx, ver}]` (najwyżej 200; jedzie w `stan.json`).
- **Odpowiedzi Claude**: `uwagi.json` w repo z kodami (format w `OPTYMALIZATOR.md`): `przeglad` (podsumowanie przeglądu, link do PR)
  i `odpowiedzi[id]` (`st`: przeczytana · w planie · zrobione · nie teraz · pytanie; `tx`, `ver`, `t`). MOJE pobiera plik co najmniej co 30 min
  (przy `reload`) i od razu przy otwarciu okna 💬; kopia w `moje_v1_uwodp`, „przeczytane do” w `moje_v1_uwseen` (oba tylko w tym telefonie).
  Żółta liczba na 💬 = odpowiedzi / przegląd nowsze niż ostatnie zamknięcie okna; nowe mają żółtą ramkę.
- **POMOC**: na górze „💬 Uwagi do appki” i „📈 Licznik użycia” (co zebrał na tym telefonie w ostatnich 7 dniach: dotknięcia, czas na
  ekranach, najczęstsze akcje) — żeby było widać, co jest zapisywane.
- **Przegląd** (agent): `OPTYMALIZATOR.md` (zasady: tylko wygląd i wygoda, nic nie usuwać, najwyżej 3 zmiany, uwagi przed licznikiem,
  PR scalany po „scal”), zestawienie `python3 uzycie.py --stan ../kody/stan.json`, dziennik `OPTYMALIZATOR_DZIENNIK.md`,
  subagent `.claude/agents/optymalizator.md`.

## 📊 Tabela modeli zamiast RAPORTU (1.67.0)
- Prośba użytkownika: w miejscu RAPORTU tabela — w wierszach modele, w kolumnach kroki progresji, „✗ w miejscu przegranych kroków,
  podświetlony krok, na którym model jest teraz, WIN zaznaczony, ostatnia kolumna LOST” — „wtedy nie trzeba by czytać za każdym razem, co się
  dzieje z danym modelem, tylko by było wizualnie pokazane”; taka tabelka w TERAZ, LOST i BANK. Wygląd uzgodniony na makiecie (v4).
- **Gdzie**: TERAZ — na dole (tam, gdzie był RAPORT), pod ZAKOŃCZONE; LOST i BANK — też na dole. Ramka zwijana (`mt-T`, `mt-L`, `mt-B`).
- **Wiersze**: jedna lista bez podziału na grupy — T (gra na następnym wierszu), potem H (za chwilę: TRIGGER już był, od najbliższego),
  potem C (czeka na STEP / TRIGGER, od najwyższego kroku); BANK na końcu ⏸ (C w obwódce: bank przegrał swoje kroki w tym cyklu, czeka na
  koniec cyklu modelu). Więcej niż 3 modele C na k1 → widać 2, reszta „+ N modeli na k1 (rozwiń)” (do zamknięcia appki). „⤢ tylko grające”
  — same T i H (`moje_v1_mtgra`, tylko ten telefon).
  - TERAZ: moje modele (bez LOST) + modele z LOST i z BANK, które grają teraz albo za 2–3 wiersze (jak paski PO LOST / BANK na TERAZ);
    model po LOST ma czerwony pasek z lewej, bank — „🏦+3 / +5” i krok banku. ZESZYT — w ZAKŁADACH (w tabeli tylko w „rozstrzygniętych”).
  - LOST: modele wybranej podzakładki (MOJE MODELE / SZUKAJ LOST). BANK: modele wybranego banku (+3 albo +5) — krok banku.
- **Kolumny**: k1…k8 (bank +3 do k9, +5 do k10, ZESZYT do limitu; najwyżej 12 kolumn — dalszy krok w ostatniej z numerem), LOST.
  Kratki za limitem modelu puste (przezroczyste). ✗ = przegrany krok bieżącego cyklu (kroki przed obecnym). Litera na obecnym kroku:
  **T** pomarańczowa, **H** żółta (mała cyfra = za ile wierszy), **C** niebieska. ✔ zielone = WIN, czerwone **LOST** = przegrany cykl.
- **Pod nazwą**: ocena appki jak na kafelkach `G/O/X` (zwykła progresja / BANK +3 / BANK +5; 9 pkt: G ≥ 7, O 5–6, X ≤ 4). RAZEM — jedna
  litera z oceny RAZEM (GRAĆ / REZERWA / ODRZUĆ, karta statystyk RAZEM; liczona w tle raz na nowy kod, przy okazji historia cykli dla Skarbka).
  Obok litera **Skarbka**: G zielona (grać), I żółta (gra inny — zasada 1), NG czerwona (nie grać), ✓ zielona (zakład postawiony), ? — brak
  danych. Dla modelu, który gra w 1–3 wierszach — werdykt na wierszu zakładu; dla czekającego — werdykt „na zapas” (te same zasady, krok
  obecny). Dotknięcie litery → dymek „dlaczego” (każda zasada ✔ / ✖).
- **Nazwa**: czerwona — model z SZUKAJ LOST (L50 / L60), niebieska — BANK, biała — reszta (SZUKAJ, SZUKAJ+, RAZEM, ZESZYT).
- **Dotknięcie** (szybkie) modelu → statystyki (bank → ekran banku). **Przytrzymanie** (0,55 s, prośba użytkownika) → okienko
  „Usunąć … z MOJE?” z dużymi przyciskami **Nie** / **Tak, usuń** (dotknięcie obok = Nie; klik w ciągu 0,35 s po puszczeniu palca
  nie liczy się — puszczenie palca nie naciśnie „Tak”). Tak → jak 🗑 (`untrack`, bez drugiego pytania) i komunikat „↶ Przywróć”;
  bank → „Usunąć … z BANK? zniknie też z MOJE” (`bankDel`); RAZEM — usuwa z MOJE GRY RAZEM; model ZESZYTU — „usuwasz w ZESZYCIE”.
  Także wiersze ✔ ✖ ROZSTRZYGNIĘTE (model, który jest jeszcze w MOJE / BANK). Przesunięcie palca (przewijanie) nie pyta.
- **Legenda** zwinięta pod tabelą: jedna linijka „ℹ️ legenda” (prośba użytkownika — „usuń legendę albo zwiń”); rozwinięcie
  zapamiętane (`mtleg` w `moje_v1_fold`). Skrót T / H / C jest też w nagłówku ramki.
- **✔ ✖ ROZSTRZYGNIĘTE od ostatniego przejrzenia** (pod listą, żółta ramka): WIN i LOST z danych RAPORTU (`moje_v1_raport`) nowsze niż
  „✓ Przejrzane” (`moje_v1_raport_seen`, na tabelę T50 / T60 — jedno przejrzenie czyści we wszystkich zakładkach). TERAZ: wszystkie oprócz
  banków; LOST: LOST-y modeli podzakładki i WIN-y zaraz po LOST-cie; BANK: WIN-y wybranego banku. Dotknięcie → statystyki z podświetlonym
  cyklem (jak w RAPORCIE); model usunięty z MOJE — dopisek „usunięty”. Przycisk „✓ Przejrzane — wyczyść „rozstrzygnięte””.
- **RAPORT zostaje** (silnik bez zmian: `rpScan`, poprawki kodów 1.63.0) jako zwinięta ramka **📰 HISTORIA ZMIAN** pod tabelą na TERAZ
  (`T-rap2`, domyślnie zwinięta) — szczegóły kod po kodzie, przytrzymanie karty → model w jego zakładce, 🧹 wyczyść.

## 📊 Tabela: nazwa → statystyki, kratki → 📰 historia zmian modelu (1.67.1)
- Prośba użytkownika: historia zmian zostaje, ale ma się otwierać z tabeli — „model otwiera tylko kliknięcie na nazwę modelu, a kliknięcie
  na ostatnie oznaczenie w danym modelu (krok gry) niech przenosi do historii”.
- **Dotknięcie nazwy** (kratka z nazwą, oceną i literą Skarbka) → statystyki (bank → ekran banku; rozstrzygnięty → statystyki z podświetlonym
  cyklem, `rpOpen`). Litera Skarbka nadal otwiera dymek „dlaczego”.
- **Dotknięcie kratek kroków** (litera T / H / C, ✔, LOST, a także ✗ i puste kratki tego wiersza) → okienko od dołu
  **📰 <model> · historia zmian**: „teraz: …” (bank: krok i stan banku +3 / +5), pod spodem zmiany z RAPORTU tylko tego modelu — Nr kodu,
  kod, co się stało; najnowsze u góry, nowe (po „✓ Przejrzane”) w żółtej ramce, najwyżej 60 Nr. Bank: wpisy tego banku + WIN / LOST modelu;
  model bez banku: bez wpisów 🏦. Bez wpisów: „Bez zmian od Nr …”. Przyciski: **📊 Statystyki**, **📰 Cała historia** (TERAZ → rozwinięta
  📰 HISTORIA ZMIAN, przewinięta do karty modelu, karta miga), **Zamknij** (też dotknięcie obok).
- **Przytrzymanie** wiersza (także kratek) — bez zmian: „Usunąć … z MOJE?” Tak / Nie.
- Licznik użycia: `mtn:stat` (nazwa), `mth:hist` (kratki), `mthx:stat|all|x` (przyciski okienka).

## 📊 Tabela zawsze zwinięta — otwiera ją dopiero dotknięcie (1.76.1)
- Zgłoszenie użytkownika: na T50 tabela MOJE MODELE była rozwinięta od razu po wejściu na TERAZ, a po zjechaniu do niej startowały
  animacje zmian. Przyczyna: stan rozwinięcia był zapamiętany na stałe (`moje_v1_fold`, klucz `mt2-T` / `mt2-L` / `mt2-B`)
  i wspólny dla T50 i T60 — raz otwarta tabela była otwarta przy każdym następnym wejściu.
- Od 1.76.1 tabela 📊 (TERAZ, LOST, BANK) **zawsze startuje zwinięta**; otwiera ją dotknięcie. Otwarta zostaje, dopóki jesteś na tej
  samej zakładce i tabeli (T50 / T60) — także po nowych kodach, odświeżeniu ekranu i powrocie ze statystyk modelu. Zwija się po
  zmianie zakładki (TERAZ / LOST / BANK …), przełączeniu T50 ↔ T60, wyjściu z appki (appka w tle) i ponownym uruchomieniu.
- Stan tylko w pamięci (`MTOPEN`, klucz tabeli `t50T` …; sygnatura zakładka + tabela w `render`). Stare klucze `mt2-*`
  w `moje_v1_fold` zostają, ale nie są używane. ✨N i animacje zmian / wejść czekają, aż tabelę otworzysz.

## 🎯 Progresja: % szansy na obecnym kafelku — do k8, na k1–k3 też % wygranych na k1–k3 (1.76.0)
- Prośba użytkownika (po bankach 1.75.x): na kafelkach zwykłej progresji jedna liczba — szansa do k8; na k1–k3 kafelek przedzielony
  kreską, na dole % wygranych na krokach 1–3; od k4 już jedna liczba na całym kafelku. Procent na jednym kroku — nie (nic nie mówi).
- **U góry (od k4 — jedyna liczba)**: szansa na WIN od obecnego kroku do k8 = ile serii z historii modelu, które doszły do tego kroku
  (przegrały wcześniejsze), wygrało do k8. Ta sama liczba co w 🧭 Skarbku, zasada 3 (`trHist`: „z k… do k8 w historii: w/r serii”).
- **Na dole (tylko k1–k3)**: % wszystkich serii modelu wygranych na k1–k3 (cała historia, od k1) — na k1, k2 i k3 ta sama liczba
  (cecha modelu: jak często zamyka się tanio).
- Bledsza górna cyfra: od tego kroku w historii mniej niż 20 serii (próg Skarbka) — np. 100 z 8 serii nie jest pewne.
- Historia (`mtPcM`): modele MOJE (SZUKAJ / S+ / LOST) z silnika (`it.r.ev`), modele RAZEM z tabeli RAZEM (`trEv` — jak Skarbek;
  póki RAZEM się wczytuje — litera). Kafelki bez litery T / H / C (stan — kolor, jak w banku), cyfry białe na niebieskim, czarne na
  pomarańczowym i żółtym; jedna liczba 11 px. Tabele TERAZ i LOST. Legenda: „🎯 Progresja — % na obecnym kafelku”.
- Przykład (T60): P2629 k4 → **94** (33/35), P5070 k7 → **93** bledsza (13/14), TRÓJKA k7 → **80** bledsza (8/10),
  P277 k1 → **99** / **75**.

## 🔍 BANK: większe kafelki w tabeli BANK (1.75.4)
- Prośba użytkownika: kafelki w tabeli BANK trochę większe — modeli w banku jest zawsze mało.
- Tylko tabela BANK (`table.mt.mtb`; tabela TERAZ bez zmian): połówka wiersza banku z % ma 40 px (było 30), cyfry 11 px (było 8,5),
  ✗ 12 px. Kafelki szersze (ok. 18 px zamiast 15) — kolumna nazwy 27% (było 35%), LOST 8% (było 10%).
- Nazwa modelu w tabeli BANK łamie się po „·” (`<wbr>`), np. „S+60·x1x·” / „P3630” — cały numer modelu widać; ocena i litery
  Skarbka pod nazwą też mogą przejść do następnej linii.

## 🎨 BANK: ⏸ „czeka na koniec cyklu” bez obwódki (1.75.3)
- Prośba użytkownika: kafelek banku z % w stanie ⏸ `held` (bank przegrał swoje okno w tym cyklu, czeka na WIN / LOST modelu,
  dopiero w następnym cyklu gra kolejne okno) wygląda tak samo jak zwykłe „czeka” (`wait`): niebieskie tło, białe cyfry, bez
  obwódki. Różnicę widać w wierszu listy BANK („bank przegrał k… · model gra dalej bez banku · po WIN modelu bank gra k…”)
  i w statystykach modelu. Kafelki z literą (bez %) — bez zmian.

## 🎨 BANK: jednakowe kolory cyfr na kafelku, cieńsze cyfry (1.75.2)
- Pytanie użytkownika: dlaczego na jednych niebieskich kafelkach cyfry są niebieskie, a na innych białe. Niebieskie cyfry na ciemnym
  tle w niebieskiej obwódce miał stan ⏸ `held` (bank przegrał swoje okno w tym cyklu i czeka na koniec cyklu modelu), białe na
  pełnym niebieskim — zwykłe „czeka” (`wait`).
- Od 1.75.2 kafelek banku z % (`pc`): **niebieski — białe cyfry** (także ⏸ `held`: to samo niebieskie tło `#2c5d9e`, różni się
  tylko jasną obwódką), **pomarańczowy (gra teraz) — czarne**, **żółty (za chwilę) — czarne**; kreska w kolorze cyfr.
  Cyfry mniejsze i cieńsze: 8,5 px, grubość 700 (było 9,5 px, 900). Kafelki bez % (modele progresji, litery T / H / C) — bez zmian.

## 🎯 BANK: kafelek bez litery, kreska na pół — u góry do limitu, na dole okno (1.75.1)
- Prośba użytkownika (po zrzutach 1.75.0): litery usunąć, kafelek przedzielić kreską na pół; **u góry** szansa od obecnego kroku do
  końca limitu (+3 k9, +5 k10), **na dole** szansa w oknie, w którym bank jest (k1–3 / k4–6 / k7–9, przy +5 k1–5 / k6–10).
- Kafelek banku z liczbami nie ma litery T / H / C ani liczby wierszy przy H — stan pokazuje kolor (pomarańczowy gra teraz,
  żółty za chwilę, niebieski czeka, w obwódce ⏸ czeka na koniec cyklu modelu); za ile wierszy — znaczki przy nagłówku tabeli.
  Obie liczby tej samej wielkości, między nimi pozioma kreska (`.pcs b+b{border-top}`). Reszta jak w 1.75.0.

## 🎯 BANK: % szansy na obecnym kafelku — w oknie i do limitu (1.75.0)
- Prośba użytkownika: kolory kafelka zostają (T pomarańczowy, H żółty, C niebieski), a na **obecnym kafelku** ma być procent szansy.
  Najpierw tylko BANK (modele progresji — później, po obejrzeniu). Dla banku dwie liczby: szansa w **oknie**, w którym bank jest
  (+3: k1–3 / k4–6 / k7–9, +5: k1–5 / k6–10), i szansa **od tego kroku do limitu** (+3 k9, +5 k10).
- Liczby z `bankOf` — te same co w 📊 statystykach modelu, tabela „Szansa na zamknięcie banku (od teraz)”: u góry = `p1` (kolumna
  „szansa” okna; w bieżącym cyklu tylko cykle, w których model też przegrał już tyle zakładów), na dole = „łącznie” ostatniego okna
  do limitu (`steps[…].cum`). ⏸ Bank czeka (przegrał okno w tym cyklu) — liczby dla okna, które zagra po końcu cyklu modelu.
  W ostatnim oknie (k7–9 / k6–10) obie liczby są równe. Zaokrąglone do całych %, bez znaku %.
- Kafelek (`mtCellsA`, klasa `pc`): u góry mała litera T / H / C (H z liczbą wierszy obok: H₂), niżej szansa w oknie (pogrubiona),
  na dole do limitu. Połówka wiersza banku z liczbami ma 30 px (`tr.bp.bpc`, wcześniej 21 px). Działa w tabeli BANK i u gości
  BANK na tabeli TERAZ. Bez liczb: LOST banku, WIN, model bez zakończonych cykli. Legenda tabeli: „🎯 BANK — % na obecnym kafelku”.
- Przykład (T60, P2609): +3 ⏸ czeka, następne okno k4–6 → **74** / **93** (do k9); +5 k5 → **37** / **93** (do k10) — jak w statystykach.

## 🎯 Podświetlenie tylko do obecnego kafelka (1.74.1)
- Prośba użytkownika (po przykładzie z 1.74.0): podświetlenie wiersza ma iść tylko do ostatniego kafelka — tego z T / H / C (albo ✔,
  LOST) — a nie po pustych kratkach do kolumny LOST; przy przeskoku na następny krok podświetlenie sięga o kafelek dalej.
- Kratki za obecnym kafelkiem dostają klasę `po` (`mtCells`): ostatnia niepusta kratka k1…k(nc) w nowym **albo starym** stanie
  (przy rozbłysku liczy się dalszy z nich — np. TRÓJKA T na k7 → C na k8: podświetlenie do k8), kolumna LOST tylko gdy jest w niej LOST.
- Dotyczy obu podświetleń: ✨ rozbłysku zmiany (żółta ramka: nazwa + kratki do obecnego kafelka) i 🚪 wejścia z LOST / BANK (obrót
  kafelków po kolei od k1 do T / H, `--ai` tylko na tych kratkach). Kratki odwracane jak klocki (`fx`) — bez zmian. Model po LOST
  (✗ do limitu + LOST) świeci do kolumny LOST.

## 🚪 Tabela TERAZ: wejście modelu z LOST / BANK — kafelki obracają się po kolei (1.74.0)
- Prośba użytkownika: modele z LOST i BANK trafiają do tabeli TERAZ tylko na 🟨 ZA CHWILĘ i 🟧 GRAJ TERAZ (bez zmian: gdy grają teraz
  albo za 2–3 wiersze — BANK osobno okno +3 i +5; z C wychodzą z tabeli i widać je w tabelach swoich zakładek LOST / BANK). Przy wejściu mają mieć **inne podświetlenie niż zmiana modelu**: każdy kafelek obraca się po kolei do ostatniej kolumny.
- **Wejście** = gość (`gs`: wiersz z LOST albo BANK na tabeli TERAZ) pojawił się w wierszach od ostatniego pokazania tabeli (to samo
  „od kiedy” co ✨ rozbłysk, `mtFl` → `since`). Czas wejścia: `moje_v1_mtgs` = `{ "t60T": { uid[#okno]: ts } }` (tylko na tym urządzeniu,
  jak `mtfl` / `mtsn` — `GH_SKIP`). Gość, który na chwilę zniknął z wierszy (RAZEM przelicza się w tle po nowym kodzie), pamięta czas
  wejścia z Nr (`"t60T~"`): wraca przy tym samym Nr = to samo wejście, bez powtórki. Wyjście (C) i ponowne wejście po nowych kodach =
  nowe wejście.
- Wygląd (klasa `ap` na wierszu): kafelki k1 → … do obecnego kafelka (od 1.74.1; w 1.74.0 do LOST) obracają się wokół pionowej osi (`mtap`, 0,6 s) jeden po drugim co 0,12 s
  (`--ai`), nazwa modelu świeci 3 razy na niebiesko (`mtapm`). **Bez żółtej ramki** rozbłysku — wejście zastępuje rozbłysk w tym wierszu;
  żółta ramka / odwracanie kratek (1.70.0 / 1.71.0) zostają dla modeli, którym kody zmieniły historię.
- ✨N przy zwiniętej tabeli liczy także wejścia; animacja idzie przy pierwszym otwarciu tabeli (jak rozbłysk) i potem już się nie
  powtarza. Legenda tabeli: „Wejście”.

## ▶ do gry także dla modeli RAZEM — w ✅ ZAKOŃCZONE na TERAZ i w LOST (1.73.0)
- Prośba użytkownika: model po WIN ląduje w ✅ ZAKOŃCZONE; przycisk powrotu do puli ma być też dla RAZEM i dla LOST.
- Droga modelu (bez zmian): po pierwszym wyniku od dodania (WIN albo LOST k8) model jest w ✅ ZAKOŃCZONE (TERAZ, na dole) i nie ma go
  w tabeli 📊 (tylko w „rozstrzygniętych” do „✓ Przejrzane”). LOST → zakładka LOST do pierwszego WIN, potem ✅ ZAKOŃCZONE w LOST
  (i na TERAZ). **▶ do gry → 🟦 CZEKAJĄ (k1) / 🟨 ZA CHWILĘ / 🟧 GRAJ TERAZ** = wynik liczony od teraz: model wraca do puli (CZEKAJĄ,
  w tabeli C na swoim kroku, po triggerze H, potem T).
- Od 1.73.0 ▶ mają też **modele RAZEM** (np. TRÓJKA): ▶ ustawia `start` = ostatni Nr w MOJE GRY appki RAZEM (`t50razem_v1_moje` /
  `t60razem_v1_moje` — ta sama lista co w RAZEM), krok i stan z karty RAZEM. Wcześniej był tylko 🗑.
- LOST → ✅ ZAKOŃCZONE („WIN po LOST-cie”) pokazuje też modele RAZEM (LOST z tabeli RAZEM, potem WIN — `after`), z ▶. Podzakładka
  LOST (MOJE MODELE / SZUKAJ LOST) bez LOST-ów, ale z ZAKOŃCZONYMI, nie przeskakuje już sama na drugą.
- BANK: modele BANK nie kończą się — po WIN banku bank wraca na k1 (C) i czeka na swoje okno; zostają w BANK i w tabeli (bez ▶).

## 📰 Historia zmian: „Wyczyść” chowa na stałe, poprawka kodu tylko dla modeli, które zmieniła (1.72.1)
- Zgłoszenie użytkownika: wyczyszczona 📰 HISTORIA ZMIAN przy kolejnym otwarciu wracała („Raport przeliczony od Nr 15 419”).
  Przyczyna: odcisk kodów ZESZYTU (`fp.z`) zostawał stary, gdy RAPORT liczył się przed wczytaniem silnika ZESZYTU, a kodów przybyło — z
  nowym `fp.n` był przesunięty o dopisane kody. Następne liczenie brało to za poprawkę kodu ~300 Nr wcześniej, kasowało wpisy od tego Nr
  i dopisywało je od nowa (z nowym czasem: NOWE, znowu widoczne, znowu w „rozstrzygniętych”). Od 1.72.1 odcisk ZESZYTU ma własne `fp.zn`;
  stary odcisk bez `zn` jest pomijany (do najbliższego zapisu).
- **🧹 Wyczyść** i **✕** nie kasują wpisów, tylko chowają je w HISTORII ZMIAN (`moje_v1_raport_ukr`: `t50` / `t60` = `{n, ts}` całej
  tabeli, `u:<uid>` = jedna karta). Schowane = wpisy sprzed wyczyszczenia (wg czasu wpisu); pokazują się tylko nowe zmiany. Historia modelu
  zostaje w tabeli 📊 (dotknięcie kratek), a „📰 Cała historia” z okienka tabeli przywołuje kartę modelu (`p:<uid>`). Tabela i jej
  „rozstrzygnięte” — bez zmian (swój „✓ Przejrzane”).
- **Poprawka kodu** (kod zmieniony w środku ciągu — MOJE / RAZEM / ZESZYT — albo cofnięty i wpisany na nowo): wpisy od poprawionego Nr
  trafiają do kosza (`moje_v1_raport_kosz`), model liczy się od nowa i nowe wpisy są porównywane ze starymi:
  - **te same** → wracają stare wpisy (ten sam czas i id): bez NOWE, bez rozbłysku, wyczyszczone zostają schowane — model, któremu poprawka
    nic nie zmieniła, nie pojawia się;
  - **inne** → model „dotknięty poprawką”: zostaje jego aktualna historia, nieaktualne wpisy znikają, na karcie żółty znacznik
    „✎ poprawka kodu · nieaktualne: …” (na Nr poprawki), karta wraca w HISTORII ZMIAN (cała, także po wyczyszczeniu), w tabeli 📊 wiersz
    rozbłyska i kratki odwracają się na nowy stan;
  - modele liczone skrótem (RAZEM, ZESZYT, > 40 kodów) — porównanie WIN / LOST i stanu na koniec (krok, za ile gra, banki).
  - Na górze HISTORII: „✎ Poprawiony kod (od Nr X) zmienił N modeli …” (3 dni, tylko gdy coś zmienił; poprawka liczona na raty — RAZEM /
    ZESZYT wczytują się później — sumowana).
- Kosz czeka na model, który jeszcze się nie policzył (RAZEM / ZESZYT), najwyżej 2 dni.

## 📊 Tabela zwinięta jak pozostałe grupy, znaczek ✨ zmian (1.72.0)
- Prośba użytkownika: zakładka z tabelą ma być zamknięta i otwierać się na dotyk jak pozostałe.
- Tabela 📊 (TERAZ, LOST, BANK) domyślnie **zwinięta**; dotknięcie nagłówka rozwija / zwija, stan zapamiętany (`moje_v1_fold`, klucz
  `mt2-T` / `mt2-L` / `mt2-B` — nowy, więc po aktualizacji każda tabela startuje zwinięta).
- Na zwiniętej tabeli **✨N** (żółty, miga) = tyle modeli zmieniło się od ostatniego pokazania tabeli. Po rozwinięciu i pokazaniu tabeli na
  ekranie: rozbłysk i klocki, znaczek znika.

## 🔄 Tabela: rozbłysk ze starym stanem, potem kratki odwracają się jak klocki (1.71.0)
- **1.71.1 (zgłoszenie użytkownika: TRÓJKA T60 weszła na GRAJ TERAZ bez błysku):** modele RAZEM liczy ukryta ramka RAZEM chwilę po nowym
  kodzie. RAPORT (`rpScan`) zapisywał wtedy stary stan RAZEM z nowym Nr, więc prawdziwa zmiana (GRAJ, WIN, LOST TRÓJKI) nie trafiała do
  📰 historii ani do rozbłysku. Teraz model RAZEM jest liczony dopiero, gdy RAZEM jest gotowy na ten Nr (`rzReady`). Test: T60 kod 301 →
  „R60·TRÓJKA ✔ WIN k7” w historii i rozbłysk (wcześniej brak wpisu).
- Prośba użytkownika: animacja ma najpierw rozbłysnąć, a dopiero potem zmiana następuje w modelu — przejście jak klocek: stary stan się
  odwraca, a pokazuje się nowy.
- Przebieg (2,8 s, jedna animacja): wiersz miga 2 razy ze **starym** stanem kratek → kratki, które się zmieniły, obracają się (oś pozioma)
  — stara strona znika, nowa wychodzi (kolejne kratki wiersza z opóźnieniem 0,11 s) → wiersz jeszcze raz się rozjaśnia na nowym stanie.
  Kratki bez zmiany tylko migają. Zmienia się też kratka LOST (pusta → LOST).
- Stary stan = kratki tej tabeli z **ostatniego pokazania** (otwarta i widoczna na ekranie): `moje_v1_mtsn = { 't50T': { uid albo uid#3 / uid#5:
  [[klasa, treść] — 0 = LOST, 1… = k1…] } }`, zapisywane przy każdym narysowaniu widocznej tabeli; tylko w tym urządzeniu (`GH_SKIP`).
  Brak zapisu (pierwsze pokazanie, nowy model) — sam rozbłysk, bez klocków.
- Zanim tabela się pokaże (zwinięta, niżej na ekranie), zmienione kratki stoją na starym stanie; animacja rusza po pokazaniu. Ponowne
  rysowanie w trakcie nie przerywa obrotu (stary stan trzymany w pamięci na czas animacji, `--fld`). Po animacji — zwykłe kratki.

## ✨ Tabela: rozbłysk wiersza przy zmianie w historii modelu (1.70.0)
- Prośba użytkownika: jeżeli wpisane kody zmieniają w tabeli jakiś model (kolejny krok, ZA CHWILĘ, GRAJ TERAZ itd. — to, co widać w 📰 historii
  modelu), to przy otwarciu tabeli ten model ma rozbłysnąć.
- Rozbłyska wiersz modelu, któremu **od ostatniego pokazania tej tabeli** przybył wpis w 📰 historii zmian (RAPORT: ✗ kN → kN+1, 🟨 za N w.,
  🟧 GRAJ, ✔ WIN, ✖ LOST, wpisy banku). Bank: połówka +3 / +5 — jej wpisy `🏦+3` / `🏦+5` i koniec cyklu modelu (WIN / LOST); nazwa rozbłyska
  razem z połówką. ✔ ✖ ROZSTRZYGNIĘTE — wpis WIN / LOST nowszy niż ostatnie pokazanie.
- Rozbłysk = 4 błyski (~3 s: jaśniej + żółta obwódka kratek), startuje, gdy tabela jest **otwarta i widoczna na ekranie** (rozwinięcie grupy,
  przewinięcie do tabeli, otwarcie appki — `IntersectionObserver`); wtedy zmiany liczą się jako obejrzane. Ponowne rysowanie ekranu w trakcie
  nie przerywa błysku (`--fld` = ujemne opóźnienie animacji).
- Osobno dla każdej tabeli i zakładki (T50 / T60 × TERAZ / LOST / BANK): `moje_v1_mtfl = { 't50T': czas ostatniego pokazania, … }` — tylko
  w tym urządzeniu (bez wysyłki do `stan.json`, `GH_SKIP`). Pierwsze uruchomienie — bez rozbłysku starych zmian.
- Wiersz, który rozbłyska, nie chowa się w „+ N modeli na k1”. Co się zmieniło — dotknięcie kratek (📰 historia zmian modelu).

## 📊 Tabela BANK: wiersz +3 / +5, „C czeka” na kroku okna, LOST banku przy limicie (1.69.0)
- Prośba użytkownika (zrzut BANK +5): modele banku mają dwie gry, więc każdy wiersz jest przedzielony — **u góry wynik +3, na dole +5**;
  gdy bank +3 stoi (okno przegrane), a następny krok to k4 / k7 / k10, gra zatrzymuje się na k3 / k6 / k9 ze znakiem „czeka”;
  przegrana na limicie od razu = LOST, nie czekamy na krok wyżej i go nie liczymy.
- Tabela w zakładce BANK pokazuje **oba banki naraz** (tytuł „📊 BANK +3 / +5”, niezależnie od przełącznika +3 / +5 listy): jeden model = nazwa
  (na dwie połówki, pod nią ocena `G/O/X` i dwie litery Skarbka: +3, +5) i dwie połówki wiersza z kolumną **+3** (niebieska) / **+5** (fioletowa).
  Każda połówka ma swoje kroki, ramki zakładów, dotknięcie (📰 historia tego banku) i przytrzymanie kratki (zakład tego banku).
- **⏸ bank czeka** (okno przegrane w tym cyklu, `bState = held`): `C` w obwódce na **ostatnim przegranym kroku okna** — +3: k3 / k6, +5: k5 —
  a nie na następnym kroku; dalsze kratki puste. Przytrzymanie tej kratki = dopisanie zakładu na ten krok (Nr z oznaczeń modelu:
  krok banku − przeniesione kroki = krok modelu w tym cyklu).
- **✖ LOST banku** (`bankOf`: `BKL = {3: 9, 5: 10}`, pola `lost`, `bust`, `lo`): przegrany k9 / k10 → połówka ✗ do limitu i **LOST**, w liście BANK
  „✖ LOST banku k9 (limit) … po końcu cyklu modelu bank od k1”, w 📰 RAPORCIE wpis `🏦+3 ✖ LOST k9` (też w ✔ ✖ ROZSTRZYGNIĘTE). Po końcu cyklu
  modelu bank od k1 (CZEKAJĄ). Szanse banku liczone tylko do limitu; „Gdzie bank się zamykał” z udziałem LOST; bilans od Nr 1 z LOST-ami.
  Ocena BANK (9 pkt) bez zmian (liczy przekroczenia k9 / k10 jak dotąd). Skarbek: limit +3 k9, +5 k10 jak wcześniej (`TRBL = BKL`).
- Rozstrzygnięte w tabeli BANK: WIN / LOST obu banków, w kolumnie +3 / +5. TERAZ: bank, który gra teraz / za chwilę — jeden wiersz z 🏦+3 / +5 (jak dotąd).

## 📊 Tabela: ramki na krokach z zakładem, przytrzymanie kratki → zakład (1.68.0; zastępuje ramkę przy nazwie z 1.67.2)
- Prośba użytkownika: ramki na **krokach, które naprawdę dostały zakład**, plus ramka na kroku, który jest teraz do grania, gdy zapisałem
  na nim zakład; zapisany w 🧭 Skarbku — ramka **niebieska**, poza Skarbkiem — **biała** (motyw dzienny: ciemna). Przytrzymanie kratki kroku:
  obecny krok → „Dodać zakład?” (Dodaj zakład / Nie dodawaj), wcześniejszy krok z zakładem → „Usunąć zakład?” (Usuń zakład / Zostaw).
  Jedno dotknięcie kratki — 📰 historia zmian (jak w 1.67.1). Przytrzymanie **nazwy** — dalej „Usunąć z MOJE?”.
- **Ramka na kratce kroku k** = w bieżącym cyklu modelu jest zakład z krokiem k (`b.step`): ✗ — krok przegrany z zakładem, litera T / H / C —
  zakład zapisany i czeka na wynik, ✔ / LOST w ✔ ✖ ROZSTRZYGNIĘTE — zakład z tego zamkniętego cyklu. Kratka bez zakładu — bez ramki.
  Kilka zakładów na ten sam krok — liczy się ostatni (kolor i opis w `title`: Nr, kwota).
- Okno cyklu (`mtOd` / `mtBz`): zwykły model — wiersze po ostatnim zamkniętym cyklu (`r.ev`), model po LOST — po LOST-cie, RAZEM — po
  ostatnim cyklu z historii RAZEM (gdy wczytana; inaczej od startu gry w MOJE), bank — po ostatnim WIN / LOST banku, tylko zakłady tego banku
  (`b.bank`). Rozstrzygnięte: okno zamkniętego cyklu (`data-od` / `data-end`) — z `x.ci` (zwykły model) albo z wyników banku; ZESZYT i RAZEM
  bez okna — bez ramek.
- Kolor: Skarbek nie ma pola „skąd” w zakładzie (te same zakłady czytają appki SZUKAJ), więc MOJE zapamiętuje zapisy Skarbka osobno:
  `moje_v1_trzap` = `['t|wiersz|klucz']` (klucz = uid modelu, bank: `uid#b3` / `uid#b5`; najwyżej 500; jedzie w `stan.json`), dopisywane tylko,
  gdy zakład naprawdę się zapisał (`trzSave`: „✓ zagrałem” i 💰 w 🧭 SKARBKU). Zakłady sprzed 1.67.2 i spoza Skarbka — biała ramka.
- **Przytrzymanie kratki** (`mtLpK`, licznik `przytrz:krok`):
  - kratka w ramce → „Usunąć zakład …?” (Nr, krok, kwota, czy czeka na wynik, Skarbek / poza) → `delBet(x, 1)` (bez drugiego pytania;
    w dymku ↶ Przywróć);
  - obecny krok (T / H) bez zakładu → „Dodać zakład …?” z polem **postawione zł** (domyślnie stawka kroku: zwykły / LOST `ST[k-1]`,
    bank `bStake(k)`, RAZEM `r.stake`) → `saveBet` na wiersz gry modelu (`r.wz`) — ten sam zapis co 💰 (zakład widać w ZAKŁADACH i w SZUKAJ);
  - przegrany krok tego cyklu bez zakładu (SZUKAJ / S+ / LOST — Nr znany z `labOf`: `K = 7`, `A = k`) → „Dodać zakład?” z Nr tego wiersza
    („już rozegrany”) — dopisanie zakładu, który był, a nie został zapisany;
  - C (czeka na STEP / TRIGGER, bank czeka na koniec cyklu modelu) → dymek: Nr jeszcze nieznany; krok dalszy niż obecny → „jeszcze nie gra”;
    przegrany krok RAZEM / banku (Nr nieznany) → dymek „dodasz na ekranie modelu (💰)”; rozstrzygnięte — tylko usuwanie zakładu z ramki;
    ZESZYT — dymek (zakłady ZESZYTU w ZAKŁADY → 📓 ZESZYT).
- Okienko (`mtAsk`): dwa duże przyciski, dotknięcie obok = nie. Po przytrzymaniu przez 350 ms dotknięcia są blokowane (żeby puszczenie palca
  nie otworzyło historii).

## 📓 Zeszyt w statystykach modelu: przytrzymanie karty chowa progresje (1.76.2 + ZESZYT 1.36.0)
- Prośba użytkownika: w statystykach modelu (📓 Zeszyt — wszystkie gry / ten model) widać 📐 progresje od Claude (A k1, B k1…) — osobną grę;
  chowanie ich musi działać tu, bez cofania się do ZESZYTU.
- **Przytrzymanie karty** w ramce ZESZYTU w MOJE pokazuje / chowa progresje i zapisuje to w ZESZYCIE (`zeszyt_v1_prog_on`, wspólne dla T50 i T60);
  schowane w MOJE są schowane w ZESZYCIE i odwrotnie (otwarty ZESZYT przerysowuje się sam). Podpowiedź pod nagłówkiem ramki.
- Zwykłe dotknięcie karty w ramce nic nie robi (bez wpisu meczu), przewracanie — ◀ ▶. MOJE nie przelicza ekranu po tej zmianie
  (zdarzenie `storage` z kluczem `zeszyt_v1_prog_on` pomijane), więc ramka zostaje na oglądanej karcie.

## ⚠ Kody niezgodne z GitHub: baner „⬇ Weź kody z GitHub” (1.77.0)
- Problem użytkownika: MOJE na komputerze z nowym kluczem — ZESZYT T60 dostał wszystkie kody, T50 nie (opisy meczów tak). Przyczyna: na
  komputerze był wpisany inny kod T50 (Nr 15 706: tu 000, w GitHub 001), którego stary klucz już nie wysłał. Łączenie kodów: dłuższy ciąg wygrywa
  tylko, gdy drugi jest jego początkiem; różne kody po obu stronach = konflikt → zostają kody z tego urządzenia, a błąd był widać tylko w KODY.
- Od 1.77.0 przy konflikcie MOJE zapamiętuje go (`moje_v1_gh` → `konf`: tabela, Nr tu / w GitHub, pierwsza różnica) i pokazuje czerwony baner
  na TERAZ i w KODY: „⚠ Kody T50 na tym urządzeniu nie zgadzają się z GitHub … ⬇ Weź kody T50 z GitHub”.
- Przycisk bierze z GitHub **tylko kody tabel w konflikcie** (listy są już połączone), ustawia je jako bazę łączenia i od razu synchronizuje.
  Kody z tego urządzenia zostawia się jak dotąd: KODY → ☁ Wyślij teraz (pytanie mówi teraz wprost, że kody drugiego urządzenia w GitHub zostaną zastąpione).
- Baner znika po udanej synchronizacji (zgodne kody), „⬇ Przywróć z GitHub” i nowym kluczu.

## RAZEM: wszystkie kody STEP w starszych grach · „Od dodania” po LOST (1.77.1)
- Problem użytkownika (R60 BUST B0A, Zeszyt — wszystkie gry): „na każdej stronie inna ilość STEP-ów i TRIGGERÓW”. Bieżąca gra (z RAZEM) miała
  wszystkie kody STEP (SERIA ×3 → 3 kody) i TRIGGERA, a starsze gry tylko ostatni kod STEP (kolumna stanu „STEP ✓”).
- Od 1.77.1 starsze gry biorą kody STEP z łańcucha zakładu RAZEM (`A.chain(mi, i).step`), tak jak od 1.62.0 kody TRIGGERA. Kod, który jest
  ostatnim kodem STEP i zarazem pierwszym kodem TRIGGERA (silnik na to pozwala, np. B0A: 000 000 **000** → 000 = 0xx → xx0), ma jeden znaczek
  „STEP / TRIGGER” — także w bieżącej grze. Znaczki kroków, WIN i LOST bez zmian.
- Ekran modelu RAZEM: „Od dodania: ✖ LOST w Nr …” (wynik tamtego cyklu) + „tamten cykl zamknięty — teraz nowy cykl #N (od k1)”, gdy po LOST
  model gra już nowy cykl (przegrany k8 = LOST, potem od k1 — zasady tabeli BUST w RAZEM T60).

## Zeszyt — wszystkie gry: STEP / TRIGGER zawsze tak samo w każdej grze (1.77.2)
- Prośba użytkownika: „sprawdź, żeby na innych modelach też zawsze były odpowiednio widoczne STEP-y i TRIGGERY, a nie raz tak, raz inaczej”.
  Sprawdzone automatycznie każda gra (ostatnie ~700 wierszy) każdego modelu RAZEM T50 / T60 (wszystkie tabele i grupy) i modeli SZUKAJ / S+ / LOST w MOJE.
- Znaczniki STEP i TRIGGER w RAZEM biorą się teraz **tylko z silnika tabeli**, nie z dopasowania tekstu kolumny GRA:
  - tabele z łańcuchem zakładu (`A.chain`: T50 T1, T200, 2T · T60 TOP5, TOP7, BUST, TRÓJKA) — kody `step` i `trig` łańcucha każdej gry;
  - tabele bez łańcucha (T50 TRÓJKA, SLOT2 · T60 PIKOFF, MIX3) — okno etykiet jednego triggera (`trig#N` / `TRIGGER #N`) w kolumnach GRA i Stan
    (`rzKeys` — ten sam podział co `UT.keysAt` w RAZEM): wiersze STEP i TRIGGER tego okna.
  Gdy silnik nic nie daje, zostaje dawne odczytywanie tekstu.
- Kod, który jest jednocześnie **wierszem wyniku** starszej gry (✗ / WIN / LOST) i kodem STEP / TRIGGER następnej, ma **dwa znaczki**
  (wynik + STEP / TRIGGER) — wcześniej wynik zasłaniał STEP i gra miała raz 2, raz 1 kod STEP. Kod wspólny STEP i TRIGGER jednej gry — jeden
  znaczek „STEP / TRIGGER” (także w ostatniej grze).
- SZUKAJ / S+ / LOST: przy STEP-ie zakończonym serią (`step n/x`) znaczek STEP mają wszystkie kody serii, nie tylko ostatni (zeszyt modelu i bieżąca gra).
- Model z **innej grupy** tabeli RAZEM (np. R60 · BUST **P0C** z grupy BUST ODM, gdy w RAZEM wybrana grupa BUST, albo model ukryty filtrem
  „GRAĆ”) nie miał w MOJE zeszytu ani statystyk. MOJE woła go teraz przez `T60.inM(id, fn)` (RAZEM T60 2.21.0) — tabela na chwilę przełącza
  grupę i filtr, ekran RAZEM się nie zmienia.
- Razem z RAZEM T60 2.21.0: TOP5 / TOP7 — STEP to cała seria do progu (HIT… + pierwszy kod zbioru), a nie ostatni kod przed TRIGGEREM;
  BUST UKŁAD — oba kody wzoru STEP także wtedy, gdy pierwszy jest wierszem wyniku poprzedniej gry.
- Wynik sprawdzenia (kody 11.12): każdy model ma w każdej grze tyle samo STEP i TRIGGER (np. B0A 3 + 2, P0C 2 + 2, TOP7 M5 6 + 1,
  tabele bez łańcucha 0 + 1); jedyny wyjątek to STEP SZUKAJ / S+ o zmiennej długości serii (tak gra silnik).

## 📅 TYDZIEŃ i dziennik modeli (1.81.0)
- Prośba użytkownika: „jak najczytelniej na koniec tygodnia podsumować poprzedni tydzień … a także podejrzeć, jak potoczyły się losy modeli,
  z których zrezygnowałem w danym tygodniu” — na start dziennik i ekran TYDZIEŃ (plan na kolejny tydzień — osobny krok).
- **Dziennik** (`moje_v1_dz`): wpis ➕ gdy model trafia na listę, ➖ gdy z niej znika — MOJE GRY w SZUKAJ / SZUKAJ+ / SZUKAJ LOST, BANK
  (model przenoszony TERAZ ⇄ BANK nie jest ani dodany, ani usunięty), MOJE GRY w RAZEM T50 / T60, Modele ZESZYTU T50 / T60 (też Modele LOST).
  Wpis: `{u: uid modelu (jak w MOJE), z: 'd' | 'u', ts, n}` — `n` = liczba kodów tabeli: od niej liczy się pierwszy wynik po dodaniu / po usunięciu.
  Czas dodania: z listy (`t` modelu SZUKAJ / RAZEM, `t0` BANK, czas w id modelu ZESZYTU), Nr: `start` modelu (ZESZYT — Nr w tamtej chwili z dziennika kodów).
  Usunięcie: chwila, w której MOJE to zauważyło (w MOJE albo po otwarciu, gdy usunięto w innej appce), Nr = liczba kodów wtedy.
- MOJE porównuje listy przy każdym zebraniu modeli (`gather` → `dzSkan`) z tym, co znało (`moje_v1_dzznane`, osobno na każdym urządzeniu,
  nie jedzie w `stan.json`). Wpisy i opisy modeli (`moje_v1_dzdef` — żeby liczyć wynik także po usunięciu) jadą w `stan.json` i łączą się
  między urządzeniami jak inne listy; drugie urządzenie nie dopisuje tego samego (ostatni wpis modelu już jest ➕ / ➖).
- **Mignięcia**: model, który wrócił w ciągu 3 h po ➖, nie był usunięty (wpis ➖ znika — tak bywa przy łączeniu z innym urządzeniem);
  dodany i usunięty w ciągu 1 h — bez wpisów. Wpisy starsze niż pół roku wypadają.
- **Historia sprzed 1.81.0**: `dziennik.json` w repo stanu (np. `px5060/kody`) — odtworzony tymi samymi funkcjami (`dzZbior` + `dzKrok`)
  z każdej wersji `stan.json` od 29.10. Każde urządzenie wczytuje go raz, po pierwszej udanej synchronizacji (`moje_v1_dzimp`; brak pliku /
  błąd — próba za 12 h): dopisuje wpisy (bez powtórek), przyjmuje stan list z pliku i od razu dopisuje zmiany od zapisu pliku do teraz.
- **Wynik** (jak ✅ ZAKOŃCZONE i RAPORT): SZUKAJ / BANK — zdarzenia silnika `sim` (WIN na kroku, LOST = przegrany k8); ZESZYT — gry silnika
  ZESZYTU (WIN do limitu, LOST na kroku limitu; gra w toku już za limitem = LOST); RAZEM — `__MOJE.track` (krok z opisu: „K=8”, „k8”).
  Model tylko w dzienniku MOJE sam dociąga ramkę RAZEM / silnik ZESZYTU. Do czasu wczytania — „… liczę”.
- **Ekran 📅 TYDZIEŃ** (przycisk 📅 na górnym pasku): tydzień pn 00:00 – nd 24:00 czasu telefonu, ◀ ▶ (domyślnie: w poniedziałek poprzedni
  tydzień, inaczej bieżący), pod tytułem zakres Nr T50 / T60 z dziennika kodów.
  - liczby na górze: ➕ dodane · ➖ usunięte · saldo zakładów;
  - 💰 MOJE ZAKŁADY — zakłady zapisane w tym tygodniu (SZUKAJ, RAZEM, ZESZYT): ✔ ✖ ⏳, saldo, tydzień wcześniej;
  - ➕ DODANE — pierwszy wynik od dodania: ✔ WIN · ✖ LOST · ⏳ w grze, ile już usuniętych, tydzień wcześniej; lista: dzień, Nr, wynik;
  - ➖ USUNIĘTE — ostatni wynik przed usunięciem (od dodania): po WIN · po LOST · bez wyniku; 👻 co dalej — pierwszy wynik po usunięciu:
    ✔ WIN (wygrałby) · ✖ LOST (dobrze, że usunięty) · ⏳ w grze; lista z „➕ wrócił”, gdy model dodano znowu; tydzień wcześniej;
  - 👻 wszystkie usunięcia w dzienniku — pierwszy wynik po usunięciu (WIN / LOST / w grze);
  - 📆 dzień po dniu — ➕ ➖ modele i ✔ ✖ zakłady każdego dnia (dziś w ramce).
  Wiersz modelu, który jest w MOJE (albo model ZESZYTU z zakładami) — dotknięcie otwiera statystyki modelu.
- **Baner na TERAZ**: w niedzielę od 18:00 „📅 Koniec tygodnia — podsumuj”, w poniedziałek „📅 Podsumowanie zeszłego tygodnia” — znika po
  obejrzeniu tego tygodnia w TYDZIEŃ (`moje_v1_dzseen`, osobno na urządzeniu).

## 📅 TYDZIEŃ: modele tygodnia — ✅ nie usunięte i 🗑 usunięte, w każdej grupie WIN / LOST / w grze (1.81.1)
- Uwagi użytkownika: opisy „przed / po usunięciu” i „ostatni wynik przed usunięciem” były niejasne; bez 💰 MOJE ZAKŁADY i 📆 dzień po dniu.
  Liczą się **modele z tego tygodnia** — dodane w nim i dodane wcześniej (np. w zeszłym tygodniu) — w dwóch grupach: **nie usunięte** i
  **usunięte w tym tygodniu**, w każdej: ile wygrało, ile przegrało, ile jest jeszcze w grze.
- Model tygodnia = był na liście w poniedziałek 00:00 albo został dodany w tym tygodniu (stan na poniedziałek z dziennika: ostatni wpis
  przed poniedziałkiem ➕ = był; bez wpisów przed — był, gdy pierwszy późniejszy wpis to ➖ albo model jest na liście teraz).
  **Usunięty w tym tygodniu** = ostatni wpis modelu w tym tygodniu to ➖ (usunięty i dodany znowu w tym samym tygodniu — nie usunięty).
- **Los** = pierwszy wynik od początku gry w tym tygodniu: model dodany w tygodniu — od dodania (Nr wpisu ➕), dodany wcześniej — od
  poniedziałku (Nr w poniedziałek 00:00: dziennik kodów, a gdy jest za krótki — Nr wpisów dziennika modeli). ✔ WIN albo ✖ LOST (przegrany
  ostatni krok: k8, limit ZESZYTU / banku); ⏳ **w grze** = do teraz ani WIN, ani LOST. Wynik, który przyszedł już po tym tygodniu (gdy
  oglądasz starszy tydzień), ma dopisek „· już po tym tygodniu”.
- Ekran od góry: ➕ dodane · ✅ nie usunięte · 🗑 usunięte (+ tydzień wcześniej), jedno zdanie, co to „los”, potem dwie karty:
  - ✅ **NIE USUNIĘTE** — ✔ WIN · ✖ LOST · ⏳ w grze, pod spodem zwinięte listy „➕ dodane w tygodniu” i „dodane wcześniej” (każda ze swoimi
    liczbami); wiersz: „dodany pt 11.12 → ✔ WIN k3 (Nr 15 757)”, na górze LOST, potem WIN, potem w grze; „usunięty później (…)”, gdy
    usunięto go w następnym tygodniu;
  - 🗑 **USUNIĘTE** — te same liczby i ile wyników przyszło **już po usunięciu** (✔ WIN — wygrałby, gdyby został; ✖ LOST — dobrze, że usunięty);
    listy jak wyżej; wiersz: „dodany … · usunięty … → ✔ WIN k3 (Nr …) — już po usunięciu” albo „— zanim usunąłeś”.
- Usunięte z ekranu: 💰 MOJE ZAKŁADY, 📆 dzień po dniu, „ostatni wynik przed usunięciem”, „👻 co dalej”, „wszystkie usunięcia w dzienniku”.

## 📅 TYDZIEŃ: 💰 kwoty „gdybyś grał wszystkie” (1.81.2)
- Prośba użytkownika: kwoty — co by było, gdyby grał wszystkie modele dodane i nie usunięte, a dla podglądu także usunięte.
- Każdy model = **jedna gra: ta z losu** (pierwszy WIN / LOST od poniedziałku albo od dodania), liczona tak, jakby grać ją od k1:
  stawki 8 · 8 · 16 · 32 · 64 · 128 · 256 · 512 … (każdy krok ×2 — jak w MOJE i ZESZYCIE), kurs 3. WIN na kroku k = 3 × stawka k − suma
  stawek k1…k (k1 +16, k2 +8, k3 +16, k4 +32 …); LOST = cała progresja do kroku limitu (k8 −1024, k9 −2048, k10 −4096).
  RAZEM: kwota z tabeli RAZEM, gdy ją podaje („✓ WIN K=8 +1032zł”, „k8 512 zł BUST -1024”), inaczej ten sam wzór z kroku.
- ⏳ w grze: osobno **przegrane dotąd kroki** tej gry (SZUKAJ / BANK — przegrane kroki silnika, ZESZYT — krok gry w toku, RAZEM — krok z karty
  modelu, gdy jest w MOJE), bez wliczania do sumy (gra trwa); wiersz: „⏳ w grze (k4, dotąd −32 zł)”.
- Gdzie: ramka pod liczbami na górze (✅ nie usunięte · 🗑 usunięte, + tydzień wcześniej), w kartach („💰 gdybyś grał wszystkie” / „💰 gdybyś
  grał je dalej”: suma, ✔ WIN +, ✖ LOST −, ⏳ w grze dotąd −), w nagłówkach list i przy każdym wierszu („✔ WIN k3 (Nr 15 757) · +16 zł”).
- RAZEM (wynik modelu po usunięciu i w tygodniu): MIX3 / 2-SLOT oddają też wiersze bez wyniku („START za 4 WIN”, „K>8 — bez zakładu”) —
  dziennik bierze tylko wiersze z wynikiem (✓ / ✗ / BUST / LOSS / „zł WIN”).

## 📅 TYDZIEŃ: listy ✖ LOST / ✔ WIN / ⏳ w grze i ile w MOJE, ile w ZESZYCIE (1.81.3)
- Uwagi użytkownika: oznaczyć, które modele skończyły się LOST (tak jak WIN i nie zakończone); „✅ 68” wyglądało na 68 modeli w samym MOJE.
- Listy w kartach ✅ NIE USUNIĘTE i 🗑 USUNIĘTE są teraz **wg losu**: „✖ LOST · n · kwota” (rozwinięta od razu), „✔ WIN · n · kwota”,
  „⏳ w grze · n · dotąd −x zł” (zwinięte; „… liczę”, gdy RAZEM / ZESZYT jeszcze się wczytuje). Pusta lista — sam napis „✖ LOST · 0”.
  Fold: `tyd_aL`, `tyd_aW`, `tyd_aG`, `tyd_aQ`, `tyd_uL` … (stare `tyd_an` / `tyd_aw` / `tyd_un` / `tyd_uw` już nieużywane).
- Każdy wiersz ma **wynik po prawej** (✖ LOST / ✔ WIN / ⏳); w opisie „**➕ dodany pt 11.12**” (dodany w tym tygodniu, pogrubione) albo
  „dodany wcześniej (nd 29.11)”, dalej los jak w 1.81.1 / 1.81.2.
- Podział „dodane w tygodniu / dodane wcześniej” zostaje jako liczby pod listami: „➕ dodane w tygodniu 31: ✔ 15 · ✖ 0 · ⏳ 16 · +472 zł”.
- **Ile w MOJE, ile w ZESZYCIE**: pod liczbami na górze „✅ nie usunięte: w MOJE 53 (T50 23 · T60 30) · w ZESZYCIE 15 (T50 9 · T60 6)”,
  w karcie 🗑 — to samo dla usuniętych. MOJE = SZUKAJ / SZUKAJ+ / SZUKAJ LOST, BANK i RAZEM (te same modele, co w MOJE); ZESZYT = modele ZESZYTU.

## 📅 TYDZIEŃ: osobno T50 i T60, ⏳ w grze jako tabela 📊 (1.81.4)
- Uwagi użytkownika: modele „w grze” pokazywać tabelą jak w 📊 MOJE MODELE; raport rozdzielić na T50 i T60.
- **T50 / T60**: pod nawigacją tygodnia przełącznik jak na innych ekranach MOJE (`data-only` → ten sam wybór tabeli `only` co TERAZ / LOST /
  BANK / ZAKŁADY; liczba = modele tygodnia tej tabeli). Wszystkie liczby, 💰, „tydzień wcześniej”, listy i Nr kodów tygodnia — tylko wybranej tabeli.
  „Ile w MOJE / w ZESZYCIE” bez nawiasu z tabelami (jedna tabela).
- **⏳ w grze** (rozwinięte od razu, fold `tyd_aG` / `tyd_uG`): tabela jak 📊 MOJE MODELE — kolumny k1…k8 (ZESZYT do limitu, najwyżej k12)
  i LOST; ✗ przegrane kroki bieżącej gry, na obecnym kroku T (gra na następnym wierszu) / H (za 2–3 wiersze) / C (czeka); % na kafelku jak
  w 📊 (szansa do k8 / k1–3). Wiersz SZUKAJ / BANK / RAZEM = `mtIt` (te same litery oceny i Skarbka pod nazwą, nazwa: czerwona LOST,
  niebieska BANK); ZESZYT — krok i Nr z `zzModel(…).teraz`. Pod nazwą: 🗑 dzień usunięcia, ➕ (dodany w tygodniu), dzień dodania, dotąd przegrane zł.
  Kolejność: T, H (najbliższy), C — od najwyższego kroku. Dotknięcie nazwy — statystyki (ZESZYT: ekran modelu ZESZYTU, gdy jest w ZAKŁADACH),
  kratek — 📰 historia; przytrzymanie — jak w 📊 (usuń z MOJE). Model usunięty z MOJE (🗑) — stan liczony z jego opisu w dzienniku, bez dotknięć;
  RAZEM usunięty z MOJE i ZESZYT, który się wczytuje — pod tabelą zwykłym wierszem jak dotąd.

## 📅 TYDZIEŃ: 👻 usunięte wcześniej, jeszcze w grze (1.81.5)
- Uwaga użytkownika: patrząc tylko na usunięte w tym tygodniu, tracimy z oczu modele usunięte wcześniej, których gra trwała jeszcze w tym tygodniu.
- Trzecia karta **👻 USUNIĘTE WCZEŚNIEJ** (pod 🗑): model usunięty przed poniedziałkiem (ostatni wpis przed poniedziałkiem = ➖, nie dodany
  znowu w tym tygodniu), którego **los z tygodnia usunięcia** (gra od dodania, gdy dodany w tamtym tygodniu, inaczej od poniedziałku tamtego
  tygodnia — tak jak w karcie 🗑) nie miał wyniku przed tym poniedziałkiem. Śledzony tydzień po tygodniu, aż przyjdzie WIN albo LOST
  (model z „⏳ w grze” w 🗑 tygodnia N jest w 👻 tygodnia N+1 i dalej; sprawdzone: 11 z 🗑 7–13.12 = 11 w 👻 14–20.12 usuniętych 7–13.12).
- W karcie: ile w MOJE / w ZESZYCIE, ✔ WIN · ✖ LOST · ⏳ w grze, 💰 „gdybyś grał je dalej”, „✔ WIN — wygrałby, gdyby został / ✖ LOST — dobrze,
  że usunięty”, listy wg losu (✖ LOST rozwinięta, ✔ WIN, ⏳ w grze — tabela 📊; fold `tyd_gL` / `tyd_gW` / `tyd_gG`); wiersz: „dodany … · usunięty … → los”.
  Na górze: „👻 usunięte wcześniej, jeszcze w grze w poniedziałek: n” i kwota w ramce 💰; liczba na przełączniku T50 / T60 = modele tygodnia + 👻.
- Tydzień wcześniej (porównanie) bez 👻. Czas: ok. 35 ms pierwszy raz, potem ok. 15 ms.

## 📅 TYDZIEŃ: karty i listy zwinięte przy każdym otwarciu (1.81.6)
- Prośba użytkownika: zakładki raportu mają się zwijać i przy otwarciu być zwinięte.
- Karty ✅ NIE USUNIĘTE / 🗑 USUNIĘTE / 👻 USUNIĘTE WCZEŚNIEJ to `<details class="sec">`; w nagłówku zwiniętej karty: liczba modeli i „✔ n ✖ n ⏳ n · kwota”.
  Ramka objaśnień — zwinięta „ℹ️ Jak czytać raport”. Listy ✖ LOST / ✔ WIN / ⏳ w grze w kartach — też zwinięte.
- Stan zwinięcia tylko w pamięci (`TYF`, atrybut `data-tyf`, bez zapisu w telefonie i bez `FOLD`): rozwinięte zostaje w trakcie oglądania
  (przerysowanie co 30 s, ◀ ▶, T50 / T60, powrót ze statystyk modelu), a każde otwarcie raportu przyciskiem 📅 albo banerem — wszystko zwinięte.

## 📅 TYDZIEŃ: „ℹ️ Jak czytać raport” na dole, mały zwinięty pasek (1.81.7)
- Prośba użytkownika: objaśnienia zwinąć i dać na samym dole w mniejszym pasku.
- Ramka objaśnień nie stoi już pod 💰 „Gdybyś grał wszystkie”, tylko na samym końcu raportu (pod kartą 👻 USUNIĘTE WCZEŚNIEJ):
  `<details class="tyinfo">` — cienka obwódka, mniejsza czcionka (12 px), szary tekst; zwinięta przy każdym otwarciu raportu (`tyd_info` w `TYF`).
- Dawna osobna linijka na dole („wiersz modelu, który jest w MOJE — dotknij: statystyki”) weszła do tego paska.

## 📅 TYDZIEŃ: dotknięcie modelu → statystyki, tak samo SZUKAJ i ZESZYT (1.81.8)
- Prośba użytkownika: modele ZESZYTU w raporcie po dotknięciu nie otwierały statystyk (a SZUKAJ tak) — ujednolicić.
- Przyczyna: ekran modelu ZESZYTU (`zzm`) był tylko dla modeli z zapisanym zakładem (`zitems`); większość modeli z list ZESZYTU nie ma zakładów.
- `zzPseudo(uid)`: model ZESZYTU bez zakładów — opis z listy ZESZYTU, a usuniętego z dziennika (`DZDK`) — dostaje ten sam ekran `zzm`:
  „Teraz” z silnika ZESZYTU (krok · kwota 8 · 8 · 16 … · Nr · za ile w. · strona / wiersz albo „czeka na pustą …”), 📊 statystyki (`zzStat`)
  i pełne statystyki z SZUKAJ W ZESZYCIE, 📓 Zeszyt — ten model; bez formularza zakładu i bez 💰 historii zakładów (dopisek: zakład zapisujesz w ZESZYCIE;
  przy usuniętym: „🗑 Model usunięty z listy ZESZYTU — statystyki liczę dalej”).
- Model SZUKAJ usunięty z MOJE: ekran `dzm` — pełne statystyki jak w TERAZ (`modelPelne(it, true)`, jak w OCENACH / ZAKŁADACH), „← wróć do raportu”.
- `dzGo(u, d)` — jedno miejsce, które decyduje o dotknięciu w raporcie (wiersze list i tabela ⏳ w grze): ZESZYT → `zzm`, w MOJE → `model`,
  SZUKAJ usunięty → `dzm`, RAZEM usunięty z MOJE → komunikat „statystyki w RAZEM” (MOJE go nie liczy). W tabeli: nazwa — statystyki,
  kratki kroków — 📰 historia zmian (też dla ZESZYTU i usuniętych). Powrót z ekranu modelu — do raportu, rozwinięte karty zostają.
- Sprawdzone (stan z telefonu): T50 i T60, ten i poprzedni tydzień — każdy model ZESZYTU i każdy usunięty SZUKAJ się otwiera; liczby na ekranie
  modelu ZESZYTU = SZUKAJ W ZESZYCIE (np. Z60 1xx 7·17·27 ×2 k10: 72 gry, 70 WIN, 2 LOST, +7840 zł).

## Model po LOST-cie — czerwona ramka i tło, jak fioletowe (1.81.9)
- Prośba użytkownika: modele po LOST-cie („czerwone”) mają mieć zabarwienie czerwone, „jak przez czerwony filtr”, tak jak fioletowe 🟣.
- `plo(it)` — model od LOST-u bez WIN (`it.inBust` albo `r.sinceB === 0`; to samo, co kieruje go do zakładki LOST) → klasa `.plo`:
  ramka 2 px `#c0392b` i czerwone tło (`rgba(214,48,39,.17)`), jak `.fio`. Fioletowy wygrywa (CSS `.fio` po `.plo`).
- Gdzie: karty (`.mc`), wiersze TERAZ / LOST (`.rw`, obok biało-czerwonej ramki `abust`), wiersze BANK, tabela 📊 (komórka nazwy, `mtPlo(o)`;
  z czerwonym paskiem `pl` — oba), 📅 TYDZIEŃ (tabela ⏳ w grze, też modele usunięte). Bez ZESZYTU (MOJE nie oznacza tam LOST-u).
- Kolor nazwy bez zmian (czerwona nazwa = SZUKAJ LOST, niebieska = BANK). Legenda tabeli i POMOC (zakładka LOST) — dopisek.
