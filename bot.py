import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# ضع التوكن الخاص ببوتك من @BotFather هنا
TOKEN = "9107360136:AAH-w9KSkRPVrIpQqPThZojh8di5B61VA-I"

bot = telebot.TeleBot(TOKEN)

# ضع الأكواد أو السكريبتات الخاصة بكل خيار هنا
CODES = {
    "glitch": "هنا كود الڤليتش:\n`CODE_GLITCH_123`",
    "hacker": "هنا كود الهكر:\n`CODE_HACKER_456`",
    "esp": "هنا كود كشف الاماكن:\n`CODE_ESP_789`",
}


def build_menu():
    """إنشاء القائمة ذات المستطيلات الثلاثة"""
    markup = InlineKeyboardMarkup(row_width=1)
    btn_glitch = InlineKeyboardButton("الڤليتش", callback_data="select_glitch")
    btn_hacker = InlineKeyboardButton("الهكر", callback_data="select_hacker")
    btn_esp = InlineKeyboardButton("كشف الاماكن", callback_data="select_esp")
    markup.add(btn_glitch, btn_hacker, btn_esp)
    return markup


@bot.message_handler(commands=["start"])
def send_welcome(message):
    bot.send_message(
        message.chat.id,
        "مرحباً بك 👋\n"
        "لا يمكنك استخدام أي أوامر أو كلمات أخرى، اكتب فقط: *oxo* لعرض الخيارات.",
        parse_mode="Markdown",
    )


@bot.message_handler(func=lambda message: True)
def handle_text(message):
    if not message.text:
        return

    text = message.text.strip().lower()

    if text == "oxo":
        bot.send_message(
            message.chat.id,
            "اختر القسم الذي تريد الكود الخاص به:",
            reply_markup=build_menu(),
        )
    else:
        # تجاهل أي كلمة أخرى وتذكيره بكتابة oxo فقط
        bot.send_message(
            message.chat.id,
            "⚠️ مسموح فقط كتابة *oxo* للحصول على القائمة.",
            parse_mode="Markdown",
        )


@bot.callback_query_handler(func=lambda call: call.data.startswith("select_"))
def handle_selection(call):
    key = call.data.replace("select_", "")
    selected_code = CODES.get(key)

    if selected_code:
        bot.answer_callback_query(call.id, "تم إرسال الكود ✅")
        bot.send_message(
            call.message.chat.id,
            f"{selected_code}\n\nللحصول على كود آخر، أرسل *oxo* مرة أخرى.",
            parse_mode="Markdown",
        )
    else:
        bot.answer_callback_query(call.id, "حدث خطأ، حاول مجدداً")


if __name__ == "__main__":
    print("البوت يعمل الآن...")
    bot.infinity_polling(skip_pending=True)
