# SEO Audit Checker

Lekki skrypt w Pythonie (bez zewnętrznych bibliotek) do szybkiej weryfikacji fundamentów on-page SEO dowolnej strony internetowej.

Narzędzie sprawdza status odpowiedzi HTTP, długość tagu Title, poprawność Meta Description, obecność tagu Canonical, strukturę nagłówków H1 oraz wdrożenie danych strukturalnych Schema.org (JSON-LD).

## Co weryfikuje skrypt?

- **Status HTTP:** kod odpowiedzi serwera (200, 301, 404).
- **Tag Title:** obecność oraz długość (optymalne 30-65 znaków).
- **Meta Description:** weryfikacja długości pod kątem snippetów Google (100-165 znaków).
- **Tag Canonical:** poprawność adresu kanonicznego chroniącego przed duplikacją treści.
- **Nagłówek H1:** obecność dokładnie jednego głównego nagłówka na podstronie.
- **JSON-LD (Schema.org):** wykrywanie mikrodanych ułatwiających zrozumienie treści przez roboty Google i wyszukiwarki AI.
- **Open Graph:** podstawowe meta tagi podglądu dla Facebooka i LinkedIn.

## Wymagania

- Python 3.8+
- Brak zewnętrznych zależności (korzysta wyłącznie ze standardowych modułów Pythona `urllib` i `html.parser`).

## Uruchomienie

1. Sklonuj repozytorium:
   ```bash
   git clone https://github.com/stronyzai/seo-audit-checker.git
   cd seo-audit-checker
   ```

2. Uruchom audyt dla swojej domeny:
   ```bash
   python3 audit.py https://twoja-domena.pl
   ```

Domyślnie uruchomienie bez parametru przeprowadza test dla przykładowego adresu.

## Licencja

Projekt udostępniony na licencji MIT. Możesz swobodnie modyfikować i integrować kod we własnych projektach.

## O autorze

Narzędzie stworzone i rozwijane przez pracownię **[StronyzAI.pl](https://stronyzai.pl)**.

Zajmujemy się projektowaniem nowoczesnych, szybkich stron internetowych w React oraz pozycjonowaniem firm w wyszukiwarce Google:
- **[Pozycjonowanie stron www i audyty SEO](https://stronyzai.pl/pozycjonowanie-stron-tarnobrzeg)**: audyty techniczne, optymalizacja on-page i strategia widoczności lokalnej.
- **[Pozycjonowanie wizytówki Google](https://stronyzai.pl/pozycjonowanie-wizytowki-google)**: optymalizacja Profilu Firmy w Google i widoczność w Mapach.
- **[Efekty SEO i case studies](https://stronyzai.pl/efekty-seo)**: sprawdzone wyniki i realne wzrosty ruchu organicznego.

Więcej poradników i analiz znajdziesz w sekcji **[Poradniki SEO i stron internetowych](https://stronyzai.pl/poradniki)**.
