from datetime import datetime

import telebot
from telebot import types
from telegram_bot_service.config import TELEGRAM_TOKEN
from telegram_bot_service.services import fetch_job_detail
from telegram_bot_service.services.api_client import fetch_jobs

bot = telebot.TeleBot(TELEGRAM_TOKEN, parse_mode="HTML")
user_page = {}
PER_PAGE = 10

@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.send_message(message.chat.id, 'Hello! Use /jobs to see the job list.')

def get_jobs(query="", page=0):
    all_jobs = fetch_jobs(query=query)
    start = page*PER_PAGE
    end = start + PER_PAGE
    return all_jobs[start:end]

def get_navigation_keyboard():
    keyboard = types.InlineKeyboardMarkup()
    button_prev = types.InlineKeyboardButton('⬅️ Previous', callback_data='prev')
    button_next = types.InlineKeyboardButton('Next ➡️', callback_data='next')
    keyboard.add(button_prev, button_next)
    return keyboard

def format_job(job):
    skills = ", ".join([skill for skill in job.get("skills", [])]) if job.get("skills") else "-"

    posted_raw = job.get("posted_at")
    try:
        posted_date = datetime.fromisoformat(posted_raw.replace("Z", "+00:00"))
        posted_str = posted_date.strftime("%d/%m/%Y")
    except Exception:
        posted_str = "-"
    text = (
        f"<b>{job['title']}</b>\n"
        f"<i>Company:</i> {job.get('company', '-')}\n"
        f"<i>Location:</i> {job.get('location', '-')}\n"
        f"<i>Salary:</i> {job.get('salary', '-')}\n"
        f"<i>Skills:</i> {skills}\n"
        f"<i>Posted:</i> {posted_str}\n"
        f"<a href='{job['url']}'>More</a>"
    )
    return text



@bot.message_handler(commands=['jobs'])
def send_jobs(message):
    user_id = message.from_user.id
    user_page[user_id] = 0
    query = ""
    jobs = get_jobs(query, page=user_page[user_id])
    if not jobs:
        bot.send_message(user_id, 'No jobs found.')
        return

    list_of_jobs = [format_job(job) for job in jobs]
    bot.send_message(user_id, "\n\n".join(list_of_jobs), parse_mode="HTML")
    bot.send_message(user_id, 'Navigate jobs:', reply_markup=get_navigation_keyboard())

@bot.callback_query_handler(func=lambda call: call.data in ["next", "prev"])
def callback_navigation(call):
    user_id = call.message.chat.id
    query = ""
    current_page = user_page.get(user_id, 0)
    if call.data == "next":
        current_page += 1
    elif call.data == "prev" and current_page > 0:
        current_page -= 1
    user_page[user_id] = current_page
    jobs = get_jobs(query, page=current_page)
    if not jobs:
        bot.send_message(user_id, 'No more jobs.')
        return

    list_of_jobs = [format_job(job) for job in jobs]
    bot.send_message(user_id, "\n\n".join(list_of_jobs), parse_mode="HTML")
    bot.send_message(user_id, 'Navigate jobs:', reply_markup=get_navigation_keyboard())

if __name__ == "__main__":
    bot.infinity_polling(timeout=60, long_polling_timeout=60)


