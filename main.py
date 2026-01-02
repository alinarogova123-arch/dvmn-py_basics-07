import ptbot
import os
import random
from dotenv import load_dotenv
from pytimeparse import parse


load_dotenv('.env')

TG_TOKEN = os.getenv('TELEGRAM_TOKEN')
TG_CHAT_ID = os.getenv('TG_CHAT_ID')


def render_progressbar(total, iteration, prefix='', suffix='', length=30, fill='█', zfill='░'):
    iteration = min(total, iteration)
    percent = "{0:.1f}"
    percent = percent.format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    pbar = fill * filled_length + zfill * (length - filled_length)
    return '{0} |{1}| {2}% {3}'.format(prefix, pbar, percent, suffix)


def wait(chat_id, question, bot):
    left_secs = f"Осталось {parse(question)} секунд"
    message_id = bot.send_message(chat_id, left_secs)
    bot.create_countdown(parse(question), notify_progress, chat_id=chat_id, message_id=message_id, question=question, bot=bot)
    bot.create_timer(parse(question), choose, chat_id=chat_id, bot=bot)


def notify_progress(secs_left, chat_id, message_id, question, bot):
    render_progressbar_itertion = parse(question) - secs_left
    left_secs_for_notyfy = f"Осталось {secs_left} секунд\n{render_progressbar(parse(question), render_progressbar_itertion)}"
    bot.update_message(chat_id, message_id, left_secs_for_notyfy)


def choose(chat_id, bot):
    bot.send_message(chat_id, 'Время вышло')


def main():
    bot = ptbot.Bot(TG_TOKEN)
    bot.reply_on_message(wait, bot=bot)
    bot.run_bot()


if __name__ == '__main__':
    main()
