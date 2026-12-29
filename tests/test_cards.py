"""Run from the plugin's parent directory with AstrBot installed.

python -m unittest discover -s astrbot_plugin_bilibili_video_sender/tests
"""

from types import SimpleNamespace
from unittest import IsolatedAsyncioTestCase
from unittest.mock import AsyncMock, Mock

from astrbot.api.message_components import At, Json, Plain, Reply
from astrbot_plugin_bilibili_video_sender.main import BilibiliVideoSender

VIDEO = "https://www.bilibili.com/video/BV12345678ab"
SHORT = "https://b23.tv/DemoA"


class CardTests(IsolatedAsyncioTestCase):
    def setUp(self):
        self.bot = object.__new__(BilibiliVideoSender)
        self.bot.config = {"group_at_only": True, "parse_card": True}
        self.resolve = AsyncMock(return_value=VIDEO)
        self.bot.bili = SimpleNamespace(resolve_short_link=self.resolve)
        self.bot._send_video = AsyncMock()
        self.card = Json({"meta": {"detail_1": {"qqdocurl": SHORT}}})
        self.reply = Reply(id=1, sender_id=77, chain=[self.card])
        self.mention = At(qq=42)

    async def receive(self, *parts, private=False):
        event = Mock()
        event.get_self_id.return_value = "42"
        event.get_sender_id.return_value = "18"
        event.is_private_chat.return_value = private
        event.get_messages.return_value = list(parts)
        await self.bot.on_message(event)
        return event

    async def test_any_member_can_reply_without_a_command(self):
        event = await self.receive(self.reply, self.mention)
        self.resolve.assert_awaited_once_with(SHORT)
        self.bot._send_video.assert_awaited_once_with(event, "BV12345678ab", "", 1, 0)
        event.stop_event.assert_called_once()

    async def test_direct_link_wins(self):
        await self.receive(self.reply, self.mention, Plain(VIDEO + "?p=2"))
        self.resolve.assert_awaited_once_with(VIDEO + "?p=2")
        self.assertEqual(self.bot._send_video.await_args.args[-2], 2)

    async def test_no_implicit_target_or_mention(self):
        for parts in [
            [self.card],
            [self.mention],
            [self.reply, At(qq=77)],
            [self.reply, Plain("@bot")],
            [Reply(id=1, chain=[self.mention, self.card])],
            [Reply(id=1, chain=None), self.mention],
            [Reply(id=1, chain=[Plain(VIDEO)]), self.mention],
            [Reply(id=1, chain=[self.reply]), self.mention],
        ]:
            with self.subTest(parts=parts):
                event = await self.receive(*parts)
                event.stop_event.assert_not_called()
        self.resolve.assert_not_awaited()

    async def test_card_switch_covers_replies_and_shares(self):
        self.bot.config["parse_card"] = False
        await self.receive(self.reply, self.mention)
        await self.receive(self.card, self.mention)
        self.resolve.assert_not_awaited()
        await self.receive(self.mention, Plain(VIDEO))
        self.resolve.assert_awaited_once_with(VIDEO)

    async def test_automatic_mode_does_not_replay_a_quoted_card(self):
        self.bot.config["group_at_only"] = False
        await self.receive(self.reply, Plain("这段好看"))
        self.resolve.assert_not_awaited()
        await self.receive(self.card)
        self.resolve.assert_awaited_once_with(SHORT)

    async def test_private_chat_still_reads_only_the_current_message(self):
        await self.receive(self.reply, self.mention, private=True)
        self.resolve.assert_not_awaited()
        await self.receive(self.card, private=True)
        self.resolve.assert_awaited_once_with(SHORT)
