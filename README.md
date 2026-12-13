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
