from __future__ import annotations

class Chat:
    GREETING = (
        "🪙 Magic Rust · Бесплатное серебро\n"
        "Раз в 10 часов я пробую открыть кейс и присылаю результат сюда.\n\n"
        "🔑 Подключение\n"
        "/login — выбрать способ входа\n"
        "/paste — вставить ключ сессии\n"
        "/cookies — получить скрипт для входа\n"
        "/check — проверить вход на сайт\n\n"
        "📊 Мой аккаунт\n"
        "/status — расписание и итоги\n"
        "/last — последний выигрыш\n"
        "/stats — история и итоги\n\n"
        "🎁 Открыть кейс\n"
        "/run — попробовать сейчас\n"
        "/run force — пропустить ожидание бота\n"
        "Ограничение сайта в 10 часов остаётся."
    )
    GREETING_ADMIN = GREETING + (
        "\n\n👥 Доступ\n"
        "/users — игроки и заявки\n"
        "/approve ID — выдать доступ\n"
        "/remove ID — отозвать доступ и удалить данные\n\n"
        "⚙️ Управление\n"
        "/timer — расписание проверок\n"
        "/log — журнал событий\n"
        "/version — версия бота\n"
        "/restart — перезапустить службы\n"
        "/update — обновить код"
    )
    UNKNOWN = "❔ Неизвестная команда\nСписок команд — /help"

    LOGIN_HELP = (
        "🔑 Вход в Magic Rust\n"
        "Войдите на magicrust.gg через Steam. Затем выберите один способ подключения.\n\n"
        "1. Из браузера · /paste\n"
        "Скопируйте ключ сессии на компьютере. Устанавливать ничего не нужно.\n\n"
        "2. Через скрипт · /cookies\n"
        "Скрипт сохранит сессию в cookies.json. Пришлите файл в этот чат.\n\n"
        "3. Через расширение\n"
        "Выгрузите cookies только для magicrust.gg в формате JSON и пришлите файл.\n\n"
        "🔒 Ключ и файл дают доступ к аккаунту. Используйте только личный чат с ботом. "
        "Не отправляйте пароль или код Steam Guard."
    )
    PASTE_HELP = (
        "🔑 Вход через браузер\n"
        "1. На компьютере войдите на magicrust.gg через Steam.\n"
        "2. Нажмите F12 и откройте нужную вкладку.\n\n"
        "Chrome, Edge, Opera\nApplication → Storage → Cookies → https://magicrust.gg\n\n"
        "Firefox\nStorage → Cookies → magicrust.gg\n\n"
        "3. Найдите magicrust_session и скопируйте всё значение из столбца Value.\n"
        "4. Отправьте его отдельным сообщением только в личный чат с ботом.\n\n"
        "🔒 Это ключ от аккаунта. После импорта проверьте, что сообщение удалено.\n"
        "Другие способы входа — /login"
    )
    PASTE_NO_SESSION = "⚠️ Не найден ключ {name}\nУдалите сообщение и повторите шаги из /paste."
    SECRET_HIDDEN = "\n\n🔒 Сообщение с данными входа удалено."
    SECRET_STAYS = "\n\n⚠️ Удалите сообщение с данными входа вручную."
    TOOL_CAPTION = (
        "🔑 Вход через скрипт\n"
        "Сохраните файл на компьютере с Python 3. Откройте терминал в папке с файлом.\n\n"
        "macOS и Linux\npython3 get-cookies.py\n\nWindows\npython get-cookies.py\n\n"
        "Войдите через Steam в окне браузера или выберите готовую сессию Firefox. "
        "Рядом со скриптом появится cookies.json. Отправьте его только в личный чат с ботом."
    )
    TOOL_MISSING = "⚠️ Скрипт недоступен\nСообщите администратору или используйте /paste."
    TOOL_NOT_SENT = "⚠️ Файл не отправлен\nПовторите /cookies чуть позже."

    NO_ACCESS = "🔒 Заявка на рассмотрении\nВаш ID · {id}\nКогда администратор одобрит заявку, я сообщу."
    ACCESS_REQUEST = "👤 Новая заявка\n{who}\n\nЧтобы выдать доступ, отправьте команду\n/approve {id}"
    ADMIN_ONLY = "🔒 Только для администратора\nВаши команды — /help"
    ACCESS_GRANTED = "✅ Доступ открыт\nТеперь подключите аккаунт Magic Rust."
    ACCESS_REVOKED = "🔒 Доступ закрыт\nДанные вашей сессии удалены с сервера."
    USAGE_ID = "👤 Укажите числовой ID игрока\nНапример, {command} 123456789\nСписок игроков — /users"
    BAD_ID = "⚠️ Неверный ID · {value}\nСкопируйте числовой ID из /users."
    ADDED = "✅ Доступ открыт\n{who}"
    ALREADY_ADDED = "ℹ️ Доступ уже открыт\n{who}"
    REMOVED = "✅ Доступ закрыт\nДанные игрока {id} удалены."
    NOT_A_USER = "⚠️ Игрок {id} не найден\nПроверьте ID в /users."
    SELF_REMOVE = "🔒 Администратора нельзя удалить через бота\nСписок администраторов задан в .env."
    USERS_HEAD = "👥 Игроки · {count}"
    USERS_ROW = "\n{who}{admin}\n↳ {status}"
    USERS_ADMIN_MARK = " · админ"
    USERS_NO_SESSION = "нет сессии"
    USERS_IDLE = "ожидает проверки"
    USERS_NEXT = "попытка через {left}"
    USERS_OPENS = " · кейсов {opens}"
    PENDING_HEAD = "📥 Заявки · {count}"
    PENDING_ROW = "\n{who}\n/approve {id}"
    NO_USERS = "👥 Игроков пока нет"

    PUSH_OPENED = "🎁 Кейс открыт\n{result}"
    PUSH_SESSION_LOST = "🔑 Вход не подтверждён\nВойдите снова через /login, чтобы возобновить открытия."
    NO_SESSION_YET = "🔑 Аккаунт не подключён\nВойдите через /login. После входа я начну проверять кейс."
    NEVER_OPENED = "Открытий пока нет."
    LAST_OPEN = "Последнее открытие · {when}"
    NEXT_TRY = "⏳ Следующая попытка\n{when} · через {left}"
    NEXT_TRY_SOON = "⏳ Следующая попытка\nПри ближайшей проверке по таймеру."
    LAST_SILVER = "Выигрыш · {silver} серебра"
    TOTAL_OPENS = "Кейсов открыто · {opens}"
    TOTAL_SILVER = "\nСеребра собрано · {silver}"
    LAST_STATUS = "Последняя попытка · {status}"
    NEVER_OPENED_DOT = "🎁 Открытий пока нет\nРасписание и состояние аккаунта — /status"
    LAST_WIN_AT = "🎁 Последнее открытие\n{win}\n{when}"
    LAST_WIN = "🎁 Последнее открытие\n{win}"

    NO_HISTORY = "📊 История пока пуста\nПосле первого открытия здесь появятся выигрыши.\nРасписание — /status"
    HISTORY_HEAD = "📊 История открытий · {count} {word}"
    HISTORY_ROW = "{when}  →  {value}"
    HISTORY_SILVER = "+{silver}"
    HISTORY_UNKNOWN = "нет данных"
    AVERAGE = "\n🪙 По известным выигрышам\nВ среднем · {silver}"
    BEST_WORST = "Минимум · {worst}\nМаксимум · {best}"
    GRAND_TOTAL = "\n🏆 За всё время\n{silver} серебра за {opens} {word}"
    LOG_HEAD = "📋 Журнал событий"
    TIMER_HEAD = "🕒 Расписание проверок\n"
    CHECK_OK = "✅ Сессия активна{nickname}\nРасписание и результаты — /status"
    CHECK_FAILED = "⚠️ Не удалось проверить вход\nПовторите /check позже."
    IMPORTED = "✅ Аккаунт подключён\nПроверить расписание — /status\nПопробовать открыть кейс — /run"
    GUEST = "🔑 Сайт не распознал вход\nВойдите на magicrust.gg и повторите /login."
    IMPORT_FAILED = "⚠️ Не удалось подключить аккаунт\nПовторите /login чуть позже."
    EMPTY_LOG = "📋 Журнал пока пуст"
    VERSION = "⚙️ Версия бота\n{version}\n\nСписок команд — /help"
    ACK_RUN = "⏳ Проверяю доступность кейса…"
    ACK_CHECK = "⏳ Проверяю вход на сайт…"
    ACK_TIMER = "⏳ Смотрю расписание…"
    ACK_RESTART = "⏳ Запрашиваю перезапуск…"
    ACK_UPDATE = "⏳ Запрашиваю обновление…"

    TOO_EARLY = "⏳ Следующая попытка\n{when}\nДо попытки · {left}\n\nПропустить ожидание бота — /run force"
    OPENED = "🎁 Кейс открыт\n{win}"
    OPENED_NO_DETAILS = "Сумма выигрыша неизвестна."
    FAILED_SESSION = PUSH_SESSION_LOST
    FAILED_COOLDOWN = "⏳ Кейс на перезарядке\nСайт пока не разрешает повторное открытие."
    FAILED_UNKNOWN = "⚠️ Не удалось открыть кейс\nПроверьте вход через /check или повторите /run позже."
    NEXT_AFTER = "\n\n⏳ Следующая попытка\n{when} · через {left}"

    COOKIES_EXPECTED = "📎 Нужен файл cookies.json\nКак получить файл — /login"
    COOKIES_TOO_BIG = "⚠️ Файл больше 1 МБ\nВыгрузите данные только для magicrust.gg."
    COOKIES_NOT_FETCHED = "⚠️ Не удалось скачать файл из Telegram\nОтправьте его ещё раз."
    COOKIES_UNREADABLE = "⚠️ Не удалось прочитать файл\nПовторно выгрузите cookies в формате JSON."
    COOKIES_WRONG_SHAPE = "⚠️ Неверный формат JSON\nНужен список cookies. Инструкция — /login"
    COOKIES_NOT_OURS = "⚠️ Нет данных для magicrust.gg\nВойдите на сайт и повторите экспорт по инструкции /login."

    NO_PROGRAM = "⚠️ Программа недоступна · {program}"
    TIMED_OUT = "⌛ Время ожидания истекло · {minutes} мин\nПовторите команду позже."
    DONE = "✅ Готово"
    EXIT_CODE = "\n\n⚠️ Код ошибки · {code}"
    NO_GIT = "Версия сборки неизвестна."
    QUEUED = "✅ Команда /{action} принята\\nРезультат появится в /version."
    ALREADY_QUEUED = "⏳ Команда уже в очереди\\nПроверить результат — /version"
    CONTROL_FAILED = "⚠️ Не удалось передать команду серверу. Проверьте службу magicrust-control."
    NEED_ROOT = "🔒 Управление сервером отключено\nДля этой операции нужен доступ к серверу по SSH."


#вывод команд в терминале.
class Cli:
    LOGIN_STEPS = (
        "\nОткроется окно браузера.\n"
        "  1. Нажмите «Войти» → «Войти через Steam».\n"
        "  2. Введите логин, пароль и код Steam Guard.\n"
        "     Пароль скриптом не читается и не сохраняется, остаётся только cookie сайта.\n"
        "  3. Дождитесь возврата на magicrust.gg, окно закроется автоматически.\n"
        "Закройте плашку про cookie кнопкой «Ok»: профиль запомнит это,\n"
        "и она перестанет перекрывать страницу при автозапусках.\n"
    )
    LOGIN_DONE = "\nГотово. Проверка: {mr} status\n"
    LOGIN_TIMEOUT = "вход не завершён за 15 минут"

    SESSION_OK = "Сессия активна{nickname}"
    SESSION_NICKNAME = " — {nickname}"
    SESSION_NONE = "Сессия неактивна. Для входа выполните {mr} login"
    STATUS_LAST_OPEN = "Последнее открытие · {when}"
    STATUS_NEVER = "ещё не открывался"
    STATUS_WIN = "Выигрыш · {win}"
    STATUS_ATTEMPT = "Последняя попытка · {status}"
    STATUS_NEXT = "Следующая попытка · {when} (через {left})"

    COOKIES_SAVED = "Сохранено куки: {count} → {path}"
    COOKIES_HINT = "Отправьте файл боту в Telegram или выполните: mr import-cookies cookies.json"
    COOKIES_IMPORTED = "Сессия перенесена."
    COOKIES_GUEST = "Куки загружены, но сессия гостевая — требуется login"
    COOKIES_EMPTY = "В файле нет куки magicrust.gg."
    NO_SUCH_USER = "Игрок {id} не найден в реестре."

