import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# 1. ដាក់ Token របស់ Bot អ្នកនៅទីនេះ (ទាញពី @BotFather)
BOT_TOKEN = "9077028359:AAEBbXxzdmJ4iEkPk33LqG9ql8OPxQX3vAk"
ADMIN_USERNAME = "@lavpnff"  # ដាក់ Username អ្នកលក់/Admin

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="HTML")

# ទិន្នន័យសាកល្បងគណនីអ្នកប្រើ (អាចភ្ជាប់ Database ក្រោយ)
users_balance = {}

# ================= ប៊ូតុងមេ (រូបភាពទី 1) =================
def main_menu_keyboard():
    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row(
        KeyboardButton("👤 គណនី"),
        KeyboardButton("💳 បញ្ចូលទឹកប្រាក់")
    )
    markup.row(KeyboardButton("🛍️ សេវាកម្ម"))
    markup.row(
        KeyboardButton("📥 ប្រតិកម្មថ្មីៗ"),
        KeyboardButton("📩 ជំនួយ")
    )
    markup.row(KeyboardButton("🌐 ភាសា"))
    markup.row(KeyboardButton("📖 របៀបប្រើ"))
    return markup

# ================= ប៊ូតុងប្រភេទសេវាកម្ម (រូបភាពទី 3 + បន្ថែម FF & VPN) =================
def category_inline_keyboard():
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("🦅 Mobile legend Hack iOS", callback_data="cat_ml"),
        InlineKeyboardButton("🟦 Certificate", callback_data="cat_cert"),
        InlineKeyboardButton("⚠️ កំពុង update [កំពុង Update]", callback_data="cat_updating"),
        InlineKeyboardButton("🔥 Oxide iOS", callback_data="cat_oxide"),
        InlineKeyboardButton("⚠️ Phantom VIP IOS & ANDROID [កំពុង Update]", callback_data="cat_updating"),
        InlineKeyboardButton("⚠️ ULTIMA Free Fire [កំពុង Update]", callback_data="cat_updating"),
        InlineKeyboardButton("⚠️ PRIME M8 VIP IOS & ANDROID [កំពុង Update]", callback_data="cat_updating"),
        
        # === បន្ថែមថ្មី៖ Mods FF និង VPN Internet ===
        InlineKeyboardButton("🔥 Mods Free Fire (FF) iOS & Android", callback_data="cat_ff_mods"),
        InlineKeyboardButton("🌐 VPN Internet (អ៊ីនធឺណិត VIP)", callback_data="cat_vpn"),
        
        InlineKeyboardButton("🔴 REZZX MOD IOS & ANDROID", callback_data="cat_rezzx"),
        InlineKeyboardButton("🛒 របៀបទិញចូលទីនេះ", callback_data="how_to_buy")
    )
    return markup

# ================= ប៊ូតុងប្រភេទ Social Media (រូបភាពទី 2) =================
def social_inline_keyboard():
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("🇰🇭 TikTok ខ្មែរ", callback_data="soc_tiktok_kh"),
        InlineKeyboardButton("🎵 TikTok", callback_data="soc_tiktok"),
        InlineKeyboardButton("🔥 TikTok View Like Small", callback_data="soc_tiktok_view"),
        InlineKeyboardButton("🔥 Telegram", callback_data="soc_telegram"),
        InlineKeyboardButton("⚡ Facebook", callback_data="soc_facebook"),
        InlineKeyboardButton("▶️ YouTube", callback_data="soc_youtube")
    )
    return markup

# ================= ប៊ូតុងរងសម្រាប់ Mods Free Fire =================
def ff_mods_keyboard():
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("📱 FF Mod Android (Auto Headshot / VIP)", callback_data="ff_android"),
        InlineKeyboardButton("🍎 FF Mod iOS (Esp / Aimlock)", callback_data="ff_ios"),
        InlineKeyboardButton("⬇️ ទាញយក App / File Mod", callback_data="ff_download"),
        InlineKeyboardButton("🛒 ទិញ Key / ឈ្នួល Mod", callback_data="ff_buy"),
        InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ", callback_data="back_category")
    )
    return markup

# ================= ប៊ូតុងរងសម្រាប់ VPN Internet =================
def vpn_keyboard():
    markup = InlineKeyboardMarkup(row_width=1)
    markup.add(
        InlineKeyboardButton("🌐 VPN Free (សាកល្បងដោយឥតគិតថ្លៃ)", callback_data="vpn_free"),
        InlineKeyboardButton("⚡ VPN VIP 1 ខែ", callback_data="vpn_1m"),
        InlineKeyboardButton("🔥 VPN VIP 3 ខែ (តម្លៃពិសេស)", callback_data="vpn_3m"),
        InlineKeyboardButton("👑 VPN VIP 1 ឆ្នាំ (Unlimited)", callback_data="vpn_1y"),
        InlineKeyboardButton("📥 របៀបដំឡើង VPN", callback_data="vpn_guide"),
        InlineKeyboardButton("🔙 ត្រឡប់ក្រោយ", callback_data="back_category")
    )
    return markup

