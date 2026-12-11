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
Усі тексти — ключі `ely.*`: гравець з українською мовою гри бачить українську, решта — англійську. Серверні тексти беруться з `lang.json`, вшитого у wheel. Форми й перекладні повідомлення чату перекладає клієнт, тож встановіть пак ресурсів **Elyzium Texts** — файл **`elyzium-texts.mcpack`** додано до кожного релізу цього плагіна (розпакуйте в `resource_packs/`, додайте у `world_resource_packs.json` і поставте `texturepack-required=true`; без нього гравці бачитимуть сирі ключі на кшталт `ely.arena.title`).

## Збірка з вихідників
```bash
pip install build
python -m build --wheel   # wheel з’явиться в dist/
```

## Автор і ліцензія
Автор — **[Maxim6321ua](https://github.com/Maxim6321ua)**, **[Timoxa Craft Studio (TCS)](https://timoxacraft.com)**.

Ліцензія [MIT](LICENSE): плагін можна використовувати, змінювати й поширювати, зокрема на серверах з донатом, якщо зберігати повідомлення про авторські права з іменем автора. Якщо робите форк чи свій плагін на основі цього — вкажіть Timoxa Craft Studio і дайте посилання на цей репозиторій.

---

## 💬 Спільнота

Бета-збірки, баг-репорти та голосування за нові функції:

[![Discord](https://discord.com/api/guilds/1461404933600444530/widget.png?style=banner2)](https://discord.gg/xTBa3JYG8n) [![Telegram](https://timoxacraft.com/live/telegram.png)](https://t.me/addonsmaxim)

[![YouTube](https://timoxacraft.com/live/youtube.png)](https://www.youtube.com/@TimoxaCraftStudio) [![TikTok](https://timoxacraft.com/live/tiktok.png)](https://www.tiktok.com/@timoxacraftstudio)

[![Website](https://timoxacraft.com/live/site.png)](https://timoxacraft.com)

Знайшли баг або маєте ідею? Напишіть нам — оновлення виходять завдяки вашим відгукам.

Створено **Timoxa Craft Studio (TCS)** · частина набору плагінів Elyzium Network.
