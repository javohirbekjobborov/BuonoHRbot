import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (Application, CommandHandler, CallbackQueryHandler,
                          MessageHandler, filters, ContextTypes, ConversationHandler)

TOKEN = "8609597914:AAHt8QdlrI-8lS8lrHtaohbo1_7GBP7j4qE"
GROUP_ID = -5214747264

logging.basicConfig(level=logging.INFO)

(ISM, TUGILGAN_YIL, TELEFON, SHAHAR, MALUMOT,
 LAVOZIM, TAJRIBA, OLDINGI_ISH, MAOSH, OZIM_HAQIDA, RASM) = range(11)

MALUMOT_TURLARI = ["O'rta", "O'rta maxsus", "Bakalavr", "Magistr", "Doktorantura"]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "👋 Xush kelibsiz!\n\n"
        "Bu bot orqali ish arizangizni topshirishingiz mumkin.\n\n"
        "Boshlash uchun /ariza buyrug'ini yuboring."
    )

async def ariza(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "📋 *Ariza to'ldirish boshlanmoqda*\n\n"
        "Har bir savolga ketma-ket javob bering.\n"
        "Bekor qilish uchun /bekor yuboring.\n\n"
        "👤 *1/11* — To'liq ismingizni yozing:\n"
        "_(Familiya Ism Otasining ismi)_",
        parse_mode="Markdown"
    )
    return ISM

async def ism_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['ism'] = update.message.text
    await update.message.reply_text(
        "📅 *2/11* — Tug'ilgan yilingizni yozing:\n_(Masalan: 1995)_",
        parse_mode="Markdown"
    )
    return TUGILGAN_YIL

async def tugilgan_yil_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    yil = update.message.text
    if not yil.isdigit() or not (1950 <= int(yil) <= 2006):
        await update.message.reply_text("⚠️ Iltimos to'g'ri yil kiriting (masalan: 1995):")
        return TUGILGAN_YIL
    context.user_data['tugilgan_yil'] = yil
    await update.message.reply_text(
        "📞 *3/11* — Telefon raqamingizni yozing:\n_(Masalan: +998901234567)_",
        parse_mode="Markdown"
    )
    return TELEFON

async def telefon_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['telefon'] = update.message.text
    await update.message.reply_text(
        "🏠 *4/11* — Yashash joyingizni yozing:\n_(Shahar/tuman)_",
        parse_mode="Markdown"
    )
    return SHAHAR

async def shahar_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['shahar'] = update.message.text
    keyboard = [[InlineKeyboardButton(m, callback_data=f"malumot_{m}")] for m in MALUMOT_TURLARI]
    await update.message.reply_text(
        "🎓 *5/11* — Ma'lumot darajangizni tanlang:",
        parse_mode="Markdown",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )
    return MALUMOT

async def malumot_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    context.user_data['malumot'] = query.data.replace("malumot_", "")
    await query.edit_message_text(
        "💼 *6/11* — Qaysi lavozimga ariza topshiryapsiz?\n_(Lavozim nomini yozing)_",
        parse_mode="Markdown"
    )
    return LAVOZIM

async def lavozim_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['lavozim'] = update.message.text
    await update.message.reply_text(
        "📋 *7/11* — Ish tajribangiz necha yil?\n_(Tajriba yo'q bo'lsa: 0)_",
        parse_mode="Markdown"
    )
    return TAJRIBA

async def tajriba_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['tajriba'] = update.message.text
    await update.message.reply_text(
        "🏢 *8/11* — Oxirgi ish joyingiz:\n_(Ishlamagan bo'lsangiz: Yo'q)_",
        parse_mode="Markdown"
    )
    return OLDINGI_ISH

async def oldingi_ish_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['oldingi_ish'] = update.message.text
    await update.message.reply_text(
        "💰 *9/11* — Kutilgan oylik maoshingiz:\n_(Masalan: 3 000 000 so'm)_",
        parse_mode="Markdown"
    )
    return MAOSH

