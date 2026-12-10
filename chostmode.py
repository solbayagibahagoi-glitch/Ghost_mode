from typing import Any, List

from base_plugin import BasePlugin, HookResult, HookStrategy
from ui.settings import Header, Switch, Divider, Text


__id__ = "ghost_mode"
__name__ = "Ghost Mode"
__description__ = "Privacy control for exteraGram"
__author__ = "Dias"
__version__ = "1.0.0"
__icon__ = "exteraPlugins/1"
__app_version__ = ">=12.5.1"
__sdk_version__ = ">=1.4.4.3"
__category__ = ["privacy", "tools"]


TYPING_REQUESTS = [
    "TL_messages_setTyping",
    "TL_messages_setEncryptedTyping"
]


class GhostModePlugin(BasePlugin):

    def on_plugin_load(self):
        for request in TYPING_REQUESTS:
            self.add_hook(request)

        self.add_hook("TL_account_updateStatus")

        self.logger.info("Ghost Mode 1.0.0 loaded")

    def on_plugin_unload(self):
        self.logger.info("Ghost Mode unloaded")

    def pre_request_hook(
        self,
        request_name: str,
        account: int,
        request: Any
    ) -> HookResult:

        # Hide typing status
        if (
            request_name in TYPING_REQUESTS
            and self.get_setting("hide_typing", False)
        ):
            return HookResult(
                strategy=HookStrategy.CANCEL
            )

        # Request offline status
        if (
            request_name == "TL_account_updateStatus"
            and self.get_setting("offline_mode", False)
        ):
            request.offline = True

            return HookResult(
                strategy=HookStrategy.MODIFY,
                request=request
            )

        return HookResult()

    def create_settings(self) -> List[Any]:

        return [

            Header(text="GHOST MODE"),

            Text(
                text="Privacy Control",
                subtext="Manage your visibility in Telegram"
            ),

            Divider(),

            Header(text="Visibility"),

            Switch(
                key="offline_mode",
                text="Offline Mode",
                subtext="Request offline status",
                default=False
            ),

            Switch(
                key="hide_typing",
                text="Hide Typing",
                subtext="Don't send typing indicators",
                default=False
            ),

            Divider(),

            Header(text="Information"),

            Text(
                text="Ghost Mode 1.0.0",
                subtext="Created by Dias"
            ),

            Text(
                text="Important",
                subtext=(
                    "These options affect specific outgoing requests. "
                    "They do not guarantee complete invisibility."
                )
            )
        ]