#подсказка, которую Telegram показывает при вводе «/»
class Menu:

    USER = [
        ("status", "🕒 Расписание и итоги"),
        ("last", "🎁 Последний выигрыш"),
        ("stats", "📊 История и средний выигрыш"),
        ("run", "🎲 Попробовать открыть кейс"),
        ("check", "✅ Проверить вход на сайт"),
        ("paste", "🔑 Войти с ключом сессии"),
        ("cookies", "📎 Получить скрипт для входа"),
        ("login", "🔐 Все способы входа"),
        ("help", "📖 Список команд"),
    ]

    ADMIN = USER + [
        ("users", "👥 Игроки и заявки"),
        ("approve", "➕ Выдать доступ по ID"),
        ("remove", "➖ Удалить игрока и его данные"),
        ("timer", "🕒 Расписание проверок"),
        ("log", "📋 Журнал событий"),
        ("restart", "🔄 Перезапустить службы"),
        ("update", "📦 Обновить код"),
        ("version", "⚙️ Версия бота"),
    ]


class Words:
    OPENINGS = ("открытие", "открытия", "открытий")
    CASES = ("кейс", "кейса", "кейсов")


class Time:
    NOW = "сейчас"
    HOURS_MINUTES = "{hours} ч {minutes} мин"
    MINUTES = "{minutes} мин"
    UNKNOWN_DATE = "—"
    DATE_FORMAT = "%d.%m в %H:%M"
