# UsZW_projekt__181860
Realizacja projektu z przedmiotu Uczenie się ze wzmocnieniem

## Opis projektu

Celem projektu jest zaprojektowanie, implementacja oraz analiza systemu wykorzystującego uczenie się ze wzmocnieniem (algorytm *Q-learning*) do sterowania autonomicznym agentem w dwuwymiarowym, złożonym środowisku gridowym o wymiarach $26 \times 11$ pól.

Środowisko charakteryzuje się nieliniową dynamiką i wymaga planowania długoterminowego. Agent musi nie tylko odnaleźć drogę do wyjścia, ale również zarządzać kurczącym się zasobem energii oraz wchodzić w interakcje z elementami otoczenia (przyciskami i przełącznikami), które otwierają lub zamykają odpowiednie drzwi w labiryncie.

### Elementy środowiska
* **STRT** – punkt startowy agenta.
* **EXT** – wyjście z labiryntu (cel główny, najwyższa nagroda).
* **TRE** – skarb (istotny cel cząstkowy).
* **ENE** – zasób energii (odnawia energię agenta).
* **TRP** – pułapka (stan terminalny z dużą karą).
* **BTNT / BTNE** – przyciski otwierające lub zamykające drzwi do skarbu, zasobów energii oraz pułapki.
* **ONOF** – przełącznik aktywujący i dezaktywujący wyjście.
* **DT / DE / DB** – drzwi sterowane przez przyciski i przełączniki.
* **S / 0** – ściany (pola niedostępne) oraz wolne pola przejścia.

---

## Struktura repozytorium

* `Raport/` – folder sprawozdania przygotowywanego w LaTeX.
* `README.md` – dokumentacja projektu i instrukcja uruchomienia.

---

## Status realizacji (Etapy kontrolne)

- [x] **Etap E1:** Wybór tematu, założenie repozytorium, opis problemu oraz formalizacja RL/MDP (stan, akcje, funkcja nagrody, warunki zakończenia epizodu).
- [ ] **Etap E2:** Implementacja środowiska w Pythonie, agent bazowy (*baseline*) oraz plan eksperymentów.
- [ ] **Etap E3:** Implementacja algorytmu Q-learning, przeprowadzenie eksperymentów, wygenerowanie wykresów i finalizacja raportu.
- [ ] **Etap E4:** Ewentualne poprawki po uwagach prowadzącego i domknięcie projektu.

---

## Instrukcja uruchomienia

*(Sekcja zostanie uzupełniona po implementacji środowiska oraz kodu źródłowego w ramach Etapu E2).*

---

## Wykorzystane narzędzia i wsparcie AI

Zgodnie z zasadami realizacji projektu, wszelkie wsparcie narzędziami sztucznej inteligencji (np. pomoc w redakcji formalizacji problemu czy struktury dokumentacji) jest dokumentowane w odpowiedniej sekcji raportu w LaTeX-u oraz w historii rozmów.



# notatka na później:
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt