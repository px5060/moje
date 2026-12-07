# OPTYMALIZATOR — przegląd użycia appki MOJE

Prośba użytkownika (1.66.0): „agent, który podgląda, jak gram w appce, z czego korzystam, a z czego nie, i na bieżąco ją optymalizuje,
żeby była jak najczytelniejsza do grania”. Zaczynamy od MOJE (tam użytkownik zagląda najczęściej); później ten sam sposób można
przenieść do RAZEM 50 / 60, ZESZYTU i SZUKAJ.

Agent nie patrzy na ekran na żywo. Appka sama zbiera dane w telefonie, a przegląd robi się **na prośbę użytkownika** w Claude Code
(„przegląd appki”, „co poprawić w MOJE”, „odpowiedz na uwagi”) — decyzja użytkownika z 2026-12-07: bez zadania cyklicznego, przegląd
w rozmowie, pod jego okiem. Zmiany wchodzą do appki dopiero po słowie **„scal”**. Zapis `uwagi.json` prosto na `main` repo `kody`
— za zgodą użytkownika (2026-12-07), w sesji, w której o przegląd poprosił.

## Skąd dane

| Co | Gdzie | Opis |
|---|---|---|
| Licznik użycia | `px5060/kody` → `stan.json` → `storage.moje_v1_uz` | na urządzenie: dni (ostatnie 28) → `e` dotknięcia `ekran\|akcja`, `s` sekundy na ekranie, `n` otwarcia; `ost` = ostatnie użycie każdej akcji |
| Uwagi do appki | `stan.json` → `storage.moje_v1_uwagi` | `[{id, t, ekr, kon, tx, ver}]` — tekst (często mówiony, bez interpunkcji), ekran i kontekst (tabela, model) |
| Odpowiedzi Claude | `px5060/kody` → `uwagi.json` | MOJE pokazuje je w oknie 💬 (żółta liczba = nowe) |
| Zasady appki | `RULES.md` (sekcje MOJE) | co appka robi i dlaczego — przed każdą zmianą |
| Wcześniejsze przeglądy | `OPTYMALIZATOR_DZIENNIK.md` | co zmieniono i jakie były liczby przed zmianą |

Zestawienie: `python3 uzycie.py --stan ../kody/stan.json` (czas na ekranach, najczęstsze akcje, przejścia między zakładkami,
nieużyte zakładki i akcje, uwagi ze statusem odpowiedzi).

Jak czytać klucze licznika (`ekran|akcja`):
- `nav:zak` — dolny pasek (zakładka ZAKŁADY); `teraz|nav:zak` = przejście z TERAZ do ZAKŁADÓW.
- `app:R50` — górny pasek aplikacji (pierwsze dotknięcie powiększa, drugie otwiera — liczą się oba); `app:uwBtn` = 💬.
- `trsv`, `ocm`, `zzsave`… — nazwa atrybutu `data-…` akcji (bez wartości). `grep -n "data-trsv" moje_template.html` pokazuje przycisk.
  Wartość jest dopisana tylko, gdy jest słowem (np. `mwid:z`, `only:t60`, `go:zak`).
- `button:Tekst`, `summary:Tekst`, `#id` — przyciski bez `data-…`, rozwijane grupy, pola; cyfry zamienione na `#`.
- `przytrz:…` — przytrzymanie (kafelek modelu, nagłówek grupy, wpis RAPORTU).
- Czas `s` liczy się co 10 s, tylko gdy MOJE jest na wierzchu; `uwagi` = czas w oknie 💬.

## Przegląd krok po kroku

1. Pobierz świeże dane: `px5060/kody` i `px5060/moje` (gałąź robocza od `origin/main`).
2. `python3 uzycie.py --stan ../kody/stan.json` i przeczytaj `OPTYMALIZATOR_DZIENNIK.md`.
3. **Uwagi najpierw** — to głos użytkownika i one mają pierwszeństwo przed licznikiem. Każda uwaga bez odpowiedzi dostaje status.
4. Licznik: co jest używane najczęściej (powinno być najbliżej, największe, bez przewijania), jakie ścieżki się powtarzają
   (np. TERAZ → ZAKŁADY → model — skrót?), czego nie używa (schować głębiej), gdzie spędza czas.
5. Sprawdź skutki poprzedniego przeglądu (dziennik: liczby przed → teraz). Zmiana, która nie pomogła — zaproponuj cofnięcie.
6. Wybierz **najwyżej 3 zmiany**. Każda: co, dlaczego (liczby z licznika albo cytat uwagi), jak cofnąć.
7. Zrób je w `moje_template.html` → `python3 build.py` → test Playwright (brak błędów JS, ekran z danymi) → podbij `APP_VER`
   → wpis w `RULES.md` → wpis w `OPTYMALIZATOR_DZIENNIK.md` (data, wersja, zmiany, liczby przed).
8. PR do `px5060/moje` z raportem po polsku (co widać w liczniku, odpowiedzi na uwagi, zmiany). **Nie scalać** — tylko po „scal”.
9. Odpowiedzi do `kody/uwagi.json` (format niżej): `przeglad` = 2–4 zdania o tygodniu + link do PR; każda uwaga — status.

## Twarde zasady

- **Tylko wygląd i wygoda**: kolejność, co na wierzchu, skróty, domyślne ustawienia, zwijanie, rozmiar i czytelność napisów.
  Nie zmieniać silników, obliczeń, stawek, Nr wierszy, zasad Skarbka, ocen ani tego, co appka zapisuje.
- **Nic nie usuwać.** Rzadko używane chować (zwinięte, „⋯ więcej”), zawsze z widoczną drogą powrotu.
- **Mało zmian naraz** (najwyżej 3 na przegląd), żeby nie psuć nawyków przy grze. Tego, co zmieniono w ostatnich 2 tygodniach,
  nie przestawiać znowu — chyba że użytkownik prosi albo uwaga mówi, że przeszkadza.
- **Szukanie modeli użytkownik często zleca Claude w rozmowie** — mało dotknięć 🔎 / OCEN w appce nie znaczy, że są zbędne.
  Nie chować ich bez pytania.
- **Za mało danych** (licznik < 3 dni z otwarciami albo < 100 dotknięć) → tylko odpowiedzi na uwagi, bez zmian w układzie.
- Uwaga niejasna → status `pytanie` i krótkie pytanie w `tx` (użytkownik odpowie nową uwagą, też głosem).
- Napisy po polsku, prosto, bez żargonu; na ekranie „LOST” zamiast „BUST” (patrz `RULES.md`).
- Zmiana w appce = PR; scalanie wyłącznie po słowie „scal” od użytkownika.

## `uwagi.json` (repo `px5060/kody`)

```json
{
  "przeglad": { "t": "2026-12-14T19:00:00Z", "tx": "Tydzień: 9 dni z MOJE, najczęściej TERAZ → ZAKŁADY (41×)…", "pr": "https://github.com/px5060/moje/pull/…" },
  "odpowiedzi": {
    "<id uwagi>": { "st": "zrobione", "tx": "ZAKŁADY są teraz od razu pod polem kodu.", "ver": "1.67.0", "t": "2026-12-14T19:00:00Z" }
  }
}
```

`st`: `przeczytana` · `w planie` · `zrobione` · `nie teraz` · `pytanie`. `t` — czas odpowiedzi (ISO); MOJE liczy jako nowe to,
co ma `t` późniejsze niż ostatnie zamknięcie okna 💬. Starych odpowiedzi nie kasować (zostają przy uwagach). Plik pobiera MOJE
(ten sam klucz co `stan.json`, co najmniej co 30 min i przy otwarciu okna 💬).