async def maosh_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['maosh'] = update.message.text
    await update.message.reply_text(
        "📝 *10/11* — O'zingiz haqingizda qisqacha yozing:\n"
        "_(Ko'nikmalar, yutuqlar, motivatsiya)_",
        parse_mode="Markdown"
    )
    return OZIM_HAQIDA

async def ozim_haqida_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data['ozim_haqida'] = update.message.text
    await update.message.reply_text(
        "🖼 *11/11* — Rasmingizni yuboring:\n_(Aniq, yuzingiz ko'rinib turgan rasm)_",
        parse_mode="Markdown"
    )
    return RASM

async def rasm_received(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message.photo:
        await update.message.reply_text("⚠️ Iltimos rasm yuboring (fayl emas, rasm):")
        return RASM

    photo = update.message.photo[-1]
    d = context.user_data

    caption = (
        f"📋 *YANGI ARIZA*\n\n"
        f"👤 Ism: {d.get('ism', '-')}\n"
        f"📅 Tug'ilgan yil: {d.get('tugilgan_yil', '-')}\n"
        f"📞 Telefon: {d.get('telefon', '-')}\n"
        f"🏠 Shahar: {d.get('shahar', '-')}\n"
        f"🎓 Ma'lumot: {d.get('malumot', '-')}\n"
        f"💼 Lavozim: {d.get('lavozim', '-')}\n"
        f"📋 Tajriba: {d.get('tajriba', '-')} yil\n"
        f"🏢 Oldingi ish: {d.get('oldingi_ish', '-')}\n"
        f"💰 Kutilgan maosh: {d.get('maosh', '-')}\n\n"
        f"📝 O'zi haqida:\n{d.get('ozim_haqida', '-')}\n\n"
        f"🆔 Telegram ID: {update.effective_user.id}"
    )

    await context.bot.send_photo(
        chat_id=GROUP_ID,
        photo=photo.file_id,
        caption=caption,
        parse_mode="Markdown"
    )

    await update.message.reply_text(
        "✅ *Arizangiz muvaffaqiyatli qabul qilindi!*\n\n"
        "Tez orada siz bilan bog'lanamiz. Rahmat! 🙏\n\n"
        "Yangi ariza uchun /ariza bosing.",
        parse_mode="Markdown"
    )
    return ConversationHandler.END

async def bekor(update: Update, context: ContextTypes.DEFAULT_TYPE):
    context.user_data.clear()
    await update.message.reply_text(
        "❌ Ariza bekor qilindi.\n\nQaytadan boshlash uchun /ariza bosing."
    )
    return ConversationHandler.END

if __name__ == "__main__":
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(ConversationHandler(
        entry_points=[CommandHandler("ariza", ariza)],
        states={
            ISM: [MessageHandler(filters.TEXT & ~filters.COMMAND, ism_received)],
            TUGILGAN_YIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, tugilgan_yil_received)],
            TELEFON: [MessageHandler(filters.TEXT & ~filters.COMMAND, telefon_received)],
            SHAHAR: [MessageHandler(filters.TEXT & ~filters.COMMAND, shahar_received)],
            MALUMOT: [CallbackQueryHandler(malumot_received, pattern="^malumot_")],
            LAVOZIM: [MessageHandler(filters.TEXT & ~filters.COMMAND, lavozim_received)],
            TAJRIBA: [MessageHandler(filters.TEXT & ~filters.COMMAND, tajriba_received)],
            OLDINGI_ISH: [MessageHandler(filters.TEXT & ~filters.COMMAND, oldingi_ish_received)],
            MAOSH: [MessageHandler(filters.TEXT & ~filters.COMMAND, maosh_received)],
            OZIM_HAQIDA: [MessageHandler(filters.TEXT & ~filters.COMMAND, ozim_haqida_received)],
            RASM: [MessageHandler(filters.PHOTO, rasm_received)],
        },
        fallbacks=[CommandHandler("bekor", bekor)],
    ))
    print("HR Bot ishga tushdi!")
    app.run_polling()
