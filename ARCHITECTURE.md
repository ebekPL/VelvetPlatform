# VelvetManager Architecture

## Warstwy projektu

Discord
│
├── Plugins
│
├── Cogs
│
├── UI
│   ├── Renderer
│   ├── Controller
│   ├── Views
│   └── Components
│
├── Services
│
├── Repositories
│
└── Database / Files


---

# Core Rules

## Plugin

Plugin zawiera wyłącznie:

- metadata
- settings
- documentation
- statistics
- capabilities

Nigdy logikę.


---

## Cog

Cog odpowiada wyłącznie za:

- slash commands
- listeners
- uruchomienie View lub Controller

Cog NIE:

- buduje embedów
- zapisuje JSON
- wykonuje logiki biznesowej


---

## View

View odpowiada wyłącznie za:

- przyciski
- selecty
- modal
- wywołanie Controller

View NIE:

- zapisuje konfiguracji
- wysyła logów
- wykonuje backupów


---

## Controller

Controller:

- wykonuje akcje
- odświeża View
- komunikuje Service z UI


---

## Renderer

Renderer buduje:

- Embed
- Message layout

Renderer NIE:

- zapisuje danych
- korzysta z Discord API


---

## Service

Service zawiera logikę biznesową.

Może korzystać z:

- Repository
- ConfigService
- Database

Nie zna UI.


---

## Repository

Repository odpowiada wyłącznie za dane.

Nie zna Discord API.


---

## Components

Wspólne komponenty UI.

Przykłady:

- ChannelSelect
- UserSelect
- RoleSelect
- Navigation
- ConfirmView


---

## ViewManager

Jedyny sposób:

ViewManager.show()

ViewManager.close()


---

## Logger

Nigdy:

print()

Zawsze:

Logger.info()

Logger.success()

Logger.warning()

Logger.error()


---

## Nazewnictwo

BackupMainView

LogsMainView

AutoModMainView

BackupRenderer

LogsRenderer

BackupController

LogsController

