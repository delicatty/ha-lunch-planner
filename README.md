# Lunch Planner for Home Assistant

*[Polski opis niżej](#polski)*

Lunch Planner draws your lunches (on work days, weekends or every day) once a
week from a simple meal database and works out what to buy, and on which day, for each lunch.

It is made for people who don't cook from recipes: a lunch is either a
**soup** or a **main course**, and a main course is either one complete dish
(e.g. spaghetti) or is put together from a **main part** (pork chop), a
**starchy side** (potatoes) and a **salad or vegetables**.

The integration provides the plan, sensors and events. Notifications and
adding to a shopping list are done by automations; two ready
[blueprints](#blueprints) cover the usual setup.

## Features

- A **Lunch planner panel** in the sidebar, ready right after installation,
  has two tabs: **Plan** (the lunches of this week, past days greyed out, and
  of the next week once it is drawn; today's and tomorrow's lunch, what to buy
  next) and **Meal database** (the meal editor). **Draw upcoming lunches again** sits in an *Actions* section under the plan
  tiles and asks for confirmation. In the meal editor Ctrl+Enter saves.
- Only Home Assistant admins change the meal database and draw lunches again
  (in the panel, with the button or with the actions). Other users see the
  plan and the meal database read-only. Automations may always do both.
- The meal database has five categories: soups and one-part main courses
  (single dishes); main parts, starchy sides and salads/vegetables (composed
  main courses).
- Each meal has a name, what to buy (with nothing listed, its name goes on the
  shopping list), an optional season (e.g. May–July) and an **Include in the draw** switch:
  switched off, it stays in the database but is not drawn.
- A one-part main course and a main part can have a **main ingredient**: one
  word of at least 3 letters, e.g. "chicken", "salmon" or "pasta" (the editor
  suggests the ones already used). Main courses that share
  it are not drawn on neighbouring days and only when needed in the same week.
  It is also looked for, ignoring case, at the start of words in the names
  and things to buy of the other main courses and main parts, so a chicken
  wrap with "chicken" keeps away "Chicken breast" with sides and "Chicken with
  vegetables" too. Word endings may differ: "kurczak" matches "kurczaka", but
  "ser" does not match "deser". A word that changes inside ("łosoś",
  "łososia") is not found in names: give both meals the main ingredient.
- A weekly draw plans the next week. Within a week nothing repeats as long as
  the database allows it, nothing repeats on two days in a row, and (optionally)
  last week's meals are avoided. Lunches already drawn for that week (e.g.
  with the redraw button) stay: the weekly draw only fills in the missing
  days, and still sends the plan.
- What a lunch is: **one course** (soup or a main course), **two courses**
  (soup and a main course), soup only, or main course only.
- With one course you choose how many lunches a week are soup, and the
  preferred soup days (Monday by default), which get the soups first. With
  more preferred days than soups, the soups go to some of them at random. The
  soups are shared out over all lunch days of the week, days off included, and
  a soup that lands on a day off is not served, so days off take soups away in
  proportion. A preferred day that is off takes its soup with it. Drawing one
  day again keeps the number of soups in a week without days off.
- Lunches on your work days (Monday–Friday by default), on the other days
  (weekends), or every day.
- Days off: a day with an all-day event in a chosen calendar has no lunch, e.g.
  public holidays from the built-in **Holiday** integration, or a holiday trip
  in your own calendar. A day off added after the draw drops its lunch at
  midnight, unless its shopping list is already out.
- Each lunch is bought the day before. Days without shopping (e.g. Sunday, and
  public holidays from the Holiday integration) move it earlier, so Monday's
  lunch is bought on Saturday. When that would be 3 days or more before the
  lunch (e.g. after Easter), it is bought in the morning of the lunch day
  instead, and the shopping list goes out the evening before.
- Until 18:00 of the day its shopping list goes out a lunch can still change:
  it can be drawn again, and a composed lunch can get other sides (**Swap
  sides** in the panel: the starch and the salad or vegetables). From 18:00
  it is fixed. A change after the list went out sends the list again (with
  the shopping list blueprint). The weekly draw must come before 18:00.
- A lunch can be **skipped** (in the panel, with the button in the shopping
  list notification, or with an action), also once it is over: it did not or
  will not happen. It leaves the plan, the shopping list and the calendar, the
  day gets no other lunch, and later draws don't avoid its meals or count its
  soup. A skipped lunch stays in the panel, crossed out, and can be put back.
  Skipping a lunch that was already bought is allowed, but its shopping stays
  on the to-do lists.
- **Pause lunch planning** (a switch, in the panel's *Actions*; *planning
  active* or *paused*) stops lunches for a
  while, apart from days off in calendars. Switching it on skips every lunch
  from tomorrow on, so no shopping lists go out, and stops all draws: weekly,
  missing lunches and drawing again. Switching it off puts back the lunches it
  skipped that are still ahead, and draws nothing: a week whose weekly draw
  fell in the pause stays empty until you draw it with **Draw upcoming lunches
  again**.

## Installation

1. In Home Assistant open **Settings → Marketplace**, choose **Add from link**
   and add `https://github.com/delicatty/ha-lunch-planner` as an integration.
   (On Home Assistant 2026.10 and older: HACS → Custom repositories.)
2. Download **Lunch Planner** and restart Home Assistant.
3. **Settings → Devices & services → Add integration → Lunch Planner.**
4. Open the new panel in the sidebar and add your meals.
5. Import the [blueprints](#blueprints) for notifications.

## Settings

| Setting | Default |
|---|---|
| When to have lunch | On work days |
| Work days | Monday–Friday (weekends are the other days) |
| What each lunch is | One course, 2 soup days a week, soup preferably on Monday |
| Avoid last week's meals | on |
| First day of the week | From the country set in Home Assistant (Monday in most of Europe, Sunday e.g. in the US) |
| Weekly draw | Saturday 09:00 (plans the next week; must be before 18:00) |
| Days without shopping | Sunday |
| Days-off and holiday calendars | none (e.g. the Holiday integration's calendar for your country) |
| Shops closed on public holidays | on (only the Holiday integration's calendars; a holiday trip cancels lunches only) |
| Lunch time, lunch length | 13:00, 30 minutes (each lunch is an event in the plan calendar) |
| Sidebar panel | on (without it, manage meals with the actions below) |

Best set the weekly draw before the shopping for the first lunch of the week.
A lunch whose shopping comes before the draw (e.g. Monday's, bought on
Saturday) is drawn on its own at midnight before its shopping day.

On the first start, and after Home Assistant was off at the weekly draw, the
rest of the week, or else the next week, is drawn right away. A start before
the weekly draw (e.g. on Friday evening) leaves the next week to it.

## Blueprints

| Blueprint | What it does | Import |
|---|---|---|
| Shopping list | On a shopping day (or the evening before shopping in the morning), at a set time or as you leave work, sends what to buy to a phone and adds it to to-do lists | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fdelicatty%2Fha-lunch-planner%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flunch_planner%2Fshopping_list.yaml) |
| Weekly plan | Sends the plan after the weekly draw, with a **Draw again** button | [![Import](https://my.home-assistant.io/badges/blueprint_import.svg)](https://my.home-assistant.io/redirect/blueprint_import/?blueprint_url=https%3A%2F%2Fgithub.com%2Fdelicatty%2Fha-lunch-planner%2Fblob%2Fmain%2Fblueprints%2Fautomation%2Flunch_planner%2Fweekly_plan.yaml) |

Their texts (title, "To buy:", "To buy tomorrow morning:", buttons) are inputs,
so write them in your language.

The shopping list goes out once a day, at the set time (17:00 by default).
With a person and a work zone set under **Leaving work**, it can catch you on
the way home instead:

- If you are in the work zone at the set time, the list goes out as you leave
  it.
- Leaving work after the earliest time (15:00 by default) sends it right away,
  also before the set time; leaving earlier (e.g. for a lunch break) does not.
- If you are still at work at the latest time (20:00 by default), it goes out
  anyway.

The shopping list notification has a **Skip** button for each lunch on it (up
to three, e.g. "Skip Fri 13.11"; can be switched off). It skips that lunch and
sends the list again without it, or removes the notification when nothing is
left to buy today.

## Entities

All entities belong to one device per planner, named after the planner
(`Lunch planner` by default). Find them under **Settings → Devices & services
→ Devices**.

| Entity | What it is |
|---|---|
| Lunch plan (calendar) | The drawn plan, one event per lunch, at the lunch time |
| Today's lunch, Tomorrow's lunch (sensors) | The lunch; parts and things to buy in attributes |
| Next shopping (sensor) | Date of the next shopping day (today or later) |
| To buy (sensor) | What to buy on that day, as text (cut at 255 characters); attributes `shopping_date`, `shopping_morning` (bought in the morning of the lunch day), `list_date` (when the list goes out), `shopping_items` (the whole list), `meal_dates`, `meal_labels` (short day names), `meals`, `summary` (one line per lunch) |
| Draw upcoming lunches again (button) | Draws again all upcoming lunches whose shopping list is not out yet |
| Pause lunch planning (switch) | *Paused*: no lunches from tomorrow and no draws, until switched back to *planning active* |

Entity IDs are made by Home Assistant, not by the integration, from the
planner's name and the entity's name in the language of your Home Assistant
(English for languages not written in the Latin alphabet). So the "To buy"
sensor is `sensor.lunch_planner_to_buy` with the default name in English, and
`sensor.obiady_do_kupienia` in Polish. The blueprints and the panel do not
depend on entity IDs: blueprints let you pick the entities, the panel finds
them by their unique IDs.

## Actions and events

- `lunch_planner.redraw` – draw again one `date`, or all upcoming lunches.
- `lunch_planner.add_meal` – add a meal (`category`, `name`, `ingredients`,
  `season_from`/`season_to`, `active`, `main` for a one-part main course or a
  main part), or
  change the one with that name.
- `lunch_planner.remove_meal` – remove a meal by `category` and `name`.
- `lunch_planner.skip_lunch` – skip the lunch on `date`;
  `lunch_planner.restore_lunch` puts it back.
- Event `lunch_planner_plan_updated` after every change of the plan, with
  `entry_id`, `reason` (`weekly`, `redraw`, `missing`, `first`, `swap`, `skip`,
  `restore`, `pause`, `resume`), `drawn` (the changed dates; empty for a weekly draw of a week
  drawn earlier), `list_dates` (when their shopping lists go out),
  `meals` (every planned day from tomorrow to the end of that week: `date`,
  `label`, `meal`, `shopping_items`) and `summary` (one line per lunch).

## Upgrading

- From 0.9: import the shopping list blueprint again (with overwrite) for the
  **Skip** buttons in the notification.
- From 0.5: the list of lunch days becomes the list of work days, with lunches
  on work days, so nothing changes. Import the shopping list blueprint again
  (with overwrite) for the morning shopping list.
- From 0.3: notifications and adding to a shopping list moved to the
  blueprints; their settings and the "Send shopping list now" button are
  removed. Import the blueprints to keep getting them.
- From 0.2: the meals kept in to-do lists move into the meal database on their
  own, and the old to-do list entities are removed.

## Development

```bash
python -m venv .venv
.venv/bin/pip install -r requirements_test.txt
.venv/bin/pytest
```

Home Assistant does not run on Windows, so run the tests on Linux, macOS or in
WSL. `planner.py` holds the drawing logic and has no Home Assistant imports;
`tests/test_planner.py` tests it on its own. All user-facing texts are in
`translations/*.json`; the panel reads the `panel` selector and the
integration the `notification` selector from there.

---

## Polski

Planer obiadów raz w tygodniu losuje obiady (w dni robocze, w weekendy albo
codziennie) z prostej bazy posiłków
i wylicza, co i którego dnia kupić na każdy obiad.

Obiad to **zupa** albo **drugie danie**. Drugie danie ma ustalony skład
(np. spaghetti albo kurczak z ryżem i warzywami) albo składa się z losowanych
części: **części głównej** (kotlet), **dodatku skrobiowego** (ziemniaki)
i **surówki lub warzyw**.

- Po instalacji w pasku bocznym pojawia się panel z dwiema zakładkami:
  **Plan** (obiady z tego tygodnia, minione wyszarzone, i z następnego, gdy
  jest już wylosowany; obiad na dziś i jutro, co kupić) i **Baza posiłków**
  (edytor bazy). Przycisk „Losuj ponownie nadchodzące
  obiady” jest w sekcji „Akcje” pod kafelkami planu i pyta o potwierdzenie. W oknie
  edycji pozycji Ctrl+Enter zapisuje.
- Bazę posiłków zmieniają i ponownie losują obiady tylko administratorzy Home
  Assistanta (w panelu, przyciskiem i akcjami). Pozostali użytkownicy widzą
  plan i bazę bez możliwości zmian. Automatyzacje mogą zawsze.
- Każdy obiad to w kalendarzu planu wydarzenie o godzinie obiadu (domyślnie
  13:00) i o ustawionej długości (domyślnie 30 minut).
- Bazę posiłków edytujesz w tym panelu. Ma dwie grupy: **Posiłki o ustalonym
  składzie** (zupa, drugie danie) i **Części posiłku składanego** (część
  główna, dodatek skrobiowy, surówka / warzywa). Każda pozycja ma nazwę, listę „Co kupić”
  (pusta: na listę zakupów trafia nazwa), opcjonalny sezon (np. maj–lipiec)
  i przełącznik **Uwzględniaj w losowaniu**: wyłączona pozycja zostaje w bazie, ale nie
  jest losowana.
- Drugie danie i część główna mogą mieć **główny składnik**: jedno słowo, co
  najmniej 3 litery, np. „kurczak”, „łosoś” albo „makaron” (edytor podpowiada
  te już użyte). Dania o tym samym głównym składniku nie
  trafiają na sąsiednie dni, a w jednym tygodniu tylko wtedy, gdy nie ma innego
  wyboru. Składnik jest też szukany, bez względu na wielkość liter, na
  początku słów w nazwach i listach „Co kupić” innych drugich dań i części
  głównych, więc wrap z „kurczakiem” nie stanie obok „Piersi z kurczaka”
  z dodatkami ani obok „Kurczaka z warzywami”. Końcówka może się różnić:
  „kurczak” pasuje do „kurczaka”, ale „ser” nie pasuje do „deser”. Słowa,
  które zmieniają się w środku („łosoś”, „łososia”), nie są wykrywane
  w nazwach: wpisz wtedy główny składnik w obu daniach.
- Obiad to jedno danie (zupa albo drugie danie), dwa dania (zupa i drugie
  danie), tylko zupa albo tylko drugie danie.
- Przy jednym daniu ustawiasz, ile obiadów w tygodniu to zupa (domyślnie 2),
  i preferowane dni zupy (domyślnie poniedziałek), które dostają zupę
  w pierwszej kolejności. Gdy preferowanych dni jest więcej niż zup, zupa
  trafia na losowo wybrane z nich. Zupy rozdziela się na wszystkie dni
  z obiadem w tygodniu, także wolne, a zupa, która trafi na dzień wolny,
  przepada: dni wolne proporcjonalnie zmniejszają liczbę zup. Wolny
  preferowany dzień zabiera swoją zupę ze sobą. Ponowne losowanie jednego dnia
  nie zmienia liczby zup w tygodniu bez dni wolnych.
- Losowanie raz w tygodniu (domyślnie sobota 9:00) planuje następny tydzień
  (pierwszy dzień tygodnia ustawiasz, domyślnie wynika z kraju w ustawieniach
  Home Assistanta), bez powtórek w tygodniu i dzień po dniu, a jeśli
  się da, także bez dań z poprzedniego tygodnia. Obiady wylosowane na ten
  tydzień wcześniej (np. przyciskiem) zostają: losowanie uzupełnia tylko
  brakujące dni i wysyła plan.
- Dni robocze ustawiasz sama (domyślnie pn–pt); weekendy to pozostałe dni.
- Dni wolne: w dzień z wydarzeniem całodniowym w wybranym kalendarzu nie ma
  obiadu, np. święta z wbudowanej integracji **Holiday** albo urlop we własnym
  kalendarzu. Dzień wolny dodany po losowaniu usuwa obiad o północy, chyba że
  lista zakupów na niego już wyszła.
- Zakupy na obiad robi się dzień wcześniej. W dni bez zakupów (domyślnie
  niedziela, a przy opcji „Sklepy nieczynne w święta” także święta z integracji
  Holiday) przechodzą na wcześniejszy dzień: obiad na poniedziałek kupujesz
  w sobotę. Gdy wypadłoby to 3 dni lub więcej przed obiadem (np. po
  Wielkanocy), kupujesz go rano w dniu obiadu, a lista przychodzi wieczorem
  dzień wcześniej.
- Do 18:00 dnia, w którym wychodzi lista zakupów, obiad można jeszcze
  przelosować, a w obiedzie składanym wymienić dodatki (**Wymień dodatki**
  w panelu: dodatek skrobiowy oraz surówkę lub warzywa). Od 18:00 obiad jest
  ustalony. Zmiana po wysłaniu listy wysyła ją ponownie (blueprint „Shopping
  list”). Losowanie tygodniowe musi być przed 18:00.
- Obiad można **pominąć** (w panelu, przyciskiem w powiadomieniu z listą
  zakupów albo akcją), także po fakcie, gdy się nie odbył. Znika z planu,
  listy zakupów i kalendarza, ten dzień nie dostaje innego obiadu, a kolejne
  losowania nie unikają jego dań i nie liczą jego zupy. Pominięty obiad
  zostaje w panelu przekreślony i można go przywrócić. Pominąć można też obiad,
  na który już zrobiono zakupy, ale to, co trafiło na listy to-do, tam zostaje.
- Przełącznik **Wstrzymaj planowanie obiadów** (w sekcji „Akcje” panelu, stan
  „planowanie aktywne” albo „wstrzymano”) to pauza
  niezależna od dni wolnych z kalendarzy. Włączony pomija wszystkie obiady od
  jutra, więc nie wychodzą listy zakupów, i wstrzymuje każde losowanie
  (tygodniowe, brakujących obiadów i ponowne). Wyłączony przywraca obiady,
  które pominął, a które jeszcze się nie odbyły, i niczego nie losuje: tydzień,
  którego losowanie wypadło w czasie pauzy, zostaje pusty, dopóki nie
  wylosujesz go przyciskiem „Losuj ponownie nadchodzące obiady”.
- Przy pierwszym uruchomieniu i gdy Home Assistant był wyłączony w czasie
  losowania, reszta tygodnia (albo następny tydzień) losuje się od razu.
  Uruchomienie przed losowaniem tygodniowym (np. w piątek wieczorem) zostawia
  następny tydzień temu losowaniu.
- Powiadomienia i dopisywanie do listy zakupów robią automatyzacje: gotowe
  blueprinty „Shopping list” i „Weekly plan” zaimportujesz przyciskami
  w tabeli [Blueprints](#blueprints). Ich teksty wpisujesz po polsku.
  Lista zakupów przychodzi raz dziennie o ustawionej godzinie (domyślnie
  17:00). Gdy w sekcji „Leaving work” wybierzesz osobę i strefę pracy, a o tej
  godzinie jesteś w pracy, lista przyjdzie, kiedy z niej wyjdziesz. Wyjście
  po najwcześniejszej godzinie (domyślnie 15:00) wysyła ją od razu, także
  przed ustawioną godziną, a wcześniejsze (np. na obiad) nie. Jeśli o
  najpóźniejszej godzinie (domyślnie 20:00) wciąż jesteś w pracy, lista i tak
  przychodzi. Powiadomienie ma przycisk **Skip** (wpisz „Pomiń”) dla każdego
  obiadu z listy, najwyżej trzy: pomija ten obiad i wysyła listę ponownie bez
  niego albo usuwa powiadomienie, gdy na dziś nie ma już nic do kupienia.
- Identyfikatory encji tworzy Home Assistant z nazwy planera i nazwy encji
  w języku serwera, np. `sensor.obiady_do_kupienia`. Wszystkie encje znajdziesz
  przy urządzeniu planera w **Ustawienia → Urządzenia i usługi → Urządzenia**.

Instalacja: **Ustawienia → Marketplace → Dodaj z linku**
`https://github.com/delicatty/ha-lunch-planner`, potem restart i **Dodaj
integrację → Lunch Planner**.

## License

MIT
