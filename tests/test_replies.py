import os
import unittest
from datetime import timedelta
from types import SimpleNamespace
from unittest.mock import Mock, patch
from xml.etree import ElementTree

from mrbot import telegram as t
from mrbot import admin, users
from mrbot.texts import Chat, Menu


class Replies(unittest.TestCase):
    def setUp(self):
        self.account = users.Account("123")
        self.state = dict(
            last_open=t.now().isoformat(), last_win="выпало 500 серебра",
            last_status="выпало 500 серебра", last_silver=500, opens=2,
            next_attempt=(t.now() + timedelta(hours=5)).isoformat(),
            history=[{"at": t.now().isoformat(), "silver": 500}, {"silver": None}],
            silver_total=1500,
        )

    def test_menu(self):
        self.assertNotIn("/remove", Chat.GREETING)
        for key, desc in Menu.ADMIN:
            self.assertLessEqual(len(desc), 256)
            self.assertTrue("/"+key in Chat.GREETING_ADMIN or key == "help")
        self.assertLess(len(Chat.TOOL_CAPTION), 1024)

    def test_markup(self):
        for text in [v for v in vars(Chat).values() if isinstance(v, str)] + [
            "<b>A & B</b>", Chat.LOG_HEAD+"\n</pre> & hello", "👥 <a> & 🎲",
        ]:
            self.assertNotIn(chr(92) + "n", text)
            root = ElementTree.fromstring("<root>"+t.render(text)+"</root>")
            self.assertEqual("".join(root.itertext()), text)

    def test_long_list(self):
        text = "👥 X\n" + "🎁" * 8000 + "end"
        parts = list(t.chunks(text))
        self.assertEqual("".join(parts), text)
        self.assertTrue(all(len(x.encode("utf-16-le")) <= 8000 for x in parts))

    def test_status(self):
        account = SimpleNamespace(profile_dir=Mock())
        with patch.object(t, "read_state", return_value=self.state):
            status = t.status_text(account)
            self.assertTrue(status.startswith("⏳"))
            self.assertEqual(status.count("500 серебра"), 1)
            self.assertIn("1 500", t.stats_text(account))
            self.assertIn("500", t.handle_command("/last", account, False))
            account.profile_dir.exists.return_value = False
            self.assertIn("/login", t.status_text(account))
        with patch.object(t, "read_state", return_value={}):
            self.assertEqual(t.stats_text(account), Chat.NO_HISTORY)

    def test_check(self):
        with patch.object(admin, "execute", return_value=(0, "запускаю Chromium\nСессия активна — Bob\nlog")):
            reply = admin.check(self.account)
            self.assertIn("Bob", reply)
            self.assertNotIn("Chromium", reply)
        with patch.object(admin, "execute", return_value=(1, "Traceback secret")):
            self.assertEqual(admin.check(self.account), Chat.CHECK_FAILED)
            self.assertEqual(admin.import_cookies("test", self.account), Chat.IMPORT_FAILED)

    def test_manual(self):
        with patch.object(admin, "read_state", side_effect=[{}, self.state]), patch.object(admin, "execute", return_value=(0, "")):
            reply = admin.attempt([], self.account)
            self.assertIn("500", reply)
            self.assertIn("Следующая", reply)
        with patch.object(t, "notify") as send, patch.dict(os.environ, MR_MANUAL_REPLY="1"):
            t.notify_owner("result")
            send.assert_not_called()
            os.environ["MR_MANUAL_REPLY"] = "0"
            with patch.object(users, "current", return_value=self.account):
                t.notify_owner("result")
            send.assert_called_once()


class Control(unittest.TestCase):
    def test_control_access(self):
        from tempfile import TemporaryDirectory
        from pathlib import Path
        with TemporaryDirectory() as work, patch.dict(os.environ, TG_CHAT_ID="123", MR_CONTROL_DIR=work), \
                patch.object(t, "TG_OFFSET_FILE", Path(work)/"offset"), patch.object(t, "notify"), \
                patch.object(users, "resolve", return_value=users.Account("123")):
            for cmd in ("restart", "update"):
                target = Path(work)/cmd
                for uid, sender, chat_type, field in [
                    (456, 456, "private", "message"), (123, 456, "private", "message"),
                    (123, 123, "group", "message"), (123, 123, "private", "edited_message"),
                    (123, 123, "private", "message"),
                ]:
                    self.assertFalse(target.exists())
                    t.answer_update({"update_id": 45, field: {
                        "chat": {"type": chat_type, "id": uid}, "from": {"id": sender},
                        "text": "/" + cmd,
                    }})
                self.assertTrue(target.exists())
                self.assertEqual(t.TG_OFFSET_FILE.read_text(), "46")
                self.assertEqual(admin.privileged(cmd), Chat.ALREADY_QUEUED)
            with self.assertRaises(ValueError):
                admin.privileged("other")