# ================= /start =================
@bot.message_handler(commands=['start'])
def send_welcome(message):
    user_id = message.from_user.id
    if user_id not in users_balance:
        users_balance[user_id] = 0.0

    text = (
        f"👋 សូមស្វាគមន៍មកកាន់ Bot សេវាកម្ម!\n\n"
        f"🆔 លេខសម្គាល់អ្នក: <code>{user_id}</code>\n"
        f"💰 សមតុល្យ: <b>{users_balance[user_id]:.2f}$</b>\n\n"
        f"សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
    )
    bot.send_message(message.chat.id, text, reply_markup=main_menu_keyboard())

# ================= ចាប់ពាក្យប៊ូតុងមេ =================
@bot.message_handler(func=lambda msg: msg.text in [
    "👤 គណនី", "💳 បញ្ចូលទឹកប្រាក់", "🛍️ សេវាកម្ម",
    "📥 ប្រតិកម្មថ្មីៗ", "📩 ជំនួយ", "🌐 ភាសា", "📖 របៀបប្រើ"
])
def handle_main_buttons(message):
    text = message.text
    user_id = message.from_user.id

    if text == "👤 គណនី":
        bal = users_balance.get(user_id, 0.0)
        bot.send_message(message.chat.id, f"👤 <b>ព័ត៌មានគណនី</b>\n\n🆔 ID: <code>{user_id}</code>\n💰 ទឹកប្រាក់: <b>{bal:.2f}$</b>")

    elif text == "💳 បញ្ចូលទឹកប្រាក់":
        bot.send_message(
            message.chat.id,
            f"💳 <b>បញ្ចូលទឹកប្រាក់</b>\n\n"
            f"សូមផ្ញើប្រាក់មកកាន់៖\n"
            f"• ABA/Wing: <code>012345678</code> (ឈ្មោះគណនី)\n"
            f"បន្ទាប់មកផ្ញើរូបភាព Slip មកកាន់ {ADMIN_USERNAME}"
        )

    elif text == "🛍️ សេវាកម្ម":
        bot.send_message(message.chat.id, "🛒 <b>Choose a category</b>", reply_markup=category_inline_keyboard())
        bot.send_message(message.chat.id, "📱 <b>សេវាកម្ម Social Media</b>", reply_markup=social_inline_keyboard())

    elif text == "📥 ប្រតិកម្មថ្មីៗ":
        bot.send_message(message.chat.id, "📥 <b>ប្រតិកម្មថ្មីៗ</b>\n\nមិនទាន់មានប្រតិកម្មថ្មីៗនៅឡើយទេ។")

    elif text == "📩 ជំនួយ":
        bot.send_message(message.chat.id, f"📩 <b>ជំនួយ / Support</b>\n\nសូមទាក់ទង Admin: {ADMIN_USERNAME}")

    elif text == "🌐 ភាសា":
        bot.send_message(message.chat.id, "🌐 <b>ភាសា</b>\n\nបច្ចុប្បន្ន៖ ខ្មែរ 🇰🇭 / English 🇺🇸")

    elif text == "📖 របៀបប្រើ":
        bot.send_message(
            message.chat.id,
            "📖 <b>របៀបប្រើប្រាស់ Bot</b>\n\n"
            "1️⃣ ចុច <b>🛍️ សេវាកម្ម</b> ដើម្បីមើលប្រភេទ\n"
            "2️⃣ ជ្រើសរើស <b>🔥 Mods Free Fire</b> ឬ <b>🌐 VPN Internet</b>\n"
            "3️⃣ ចុចទិញ ឬទាញយក File\n"
            "4️⃣ បញ្ចូលទឹកប្រាក់តាម <b>💳 បញ្ចូលទឹកប្រាក់</b>"
        )

