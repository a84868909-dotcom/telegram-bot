import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# إعدادات التسجيل (logging)
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# توكن البوت - استبدله بتوكنك الحقيقي
BOT_TOKEN = "8913457910:AAFj1qdQn1YmEsCpbGso15BsCT9mvuawva0"

# ========== أوامر البوت ==========

# أمر البدء (/start)
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"🎉 أهلاً بك يا {user.first_name}! 🎉\n\n"
        f"أنا بوت اختبار لمدرسة الألڤي\n"
        f"✨ الأوامر المتاحة:\n"
        f"/start - بدء البوت\n"
        f"/help - عرض المساعدة\n"
        f"/about - معلومات عن البوت\n"
        f"/time - عرض الوقت الحالي\n\n"
        f"يمكنك مراسلتي بأي استفسار 🤖"
    )

# أمر المساعدة (/help)
async def help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📖 *قائمة الأوامر المتاحة:*\n\n"
        "🔹 /start - بدء البوت والترحيب\n"
        "🔹 /help - عرض هذه المساعدة\n"
        "🔹 /about - معلومات عن البوت\n"
        "🔹 /time - عرض الوقت والتاريخ\n\n"
        "✏️ يمكنك أيضًا كتابة أي نص وسأقوم بالرد عليه!",
        parse_mode='Markdown'
    )

# أمر معلومات عن البوت (/about)
async def about(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🤖 *عن البوت:*\n\n"
        "• الاسم: بوت مدرسة الألڤي التجريبي\n"
        "• الإصدار: 1.0\n"
        "• الهدف: اختبار استضافة Kerit Cloud\n\n"
        "🔧 تم إنشاؤه بواسطة فريق مدرسة الألڤي",
        parse_mode='Markdown'
    )

# أمر الوقت (/time)
async def time(update: Update, context: ContextTypes.DEFAULT_TYPE):
    from datetime import datetime
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    await update.message.reply_text(f"🕐 الوقت الحالي: {now}")

# الرد على أي رسالة نصية
async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text
    await update.message.reply_text(
        f"📨 استلمت رسالتك: *{user_message}*\n\n"
        f"شكراً لتجربة البوت! 🚀\n"
        f"استخدم /help لعرض الأوامر المتاحة.",
        parse_mode='Markdown'
    )

# أمر تخص للتعامل مع الأخطاء
async def error_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(f"حدث خطأ: {context.error}")

# ========== تشغيل البوت ==========

def main():
    print("🤖 بوت التليجرام جاري التشغيل...")
    
    # إنشاء التطبيق
    application = Application.builder().token(BOT_TOKEN).build()

    # إضافة معالجات الأوامر (handlers)
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help))
    application.add_handler(CommandHandler("about", about))
    application.add_handler(CommandHandler("time", time))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    
    # إضافة معالج الأخطاء
    application.add_error_handler(error_handler)

    # بدء البوت
    print("✅ البوت شغال... اضغط Ctrl+C للإيقاف")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()