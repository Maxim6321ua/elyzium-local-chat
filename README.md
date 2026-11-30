# Local Chat — Elyzium

Local chat within 50 blocks and global chat with `!`.

> 🇺🇦 Локальний чат у радіусі 50 блоків і глобальний через !

Part of the **Elyzium Network** plugin set by Timoxa Craft Studio (Minecraft Bedrock, [Endstone](https://github.com/EndstoneMC/endstone)).

## Features
- Rank prefixes
- Spy permission for staff

## Install
1. Download `endstone_local_chat-1.0.0-py3-none-any.whl` from the latest **Release** of this repo.
2. Put the `.whl` file into the `plugins/` folder of your Endstone server.
3. Restart the server. The config appears in `plugins/local_chat/config.toml` (the plugin data folder) on first start.

Requirements: Endstone 0.11+, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Works with
- elyzium-ranks (optional, extra features)

## Commands
- none

## Permissions
| Permission | Description | Default |
|---|---|---|
| `local_chat.global` | Писати в глобальний чат через ! | True |
| `local_chat.color` | Кольорові коди § у повідомленнях | False |
| `local_chat.spy` | Бачити локальні повідомлення з будь-якої відстані | False |

## Languages
Texts are lang keys `ely.*`: Ukrainian for players whose game is in Ukrainian, English for everyone else. Server-side texts come from the bundled `lang.json`; forms and chat texts sent as translatable keys need the **Elyzium Texts** resource pack (repo `elyzium-i18n`, or the `elyzium-leaderboards-pack` RP).


## Build from source
```bash
pip install build
python -m build --wheel
```
The wheel is written to `dist/`.

---
Private repository of Timoxa Craft Studio. Version 1.0.0.
