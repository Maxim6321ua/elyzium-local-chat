import re

from endstone import Player
from endstone.event import EventPriority, PlayerChatEvent, event_handler
from endstone.plugin import Plugin
from .i18n import lang_of, text

__all__ = ["LocalChatPlugin"]

RANKS_PLUGIN = "ranks"
COLOR_CODE = re.compile("§.?")


class LocalChatPlugin(Plugin):
    prefix = "LocalChat"
    api_version = "0.11"
    soft_depend = ["ranks"]

    permissions = {
        "local_chat.global": {
            "description": "Писати в глобальний чат через !",
            "default": True,
        },
        "local_chat.color": {
            "description": "Кольорові коди § у повідомленнях",
            "default": False,
        },
        "local_chat.spy": {
            "description": "Бачити локальні повідомлення з будь-якої відстані",
            "default": False,
        },
    }

    def on_enable(self) -> None:
        self.save_default_config()
        config = self.config
        self.radius = max(1, int(config.get("radius", 50)))
        self.symbol = str(config.get("global_symbol", "!")) or "!"
        self.global_format = str(config.get("global_format", "§6[Г]§r {prefix}§f{name}§7: §f{message}"))
        self.local_format = str(config.get("local_format", "§a[Л]§r {prefix}§f{name}§7: §f{message}"))
        self.spy_format = str(config.get("spy_format", "§8[Шпигун] {name}: {message}"))
        self.nobody_heard = str(config.get("nobody_heard", "§7Вас ніхто не почув."))
        self.register_events(self)

    def _prefix(self, player: Player) -> str:
        ranks = self.server.plugin_manager.get_plugin(RANKS_PLUGIN)
        if ranks is None or not ranks.is_enabled or not hasattr(ranks, "chat_prefix"):
            return ""
        try:
            return ranks.chat_prefix(player)
        except Exception as e:  # a broken ranks plugin must not break chat
            self.logger.warning(f"Не вдалося отримати префікс рангу: {e}")
            return ""

    @staticmethod
    def _fmt_en(name: str, fallback: str) -> str:
        """English chat format from the lang files (ely.localchat.<name>); config.toml keeps the Ukrainian one."""
        value = text("en", f"ely.localchat.{name}")
        return fallback if value == f"ely.localchat.{name}" else value

    def _format(self, template: str, player: Player, message: str) -> str:
        return template.format(prefix=self._prefix(player), name=player.name, message=message)

    @event_handler(priority=EventPriority.HIGH, ignore_cancelled=True)
    def on_chat(self, event: PlayerChatEvent) -> None:
        player = event.player
        message = event.message
        event.cancel()

        if not player.has_permission("local_chat.color"):
            message = COLOR_CODE.sub("", message)

        is_global = message.startswith(self.symbol) and player.has_permission("local_chat.global")
        if is_global:
            message = message[len(self.symbol) :].strip()
            if not message:
                return
            line = self._format(self.global_format, player, message)
            line_en = self._format(self._fmt_en("global_format", self.global_format), player, message)
            for recipient in self.server.online_players:
                recipient.send_message(line if lang_of(recipient) == "uk" else line_en)
            self.logger.info(COLOR_CODE.sub("", line))
            return

        message = message.strip()
        if not message:
            return
        line = self._format(self.local_format, player, message)
        line_en = self._format(self._fmt_en("local_format", self.local_format), player, message)
        origin = player.location
        dimension = origin.dimension.name
        limit = self.radius * self.radius
        heard = 0
        spy_line = None
        for recipient in self.server.online_players:
            location = recipient.location
            nearby = location.dimension.name == dimension and location.distance_squared(origin) <= limit
            if nearby:
                recipient.send_message(line if lang_of(recipient) == "uk" else line_en)
                if recipient.unique_id != player.unique_id:
                    heard += 1
            elif recipient.has_permission("local_chat.spy"):
                if spy_line is None:
                    spy_line = self.spy_format.format(name=player.name, message=message)
                recipient.send_message(spy_line)
        if heard == 0:
            player.send_message(self.nobody_heard if lang_of(player) == "uk" else text("en", "ely.localchat.nobody_heard"))
        self.logger.info(COLOR_CODE.sub("", line))
