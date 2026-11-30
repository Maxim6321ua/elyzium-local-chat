# Локальний чат — Elyzium

[English](README.md) · **Українська**

Локальний чат у радіусі 50 блоків і глобальний через `!`.

## Можливості
- Префікси рангів
- Дозвіл «шпигуна» для персоналу

## Встановлення
1. Відкрийте **Releases** праворуч і завантажте **`endstone_local_chat-1.0.0-py3-none-any.whl`** з останнього релізу.
2. Скопіюйте файл `.whl` у папку `plugins/` вашого сервера [Endstone](https://github.com/EndstoneMC/endstone).
3. Перезапустіть сервер. У консолі має з’явитися `Enabling local_chat`.

**Вимоги:** Endstone 0.11 або новіший, Bedrock Dedicated Server 1.26.60+, Python 3.10+.

### Інші плагіни Elyzium
- **elyzium-ranks** — необов’язково, дає додаткові можливості

## Команди
У плагіна немає команд.

## Дозволи
| Дозвіл | Що дає | За замовчуванням |
|---|---|---|
| `local_chat.global` | Писати в глобальний чат через ! | усі |
| `local_chat.color` | Кольорові коди § у повідомленнях | ніхто (видати окремо) |
| `local_chat.spy` | Бачити локальні повідомлення з будь-якої відстані | ніхто (видати окремо) |

Дозволи видаються будь-яким плагіном дозволів (на Elyzium — [elyzium-ranks](https://github.com/Maxim6321ua/elyzium-ranks), `/rank`).

## Налаштування
Стандартний конфіг — `src/endstone_local_chat/config.toml`; під час першого запуску він копіюється в `plugins/local_chat/config.toml` у папці сервера (правити там, потім перезапуск). Розділи/опції верхнього рівня: `radius`, `global_symbol`, `global_format`, `local_format`, `spy_format`, `nobody_heard`.

## Мови
Усі тексти — ключі `ely.*`: гравець з українською мовою гри бачить українську, решта — англійську. Серверні тексти беруться з `lang.json`, вшитого у wheel. Форми й перекладні повідомлення чату перекладає клієнт, тож встановіть пак ресурсів **Elyzium Texts** з [elyzium-i18n](https://github.com/Maxim6321ua/elyzium-i18n) (без нього гравці бачитимуть сирі ключі на кшталт `ely.arena.title`).

## Збірка з вихідників
```bash
pip install build
python -m build --wheel   # wheel з’явиться в dist/
```

---
Приватний репозиторій Timoxa Craft Studio (TCS). Частина набору плагінів Elyzium Network.
