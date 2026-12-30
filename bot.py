import os
import sqlite3
import telebot
from telebot import types

BOT_TOKEN = os.getenv("BOT_TOKEN", "9077028359:AAEBbXxzdmJ4iEkPk33LqG9ql8OPxQX3vAk")
ADMIN_USERNAME = "lavpnff"
ADMIN_ID = int(os.getenv("ADMIN_ID", "9076639292"))

if not BOT_TOKEN or "ដាក់_TOKEN" in BOT_TOKEN:
    print("❌ សូមដាក់ BOT_TOKEN ជាមុនសិន!")
    exit(1)

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="Markdown")

conn = sqlite3.connect("smm_bot.db", check_same_thread=False)
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY,
    balance REAL DEFAULT 0.0,
    lang TEXT DEFAULT 'km'
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    service TEXT,
    link TEXT,
    quantity INTEGER,
    price REAL,
    status TEXT DEFAULT 'Pending'
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS vpn_free (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    link TEXT
)
""")
cursor.execute("""
CREATE TABLE IF NOT EXISTS ff_mods (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    content TEXT
)
""")

# VPN FREE គំរូ
cursor.execute("SELECT COUNT(*) FROM vpn_free")
if cursor.fetchone()[0] == 0:
    cursor.executemany(
        "INSERT INTO vpn_free (name, link) VALUES (?, ?)",
        [
            ("VPN FREE #1 (V2Ray)", "https://t.me/lavpnff"),
            ("VPN FREE #2 (OpenVPN)", "https://t.me/lavpnff"),
            ("VPN FREE #3 (HTTP Injector)", "https://t.me/lavpnff"),
        ],
    )

# MODS FF គំរូ
cursor.execute("SELECT COUNT(*) FROM ff_mods")
if cursor.fetchone()[0] == 0:
    cursor.executemany(
        "INSERT INTO ff_mods (name, content) VALUES (?, ?)",
        [
            ("🔥 FF Auto Headshot (Mod Menu APK)", "https://t.me/lavpnff"),
            ("🛡️ FF Anti-Ban Config", "https://t.me/lavpnff"),
            ("🎯 FF Regedit / Sensitivity", "https://t.me/lavpnff"),
        ],
    )
conn.commit()


def is_admin(message):
    return (
        message.from_user.username
        and message.from_user.username.lower() == ADMIN_USERNAME.lower()
    )


def get_user(uid):
    cursor.execute("INSERT OR IGNORE INTO users (user_id) VALUES (?)", (uid,))
    conn.commit()
    cursor.execute("SELECT balance, lang FROM users WHERE user_id=?", (uid,))
    return cursor.fetchone()


def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.row(
        types.KeyboardButton("👤 គណនី"),
        types.KeyboardButton("💳 បញ្ចូលទឹកប្រាក់"),
    )
    markup.row(
        types.KeyboardButton("🛍️ សេវាកម្ម"),
        types.KeyboardButton("🔐 VPN FREE"),
    )
    markup.row(
        types.KeyboardButton("📥 ប្រវត្តិកម្មង់"),
        types.KeyboardButton("📩 ជំនួយ"),
    )
    markup.row(types.KeyboardButton("🌐 ភាសា"))
    markup.row(types.KeyboardButton("📖 របៀបប្រើ"))
    return markup


@bot.message_handler(commands=["start"])
def start(message):
    uid = message.from_user.id
    get_user(uid)
    bot.send_message(
        uid,
        "👋 សូមស្វាគមន៍មកកាន់ ND SMM / QU VPN/MODS Bot!\n\n"
        "🎮 MODS FF\n"
        "🔐 VPN FREE\n"
        "🔥 TikTok / Facebook / YouTube / Telegram\n\n"
        "📦 សូមជ្រើសរើសម៉ឺនុយខាងក្រោម 👇",
        reply_markup=main_menu(),
    )


# ===== 🛍️ សេវាកម្ម (Platforms ដូចរូបភាព + MODS FF) =====
@bot.message_handler(func=lambda m: m.text in ["🛍️ សេវាកម្ម", "🛍️ Services"])
def services(message):
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton("🇰🇭 TikTok ខ្មែរ", callback_data="plat_tiktok_kh"),
        types.InlineKeyboardButton("🎵 TikTok", callback_data="plat_tiktok"),
        types.InlineKeyboardButton(
            "🔥 TikTok View Like Small", callback_data="plat_tiktok_small"
        ),
        types.InlineKeyboardButton("🔥 Telegram", callback_data="plat_telegram"),
        types.InlineKeyboardButton("⚡ Facebook", callback_data="plat_facebook"),
        types.InlineKeyboardButton("YouTube", callback_data="plat_youtube"),
        types.InlineKeyboardButton("🎮 MODS FF", callback_data="plat_mods_ff"),
        types.InlineKeyboardButton("❌ ហោះបោះ", callback_data="close_menu"),
    )
    bot.send_message(
        message.chat.id,
        "🛍️ សេវាកម្ម\n\n"
        "📱 សូមជ្រើសរើស platform ខាងក្រោម 👇",
        reply_markup=markup,
    )


@bot.callback_query_handler(func=lambda c: c.data == "close_menu")
def close_menu(call):
    bot.answer_callback_query(call.id, "បានបិទម៉ឺនុយ")
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        bot.edit_message_reply_markup(
            call.message.chat.id, call.message.message_id, reply_markup=None
        )


# ===== 🎮 MODS FF =====
def show_ff_mods(chat_id):
    cursor.execute("SELECT id, name FROM ff_mods ORDER BY id ASC")
    rows = cursor.fetchall()
    markup = types.InlineKeyboardMarkup(row_width=1)
    for mid, name in rows:
        markup.add(types.InlineKeyboardButton(f"🎮 {name}", callback_data=f"ffmod_{mid}"))
    markup.add(types.InlineKeyboardButton("⬅️ ត្រឡប់ក្រោយ", callback_data="back_services"))
    bot.send_message(
        chat_id,
        "🎮 *MODS FF (Free Fire)*\n\n📦 សូមជ្រើសរើស Mod ខាងក្រោម 👇",
        reply_markup=markup,
    )


@bot.callback_query_handler(func=lambda c: c.data == "plat_mods_ff")
def cb_mods_ff(call):
    bot.answer_callback_query(call.id)
    show_ff_mods(call.message.chat.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("ffmod_"))
def cb_get_ffmod(call):
    mid = int(call.data.split("_")[1])
    cursor.execute("SELECT name, content FROM ff_mods WHERE id=?", (mid,))
    row = cursor.fetchone()
    bot.answer_callback_query(call.id)
    if not row:
        bot.send_message(call.message.chat.id, "❌ រកមិនឃើញ Mod នេះទេ!")
        return
    name, content = row
    bot.send_message(
        call.message.chat.id,
        f"🎮 *{name}*\n\n"
        f"🔗 Link / ព័ត៌មាន៖ {content}\n\n"
        f"📩 ទាក់ទង Admin៖ @{ADMIN_USERNAME}",
        disable_web_page_preview=True,
    )


@bot.callback_query_handler(func=lambda c: c.data == "back_services")
def back_services(call):
    bot.answer_callback_query(call.id)
    services(call.message)


# ===== សេវាកម្ម SMM (TikTok, FB, YT, TG) =====
PLATFORM_NAMES = {
    "plat_tiktok_kh": "🇰🇭 TikTok ខ្មែរ",
    "plat_tiktok": "🎵 TikTok",
    "plat_tiktok_small": "🔥 TikTok View Like Small",
    "plat_telegram": "🔥 Telegram",
    "plat_facebook": "⚡ Facebook",
    "plat_youtube": "YouTube",
}


@bot.callback_query_handler(func=lambda c: c.data in PLATFORM_NAMES)
def select_platform(call):
    bot.answer_callback_query(call.id)
    service_name = PLATFORM_NAMES[call.data]
    msg = bot.send_message(
        call.message.chat.id,
        f"📱 *{service_name}*\n\n🔗 សូមផ្ញើ Link របស់អ្នក៖",
    )
    bot.register_next_step_handler(msg, ask_qty, service_name)


def ask_qty(message, service_name):
    link = message.text.strip() if message.text else ""
    msg = bot.send_message(message.chat.id, "🔢 សូមបញ្ចូលចំនួន (ឧ. 1000):")
    bot.register_next_step_handler(msg, confirm_order, service_name, link)


def confirm_order(message, service_name, link):
    try:
        qty = int(message.text.strip())
        if qty <= 0:
            raise ValueError
    except (ValueError, AttributeError):
        bot.send_message(message.chat.id, "❌ សូមបញ្ចូលជាលេខតែប៉ុណ្ណោះ!", reply_markup=main_menu())
        return

    uid = message.from_user.id
    balance, _ = get_user(uid)
    price = (qty / 1000) * 0.50

    if balance < price:
        bot.send_message(
            uid,
            f"❌ ទឹកប្រាក់មិនគ្រប់គ្រាន់! តម្លៃ ${price:.2f} តែអ្នកមាន ${balance:.2f}\n"
            f"📩 ទាក់ទង Admin៖ @{ADMIN_USERNAME}",
            reply_markup=main_menu(),
        )
        return

    new_bal = balance - price
    cursor.execute("UPDATE users SET balance=? WHERE user_id=?", (new_bal, uid))
    cursor.execute(
        "INSERT INTO orders (user_id, service, link, quantity, price) VALUES (?, ?, ?, ?, ?)",
        (uid, service_name, link, qty, price),
    )
    conn.commit()
    bot.send_message(
        uid,
        f"✅ កម្មង់បានជោគជ័យ!\n📱 សេវាកម្ម: {service_name}\n🔗 Link: {link}\n"
        f"🔢 ចំនួន: {qty}\n💵 តម្លៃ: ${price:.2f}\n💰 ទឹកប្រាក់នៅសល់: ${new_bal:.2f}",
        reply_markup=main_menu(),
    )


# ===== 💳 បញ្ចូលទឹកប្រាក់ (QR + Confirm) =====
@bot.message_handler(func=lambda m: m.text in ["💳 បញ្ចូលទឹកប្រាក់", "💳 Deposit"])
def deposit(message):
    uid = message.from_user.id
    get_user(uid)
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(
        types.InlineKeyboardButton(
            "✅ បញ្ជាក់ការបញ្ចូលប្រាក់ (Confirm)", callback_data="confirm_deposit"
        ),
        types.InlineKeyboardButton("📩 ទាក់ទង Admin", url=f"https://t.me/{ADMIN_USERNAME}"),
    )
    caption = (
        "💳 *បញ្ចូលទឹកប្រាក់ (Deposit)*\n\n"
        "📲 សូម Scan QR Code ខាងក្រោម ដើម្បីផ្ទេរប្រាក់\n"
        "បន្ទាប់ពីផ្ទេររួច សូមចុចប៊ូតុង Confirm 👇"
    )
    if os.path.exists("qr.jpg"):
        with open("qr.jpg", "rb") as photo:
            bot.send_photo(uid, photo, caption=caption, reply_markup=markup)
    else:
        bot.send_message(uid, caption, reply_markup=markup)


@bot.callback_query_handler(func=lambda c: c.data == "confirm_deposit")
def confirm_deposit(call):
    bot.answer_callback_query(call.id)
    msg = bot.send_message(
        call.message.chat.id,
        "📝 សូមផ្ញើ *ចំនួនទឹកប្រាក់* ឬ *រូបភាព Slip* ដែលបានផ្ទេរ៖",
    )
    bot.register_next_step_handler(msg, receive_deposit_proof)


def receive_deposit_proof(message):
    uid = message.from_user.id
    uname = message.from_user.username or "គ្មាន Username"
    bot.send_message(
        uid,
        f"✅ បានទទួលព័ត៌មានហើយ! សូមរង់ចាំ Admin @{ADMIN_USERNAME} ពិនិត្យ។",
    )
    if ADMIN_ID:
        try:
            if message.photo:
                bot.send_photo(
                    ADMIN_ID,
                    message.photo[-1].file_id,
                    caption=f"💳 អ្នកសុំបញ្ចូលប្រាក់!\n👤 @{uname} (ID: `{uid}`)",
                )
            else:
                bot.send_message(
                    ADMIN_ID,
                    f"💳 អ្នកសុំបញ្ចូលប្រាក់!\n👤 @{uname} (ID: `{uid}`)\n📝 {message.text}",
                )
        except Exception:
            pass


# ===== 🔐 VPN FREE =====
def show_vpn_list(chat_id):
    cursor.execute("SELECT id, name FROM vpn_free ORDER BY id ASC")
    rows = cursor.fetchall()
    markup = types.InlineKeyboardMarkup(row_width=1)
    for vid, name in rows:
        markup.add(types.InlineKeyboardButton(f"📡 {name}", callback_data=f"vpn_{vid}"))
    bot.send_message(chat_id, "🔐 *VPN FREE*\n\n📦 សូមជ្រើសរើស 👇", reply_markup=markup)


@bot.message_handler(func=lambda m: m.text == "🔐 VPN FREE")
def vpn_button(message):
    show_vpn_list(message.chat.id)


@bot.callback_query_handler(func=lambda c: c.data.startswith("vpn_"))
def vpn_get(call):
    vid = int(call.data.split("_")[1])
    cursor.execute("SELECT name, link FROM vpn_free WHERE id=?", (vid,))
    row = cursor.fetchone()
    bot.answer_callback_query(call.id)
    if not row:
        bot.send_message(call.message.chat.id, "❌ រកមិនឃើញ!")
        return
    name, link = row
    bot.send_message(
        call.message.chat.id,
        f"🔐 *{name}*\n\n🔗 {link}\n📩 @{ADMIN_USERNAME}",
        disable_web_page_preview=True,
    )


# ===== Admin Commands =====
@bot.message_handler(commands=["addmod"])
def add_mod(message):
    if not is_admin(message):
        bot.send_message(message.chat.id, "❌ អ្នកមិនមែន Admin ទេ!")
        return
    try:
        parts = message.text.split(maxsplit=2)
        name, content = parts[1], parts[2]
    except IndexError:
        bot.send_message(message.chat.id, "📌 របៀបប្រើ៖ `/addmod <ឈ្មោះ> <Link>`")
        return
    cursor.execute("INSERT INTO ff_mods (name, content) VALUES (?, ?)", (name, content))
    conn.commit()
    bot.send_message(message.chat.id, f"✅ បានបន្ថែម MODS FF៖ *{name}*")


@bot.message_handler(commands=["delmod"])
def del_mod(message):
    if not is_admin(message):
        return
    try:
        mid = int(message.text.split()[1])
    except (IndexError, ValueError):
        bot.send_message(message.chat.id, "📌 របៀបប្រើ៖ `/delmod <ID>`")
        return
    cursor.execute("DELETE FROM ff_mods WHERE id=?", (mid,))
    conn.commit()
    bot.send_message(message.chat.id, f"✅ បានលុប Mod ID `{mid}`")


@bot.message_handler(commands=["addvpn"])
def add_vpn(message):
    if not is_admin(message):
        return
    try:
        parts = message.text.split(maxsplit=2)
        name, link = parts[1], parts[2]
    except IndexError:
        bot.send_message(message.chat.id, "📌 របៀបប្រើ៖ `/addvpn <ឈ្មោះ> <Link>`")
        return
    cursor.execute("INSERT INTO vpn_free (name, link) VALUES (?, ?)", (name, link))
    conn.commit()
    bot.send_message(message.chat.id, f"✅ បានដាក់ VPN FREE៖ *{name}*")


@bot.message_handler(commands=["delvpn"])
def del_vpn(message):
    if not is_admin(message):
        return
    try:
        vid = int(message.text.split()[1])
    except (IndexError, ValueError):
        return
    cursor.execute("DELETE FROM vpn_free WHERE id=?", (vid,))
    conn.commit()
    bot.send_message(message.chat.id, f"✅ បានលុប VPN `{vid}`")


@bot.message_handler(commands=["addbalance"])
def add_balance(message):
    if not is_admin(message):
        return
    try:
        _, target_id, amount = message.text.split()
        target_id, amount = int(target_id), float(amount)
    except ValueError:
        bot.send_message(message.chat.id, "📌 `/addbalance <user_id> <amount>`")
        return
    get_user(target_id)
    cursor.execute(
        "UPDATE users SET balance = balance + ? WHERE user_id=?", (amount, target_id)
    )
    conn.commit()
    bot.send_message(message.chat.id, f"✅ បញ្ចូល ${amount:.2f} ឱ្យ `{target_id}` រួចរាល់!")


# ===== ម៉ឺនុយផ្សេងៗ =====
@bot.message_handler(func=lambda m: m.text == "👤 គណនី")
def account(message):
    balance, _ = get_user(message.from_user.id)
    bot.send_message(
        message.chat.id,
        f"👤 គណនី\n\n🆔 ID: `{message.from_user.id}`\n💰 ទឹកប្រាក់: *${balance:.2f}*",
    )


@bot.message_handler(func=lambda m: m.text == "📥 ប្រវត្តិកម្មង់")
def history(message):
    cursor.execute(
        "SELECT service, quantity, price, status FROM orders WHERE user_id=? ORDER BY id DESC LIMIT 5",
        (message.from_user.id,),
    )
    rows = cursor.fetchall()
    if not rows:
        bot.send_message(message.chat.id, "📭 គ្មានប្រវត្តិទេ។")
        return
    text = "📥 ប្រវត្តិកម្មង់\n\n"
    for s, q, p, st in rows:
        text += f"• {s} | {q} | ${p:.2f} | {st}\n"
    bot.send_message(message.chat.id, text)


@bot.message_handler(func=lambda m: m.text == "📩 ជំនួយ")
def support(message):
    bot.send_message(message.chat.id, f"📩 ទាក់ទង Admin៖ @{ADMIN_USERNAME}")


@bot.message_handler(func=lambda m: m.text == "🌐 ភាសា")
def language(message):
    markup = types.InlineKeyboardMarkup()
    markup.add(
        types.InlineKeyboardButton("🇰🇭 ខ្មែរ", callback_data="lang_km"),
        types.InlineKeyboardButton("🇬🇧 English", callback_data="lang_en"),
    )
    bot.send_message(message.chat.id, "🌐 ជ្រើសរើសភាសា៖", reply_markup=markup)


@bot.callback_query_handler(func=lambda c: c.data.startswith("lang_"))
def set_lang(call):
    bot.answer_callback_query(call.id)
    bot.send_message(call.message.chat.id, "✅ បានប្តូរភាសា!", reply_markup=main_menu())


@bot.message_handler(func=lambda m: m.text == "📖 របៀបប្រើ")
def guide(message):
    bot.send_message(
        message.chat.id,
        "📖 របៀបប្រើ\n\n"
        "១. 🛍️ សេវាកម្ម ➔ ជ្រើស Platform ឬ 🎮 MODS FF\n"
        "២. 💳 បញ្ចូលទឹកប្រាក់ ➔ Scan QR ➔ Confirm\n"
        "៣. 🔐 VPN FREE សម្រាប់ទាញយក VPN\n"
        f"៤. ទាក់ទង Admin៖ @{ADMIN_USERNAME}",
    )


if __name__ == "__main__":
    print("✅ Bot កំពុងដំណើរការ...")
    bot.infinity_polling(timeout=10, long_polling_timeout=5)