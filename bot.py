import telebot

# আপনার বট টোকেন বসানো হয়েছে
BOT_TOKEN = "8862120350:AAEv6w9pjVTKCG17UGqXeWGnbap-ODQLFy0"

bot = telebot.TeleBot(BOT_TOKEN)

@bot.callback_query_handler(func=lambda call: True)
def handle_withdraw_action(call):
    if call.data.startswith("accept_"):
        new_text = call.message.text + "\n\n<b>স্ট্যাটাস:</b> ✅ একসেপ্ট করা হয়েছে"
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=new_text,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id, "রিকোয়েস্ট একসেপ্ট করা হয়েছে!")

    elif call.data.startswith("reject_"):
        new_text = call.message.text + "\n\n<b>স্ট্যাটাস:</b> ❌ রিকোয়েস্ট বাতিল করা হয়েছে"
        bot.edit_message_text(
            chat_id=call.message.chat.id,
            message_id=call.message.message_id,
            text=new_text,
            parse_mode="HTML"
        )
        bot.answer_callback_query(call.id, "রিকোয়েস্ট বাতিল করা হয়েছে!")

print("Bot is running...")
bot.infinity_polling()
