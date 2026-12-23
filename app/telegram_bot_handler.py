from telebot import TeleBot
from image_predict import *

BOT_TOKEN = '<yor bot token>'
bot = TeleBot(BOT_TOKEN )

@bot.message_handler(content_types=['photo'])
def facial_predict(message):
    try:
        file_info = bot.get_file(message.photo[-1].file_id)
        downloaded_file = bot.download_file(file_info.file_path)
        img_in , predict_image = image_read(downloaded_file)
        img_out = image_out_put(img_in)
        beauty , age = predict(predict_image)
        caption = f'beauty : {beauty} \nage : {age}'
        bot.send_photo(chat_id=message.chat.id , photo=img_out , caption=caption)
    except Exception as e:
        bot.send_message(chat_id= message.chat.id , text=str(e))
    
if __name__ == '__main__':
    bot.infinity_polling()