# ================= ចាប់ព្រឹត្តិការណ៍ Inline Buttons =================
@bot.callback_query_handler(func=lambda call: True)
def handle_callbacks(call):
    bot.answer_callback_query(call.id)

    # --- ប្រភេទក្នុង Choose a category ---
    if call.data == "cat_ff_mods":
        text = (
            "🔥 <b>Mods Free Fire (FF) iOS & Android</b>\n\n"
            "សូមជ្រើសរើសប្រភេទដែលអ្នកចង់បាន៖\n"
            "• Auto Headshot / Aimlock / Esp\n"
            "• គាំទ្រទាំង Android និង iOS"
        )
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=ff_mods_keyboard())

    elif call.data == "cat_vpn":
        text = (
            "🌐 <b>VPN Internet (អ៊ីនធឺណិត VIP)</b>\n\n"
            "ល្បឿនលឿន មិនរអាក់រអួល សម្រាប់លេងเกม/មើល TikTok/YouTube។\n"
            "សូមជ្រើសរើសកញ្ចប់៖"
        )
        bot.edit_message_text(text, call.message.chat.id, call.message.message_id, reply_markup=vpn_keyboard())

    elif call.data == "cat_updating":
        bot.send_message(call.message.chat.id, "⚠️ ប្រភេទនេះកំពុង <b>Update</b> សូមរង់ចាំបន្តិច ឬទាក់ទង Admin។")

    elif call.data in ["cat_ml", "cat_oxide", "cat_rezzx", "cat_cert"]:
        bot.send_message(
            call.message.chat.id,
            f"✅ អ្នកបានជ្រើសរើស៖ <b>{call.data.replace('cat_', '').upper()}</b>\n"
            f"តម្លៃ៖ សូមទាក់ទង {ADMIN_USERNAME} ដើម្បីទិញ។"
        )

    elif call.data == "how_to_buy":
        bot.send_message(
            call.message.chat.id,
            "🛒 <b>របៀបទិញចូលទីនេះ</b>\n\n"
            "1. ជ្រើសរើសផលិតផល\n"
            "2. បញ្ចូលទឹកប្រាក់\n"
            "3. ផ្ញើ Slip ទៅ Admin\n"
            "4. ទទួល File / Key ភ្លាមៗ"
        )

    # --- ម៉ឺនុយរង Mods FF ---
    elif call.data == "ff_android":
        bot.send_message(
            call.message.chat.id,
            "📱 <b>FF Mod Android (VIP)</b>\n\n"
            "• Auto Headshot 100%\n"
            "• No Recoil / Aimlock\n"
            "• គ្មាន Ban\n\n"
            "⬇️ <b>Link ទាញយក៖</b> https://example.com/ff-android-mod\n"
            "🔑 ត្រូវការ Key? ចុច 'ទិញ Key / ឈ្នួល Mod'"
        )
    elif call.data == "ff_ios":
        bot.send_message(
            call.message.chat.id,
            "🍎 <b>FF Mod iOS</b>\n\n"
            "• Esp Line / Box\n"
            "• Aimlock / Headshot\n"
            "• ដំឡើងតាម E-Sign / Sideloadly\n\n"
            "⬇️ <b>Link ទាញយក៖</b> https://example.com/ff-ios-mod"
        )
    elif call.data == "ff_download":
        bot.send_message(
            call.message.chat.id,
            "⬇️ <b>File Mod Free Fire</b>\n\n"
            "APK Android: https://example.com/ff.apk\n"
            "IPA iOS: https://example.com/ff.ipa\n\n"
            "⚠️ សូមអានរបៀបដំឡើងឲ្យបានត្រឹមត្រូវមុនប្រើ។"
        )
    elif call.data == "ff_buy":
        bot.send_message(
            call.message.chat.id,
            f"🛒 <b>ទិញ Key / ឈ្នួល Mod FF</b>\n\n"
            f"• 1 ថ្ងៃ: 0.50$\n• 7 ថ្ងៃ: 2.00$\n• 30 ថ្ងៃ: 5.00$\n\n"
            f"សូមទាក់ទង Admin: {ADMIN_USERNAME}"
        )

    # --- ម៉ឺនុយរង VPN ---
    elif call.data == "vpn_free":
        bot.send_message(
            call.message.chat.id,
            "🌐 <b>VPN Free (សាកល្បង)</b>\n\n"
            "📥 ទាញយក App: https://example.com/vpn-free.apk\n"
            "⚙️ Server: Free KH / SG\n"
            "⏳ ប្រើបាន 24 ម៉ោង"
        )
    elif call.data in ["vpn_1m", "vpn_3m", "vpn_1y"]:
        plans = {
            "vpn_1m": ("1 ខែ", "2.00$"),
            "vpn_3m": ("3 ខែ", "5.00$"),
            "vpn_1y": ("1 ឆ្នាំ", "15.00$")
        }
        plan_name, price = plans[call.data]
        bot.send_message(
            call.message.chat.id,
            f"🌐 <b>VPN VIP ({plan_name})</b>\n"
            f"💰 តម្លៃ៖ <b>{price}</b>\n\n"
            f"📥 Config/App: https://example.com/vpn-vip\n"
            f"📩 បង់ប្រាក់រួចផ្ញើ Slip មក {ADMIN_USERNAME} ដើម្បីបើក Key។"
        )
    elif call.data == "vpn_guide":
        bot.send_message(
            call.message.chat.id,
            "📖 <b>របៀបដំឡើង VPN</b>\n\n"
            "1. ទាញយក App តាម Link\n"
            "2. បើក App រួច Import Config\n"
            "3. ចុច Connect រួចរីករាយ!"
        )

    # --- ប៊ូតុង Social Media (រូបភាពទី 2) ---
    elif call.data.startswith("soc_"):
        service = call.data.replace("soc_", "").upper()
        bot.send_message(
            call.message.chat.id,
            f"📱 <b>សេវាកម្ម {service}</b>\n\n"
            f"សូមបញ្ជាក់ប្រភេទ និងបរិមាណ (ឧ. View/Like/Follow) ដើម្បីទទួលតម្លៃ។"
        )

    # --- ត្រឡប់ក្រោយ ---
    elif call.data == "back_category":
        bot.edit_message_text(
            "🛒 <b>Choose a category</b>",
            call.message.chat.id,
            call.message.message_id,
            reply_markup=category_inline_keyboard()
        )

# ================= ដំណើរការ Bot =================
print("Bot កំពុងដំណើរការ...")
bot.infinity_polling()