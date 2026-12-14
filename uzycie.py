#!/usr/bin/env python3
"""Zestawienie użycia appki MOJE — dla przeglądu appki (OPTYMALIZATOR.md).

Czyta stan.json (repo z kodami, np. px5060/kody): storage.moje_v1_uz (licznik użycia, 1.66.0) i storage.moje_v1_uwagi (💬 uwagi do appki),
opcjonalnie uwagi.json (odpowiedzi Claude). Porównuje z akcjami w moje_template.html i pokazuje, czego nie użyto.

Uruchom:  python3 uzycie.py [--stan ../kody/stan.json] [--odp ../kody/uwagi.json] [--dni 7] [--json]
"""
import argparse, json, pathlib, re, sys, datetime as dt
from collections import Counter, defaultdict

HERE = pathlib.Path(__file__).resolve().parent
EKR = {'teraz': 'TERAZ', 'bust': 'LOST', 'zak': 'ZAKŁADY', 'bank': 'BANK', 'ocen': 'OCENY', 'dane': 'KODY', 'pom': 'POMOC', 'model': 'ekran modelu',
       'bankm': 'model BANK', 'ocm': 'ocena modelu', 'zakm': 'ZAKŁADY · model', 'zzm': 'model ZESZYTU', 'uwagi': '💬 uwagi', 'tydz': '📅 TYDZIEŃ'}


def jload(s, d):
    try:
        v = json.loads(s) if isinstance(s, str) else s
        return v if v is not None else d
    except Exception:
        return d


def czas(s):
    s = int(s)
    return f'{s // 3600} h {s % 3600 // 60:02d} min' if s >= 3600 else f'{max(1, round(s / 60))} min' if s else '0'


