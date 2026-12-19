![RGL Home Dashboard](docs/banner.svg)

# RGL Home Dashboard

[English](README.md) · [MIT](LICENSE) · [Validation](docs/VALIDATION.md)

Responsywny podgląd stanów Home Assistant, wywodzący się z panelu RGL Smart Home. Renderuje dostarczony eksport stanów jako lokalny raport HTML tylko do odczytu.

![Workflow](docs/flow.svg)

## Uruchomienie

Python 3.9+ i przeglądarka. Wejście: tablica JSON stanów Home Assistant.

    git clone https://github.com/RGL-Ai-Lab/RGL-Home-Dashboard.git
    cd RGL-Home-Dashboard
    python3 home_dashboard.py examples/states.json > home.html

## Ograniczenia

Wydanie offline tylko do odczytu, bez połączenia na żywo, kamer, sterowania lub uwierzytelniania. Renderuje wybrane atrybuty. Rzeczywiste eksporty mogą zawierać dane prywatne; nie publikuj ich. Niedostępny stan nie oznacza wyłączenia.

## Testy

    python3 -B -m unittest -v

[RGL Open Source](https://github.com/RGL-Ai-Lab) · [YouTube](https://www.youtube.com/channel/UCF1jxJh6JCfRQazdSQlh79g) · [Patronite](https://patronite.pl/retrogaminglab)

## Zrzuty ekranu

Rzeczywisty rendering demonstracji w Chromium; dane fikcyjne.

![Synthetic Home Assistant state export](docs/RGL-Home-Dashboard.png)
