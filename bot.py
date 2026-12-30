from telegram import Update, ReplyKeyboardMarkup, KeyboardButton
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ដាក់ Token របស់អ្នកនៅទីនេះ
TOKEN = "9077028359:AAEBbXxzdmJ4iEkPk33LqG9ql8OPxQX3vAk"

ADMIN_USERNAME = "@lavpnff"

# ---------------- ម៉ឺនុយមេ (រូបទី១) ----------------
def main_menu():
    keyboard = [
        [KeyboardButton("👤 គណនី"), KeyboardButton("💳 បញ្ចូលទឹកប្រាក់")],
        [KeyboardButton("🛍️ សេវាកម្ម")],
        [KeyboardButton("📥 ប្រតិបត្តិកម្ម"), KeyboardButton("📩 ជំនួយ")],
        [KeyboardButton("🌐 ភាសា")],
        [KeyboardButton("📖 របៀបប្រើ")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# ---------------- ម៉ឺនុយសេវាកម្ម (រូបទី២ + VPN/INTERNET/MODS FF) ----------------
def service_menu():
    keyboard = [
        [KeyboardButton("🇰🇭 TikTok ខ្មែរ")],
        [KeyboardButton("🎵 TikTok")],
        [KeyboardButton("🔥 TikTok View Like Small")],
        [KeyboardButton("🔥 Telegram")],
        [KeyboardButton("⚡ Facebook")],
        [KeyboardButton("▶️ YouTube")],
        [KeyboardButton("🔒 VPN"), KeyboardButton("🌐 INTERNET")],
        [KeyboardButton("🎮 MODS FF")],
        [KeyboardButton("🔙 ត្រឡប់ក្រោយ")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# ---------------- ម៉ឺនុយ MODS FF ថ្មី (រូបទី៣) ----------------
def mods_ff_menu():
    keyboard = [
        [KeyboardButton("🦅 Mobile legend Hack iOS")],
        [KeyboardButton("🪪 Certificate")],
        [KeyboardButton("⚠️ កំពុង update [កំពុង Update]")],
        [KeyboardButton("🔥 Oxide iOS")],
        [KeyboardButton("⚠️ Phantom VIP IOS & ANDROID [កំពុង Update]")],
        [KeyboardButton("⚠️ ULTIMA Free Fire [កំពុង Update]")],
        [KeyboardButton("⚠️ PRIME M8 VIP IOS & ANDROID [កំពុង Update]")],
        [KeyboardButton("🔴 REZZX MOD IOS & ANDROID")],
        [KeyboardButton("🛒 របៀបទិញចុចទីនេះ")],
        [KeyboardButton("🔙 ត្រឡប់ទៅសេវាកម្ម")]
    ]
    return ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

# ---------------- ពាក្យបញ្ជា /start ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = (
        "👋 សូមស្វាគមន៍មកកាន់ Bot សេវាកម្មរបស់យើងខ្ញុំ!\n"
        "សូមជ្រើសរើសម៉ឺនុយខាងក្រោម៖"
    )
    await update.message.reply_text(text, reply_markup=main_menu())

# ---------------- គ្រប់គ្រងសារ ----------------
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    # ===== ម៉ឺនុយមេ =====
    if text == "👤 គណនី":
        await update.message.reply_text(
            f"👤 ព័ត៌មានគណនី៖\n"
            f"• ID: {update.effective_user.id}\n"
            f"• សមតុល្យ: 0 រៀល\n"
            f"• ស្ថានភាព: សកម្ម",
            reply_markup=main_menu()
        )

    elif text == "💳 បញ្ចូលទឹកប្រាក់":
        await update.message.reply_text(
            f"💳 សូមផ្ទេរប្រាក់មកកាន់៖\n"
            f"• ABA: 000 000 000 (ឈ្មោះគណនី)\n"
            f"បន្ទាប់មកផ្ញើរូបភាព Slip មកទីនេះ ឬទាក់ទង {ADMIN_USERNAME}",
            reply_markup=main_menu()
        )

    elif text == "🛍️ សេវាកម្ម":
        await update.message.reply_text(
            "🛍️ សូមជ្រើសរើសប្រភេទសេវាកម្មដែលអ្នកចង់ប្រើ៖",
            reply_markup=service_menu()
        )

    elif text == "📥 ប្រតិបត្តិកម្ម":
        await update.message.reply_text("📥 មិនមានប្រតិបត្តិការថ្មីទេ។", reply_markup=main_menu())

    elif text == "📩 ជំនួយ":
        await update.message.reply_text(
            f"📩 ទាក់ទងអ្នកគ្រប់គ្រង (Admin): {ADMIN_USERNAME}",
            reply_markup=main_menu()
        )

    elif text == "🌐 ភាសា":
        await update.message.reply_text("🌐 ភាសាបច្ចុប្រែន្ត៖ ខ្មែរ 🇰🇭", reply_markup=main_menu())

    elif text == "📖 របៀបប្រើ":
        await update.message.reply_text(
            "📖 របៀបប្រើ៖\n"
            "១. ចុចលើ សេវាកម្ម\n"
            "២. ជ្រើសរើសប្រភេទដែលចង់បាន\n"
            f"៣. ធ្វើតាមការណែនាំ ឬទាក់ទង Admin {ADMIN_USERNAME}",
            reply_markup=main_menu()
        )

    # ===== ម៉ឺនុយសេវាកម្ម =====
    elif text == "🇰🇭 TikTok ខ្មែរ":
        await update.message.reply_text(f"🇰🇭 សេវាកម្ម TikTok ខ្មែរ៖ សូមទាក់ទង {ADMIN_USERNAME} ដើម្បីបញ្ជាទិញ។")

    elif text == "🎵 TikTok":
        await update.message.reply_text(f"🎵 សេវាកម្ម TikTok៖ សូមផ្ញើ Link ឬទាក់ទង {ADMIN_USERNAME}។")

    elif text == "🔥 TikTok View Like Small":
        await update.message.reply_text(f"🔥 កញ្ចប់តូច TikTok View/Like៖ សូមទាក់ទង {ADMIN_USERNAME}។")

    elif text == "🔥 Telegram":
        await update.message.reply_text(f"🔥 សេវាកម្ម Telegram៖ សូមទាក់ទង {ADMIN_USERNAME}។")

    elif text == "⚡ Facebook":
        await update.message.reply_text(f"⚡ សេវាកម្ម Facebook៖ សូមទាក់ទង {ADMIN_USERNAME}។")

    elif text == "▶️ YouTube":
        await update.message.reply_text(f"▶️ សេវាកម្ម YouTube៖ សូមទាក់ទង {ADMIN_USERNAME}។")

    elif text == "🔒 VPN":
        await update.message.reply_text(
            f"🔒 សេវាកម្ម VPN៖\n"
            f"• VPN 1 ខែ / 3 ខែ / 1 ឆ្នាំ\n"
            f"សូមទាក់ទង Admin {ADMIN_USERNAME} ដើម្បីទទួលបាន Config/App។"
        )

    elif text == "🌐 INTERNET":
        await update.message.reply_text(
            f"🌐 សេវាកម្ម INTERNET៖\n"
            f"• កញ្ចប់ Internet/Data តាមប្រតិបត្តិករ\n"
            f"សូមបញ្ជាក់ ឬទាក់ទង {ADMIN_USERNAME}។"
        )

    # ===== បើកម៉ឺនុយ MODS FF ថ្មី =====
    elif text == "🎮 MODS FF":
        await update.message.reply_text(
            "🛒 Choose a category",
            reply_markup=mods_ff_menu()
        )

    # ===== ជម្រើសក្នុង MODS FF =====
    elif text == "🦅 Mobile legend Hack iOS":
        await update.message.reply_text(
            f"🦅 Mobile legend Hack iOS\n"
            f"• ស្ថានភាព៖ អាចប្រើបាន ✅\n"
            f"• តម្លៃ/ការណែនាំ៖ សូមទាក់ទង Admin {ADMIN_USERNAME}"
        )

    elif text == "🪪 Certificate":
        await update.message.reply_text(
            f"🪪 Certificate (E-Sign)\n"
            f"• សេវាកម្មចុះហត្ថលេខា Certificate\n"
            f"• សូមទាក់ទង Admin {ADMIN_USERNAME} ដើម្បីដំណើរការ។"
        )

    elif text == "⚠️ កំពុង update [កំពុង Update]":
        await update.message.reply_text(
            f"⚠️ បច្ចុប្បន្នកំពុង Update!\n"
            f"សូមរង់ចាំ ឬទាក់ទង Admin {ADMIN_USERNAME} សម្រាប់ព័ត៌មានបន្ថែម។"
        )

    elif text == "🔥 Oxide iOS":
        await update.message.reply_text(
            f"🔥 Oxide iOS\n"
            f"• ស្ថានភាព៖ អាចប្រើបាន ✅\n"
            f"• សូមទាក់ទង Admin {ADMIN_USERNAME} ដើម្បីទិញ។"
        )

    elif text == "⚠️ Phantom VIP IOS & ANDROID [កំពុង Update]":
        await update.message.reply_text(
            f"⚠️ Phantom VIP IOS & ANDROID កំពុង Update!\n"
            f"សូមទាក់ទង Admin {ADMIN_USERNAME}។"
        )

    elif text == "⚠️ ULTIMA Free Fire [កំពុង Update]":
        await update.message.reply_text(
            f"⚠️ ULTIMA Free Fire កំពុង Update!\n"
            f"សូមទាក់ទង Admin {ADMIN_USERNAME}។"
        )

    elif text == "⚠️ PRIME M8 VIP IOS & ANDROID [កំពុង Update]":
        await update.message.reply_text(
            f"⚠️ PRIME M8 VIP IOS & ANDROID កំពុង Update!\n"
            f"សូមទាក់ទង Admin {ADMIN_USERNAME}។"
        )

    elif text == "🔴 REZZX MOD IOS & ANDROID":
        await update.message.reply_text(
            f"🔴 REZZX MOD IOS & ANDROID\n"
            f"• ស្ថានភាព៖ អាចប្រើបាន ✅\n"
            f"• សូមទាក់ទង Admin {ADMIN_USERNAME} ដើម្បីទិញ។"
        )

    elif text == "🛒 របៀបទិញចុចទីនេះ":
        await update.message.reply_text(
            f"🛒 របៀបទិញ៖\n"
            f"១. ជ្រើសរើសប្រភេទ Mod ដែលអ្នកចង់បាន\n"
            f"២. ទាក់ទង Admin {ADMIN_USERNAME}\n"
            f"៣. បង់ប្រាក់ រួចទទួលឯកសារ/ការណែនាំដំឡើង។"
        )

    elif text == "🔙 ត្រឡប់ទៅសេវាកម្ម":
        await update.message.reply_text("ត្រឡប់ទៅម៉ឺនុយសេវាកម្មវិញ។", reply_markup=service_menu())

    elif text == "🔙 ត្រឡប់ក្រោយ":
        await update.message.reply_text("ត្រឡប់មកម៉ឺនុយមេវិញ។", reply_markup=main_menu())

    else:
        await update.message.reply_text(
            "សូមជ្រើសរើសប៊ូតុងពីម៉ឺនុយខាងក្រោម។",
            reply_markup=main_menu()
        )

# ---------------- ដំណើរការ Bot ----------------
def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot កំពុងដំណើរការ...")
    app.run_polling()

if __name__ == "__main__":
    main()