def akcje_w_kodzie(tpl):
    """Akcje, które appka obsługuje: nazwy data-… z obsługi kliknięć (q('[data-x]')) i zakładki dolnego paska."""
    t = tpl.read_text()
    data = sorted(set(re.findall(r"q\('\[data-([a-z0-9]+)\]'\)", t)))
    nav = re.findall(r'<button data-v="([a-z]+)"', t)
    return data, nav


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--stan', default=str(HERE.parent / 'kody' / 'stan.json'))
    ap.add_argument('--odp', default=None, help='uwagi.json z odpowiedziami (domyślnie obok stan.json)')
    ap.add_argument('--dni', type=int, default=7, help='okres „ostatnio” (dni), domyślnie 7; drugi okres to cały licznik (do 28 dni)')
    ap.add_argument('--szablon', default=str(HERE / 'moje_template.html'))
    ap.add_argument('--json', action='store_true', help='surowe zestawienie jako JSON')
    a = ap.parse_args()

    stan = json.loads(pathlib.Path(a.stan).read_text())
    st = stan.get('storage') or {}
    uz = jload(st.get('moje_v1_uz'), {})
    uw = jload(st.get('moje_v1_uwagi'), [])
    odp_p = pathlib.Path(a.odp) if a.odp else pathlib.Path(a.stan).with_name('uwagi.json')
    odp = jload(odp_p.read_text(), {}) if odp_p.exists() else {}
    O = odp.get('odpowiedzi') or {}

    print(f"stan.json: MOJE {stan.get('wersja')} · zapisano {stan.get('zapisano')} · urządzenie {(stan.get('urzadzenie') or {}).get('nazwa')}")
    if not uz:
        print('\nLicznik użycia: brak danych (MOJE < 1.66.0 albo licznik jeszcze nic nie wysłał).')

    dzis = dt.date.today()
    od_ost = (dzis - dt.timedelta(days=a.dni - 1)).isoformat()
    E_all, E_ost, S_all, S_ost, OST = Counter(), Counter(), Counter(), Counter(), {}
    dni_all, dni_ost, otw = set(), set(), Counter()
    for dev, m in uz.items():
        if not isinstance(m, dict):
            continue
        d = m.get('d') or {}
        print(f"\nUrządzenie {dev} ({m.get('nazwa')}) · licznik od {m.get('od')} · MOJE {m.get('ver')} · dni z danymi: {len(d)}")
        for k, v in (m.get('ost') or {}).items():
            OST[k] = max(OST.get(k, ''), v)
        for day, x in d.items():
            dni_all.add(day); otw[day] += x.get('n', 0)
            E_all.update(x.get('e') or {}); S_all.update(x.get('s') or {})
            if day >= od_ost:
                dni_ost.add(day); E_ost.update(x.get('e') or {}); S_ost.update(x.get('s') or {})

    if uz:
        print(f"\n== Okres: ostatnie {a.dni} dni (od {od_ost}): {len(dni_ost)} dni z danymi, {sum(E_ost.values())} dotknięć, "
              f"{sum(otw[d] for d in dni_ost)} otwarć · cały licznik: {len(dni_all)} dni, {sum(E_all.values())} dotknięć")
        print('\n== Czas na ekranach (ostatnio | cały licznik)')
        for k, s in S_all.most_common():
            print(f"  {EKR.get(k, k):18} {czas(S_ost.get(k, 0)):>12} | {czas(s):>12}")
        print('\n== Najczęstsze akcje: ekran | akcja — ostatnio / cały licznik · ostatnie użycie')
        for k, n in E_all.most_common(40):
            v, _, w = k.partition('|')
            print(f"  {E_ost.get(k, 0):5} / {n:5}  {EKR.get(v, v):16} | {w:34} · {OST.get(k, '?')}")
        # ścieżki zakładek: skąd dokąd (nav)
        przej = Counter({k: n for k, n in E_all.items() if '|nav:' in k})
        if przej:
            print('\n== Przejścia między zakładkami (cały licznik)')
            for k, n in przej.most_common(15):
                v, _, w = k.partition('|nav:')
                print(f"  {n:5}  {EKR.get(v, v)} → {EKR.get(w, w)}")

        data, nav = akcje_w_kodzie(pathlib.Path(a.szablon))
        uzyte = set()
        for k in E_all:
            w = k.partition('|')[2]
            uzyte.add(w.split(':')[0]); uzyte.add(w)
        nie_d = [x for x in data if x not in uzyte]
        nie_nav = [x for x in nav if f'nav:{x}' not in uzyte]
        print(f"\n== Nieużyte w całym liczniku ({len(dni_all)} dni)")
        print('  zakładki dolnego paska:', ', '.join(EKR.get(x, x) for x in nie_nav) or '—')
        print(f'  akcje data-… ({len(nie_d)} z {len(data)}):', ', '.join(nie_d) or '—')
        print('  (akcja = atrybut data-… z obsługi kliknięć w moje_template.html — grep "data-<nazwa>" pokazuje, co to za przycisk;'
              ' część jest tylko na rzadkich ekranach, np. po imporcie albo przy błędzie)')

    print(f"\n== 💬 Uwagi do appki ({len(uw)})")
    for u in sorted(uw, key=lambda x: x.get('t', 0)):
        t = dt.datetime.fromtimestamp(u.get('t', 0) / 1000).strftime('%Y-%m-%d %H:%M')
        o = O.get(u.get('id')) or {}
        stt = f"[{o.get('st')}{' · ' + o['ver'] if o.get('ver') else ''}]" if o else '[NOWA — bez odpowiedzi]'
        print(f"  {u.get('id')} · {t} · {EKR.get(u.get('ekr'), u.get('ekr'))}{' · ' + u['kon'] if u.get('kon') else ''} · MOJE {u.get('ver')} {stt}\n     „{u.get('tx')}”")
        if o.get('tx'):
            print(f"     ↳ {o['tx']}")

    if a.json:
        print(json.dumps({'ost': dict(E_ost), 'all': dict(E_all), 's_ost': dict(S_ost), 's_all': dict(S_all), 'ostatnie': OST}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    sys.exit(main())
