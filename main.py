import os
from dotenv import load_dotenv
load_dotenv()
import logging
import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Load bot token
BOT_TOKEN = os.getenv("BOT_TOKEN")

# Predefined message lists
jokes = [
    "Why don’t scientists trust atoms? Because they make up everything!",
    "I told my computer I needed a break, and it said ‘No problem — I’ll go to sleep.’",
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "Why don’t skeletons fight? They don’t have the guts.",
    "I used to play piano by ear, but now I use my hands.",
    "Why did the math book look sad? It had too many problems.",
    "What do you call fake spaghetti? An impasta!",
    "Why couldn't the bicycle stand up by itself? It was two-tired.",
    "What do you call cheese that isn't yours? Nacho cheese!",
    "Why did the golfer bring two pairs of pants? In case he got a hole in one.",
    "I’m reading a book about anti-gravity. It’s impossible to put down!",
    "Why was the broom late? It swept in.",
    "Why don’t eggs tell jokes? They’d crack each other up.",
    "What do you call a factory that makes okay products? A satisfactory.",
    "Why did the cookie go to the hospital? Because it felt crumby.",
    "Why did the tomato turn red? Because it saw the salad dressing!",
    "Why was six afraid of seven? Because seven eight nine!",
    "How does the ocean say hello? It waves.",
    "What do you call a boomerang that won’t come back? A stick.",
    "I tried to catch fog yesterday — I mist.",
    "Why did the computer get cold? It forgot to close its Windows.",
    "What do you call a sleeping bull? A bulldozer.",
    "Why don't oysters donate to charity? Because they're shellfish.",
    "Why did the music teacher go to jail? Because she got caught with too many sharp objects.",
    "How do trees get online? They log in.",
    "What do you call a pig that does karate? A pork chop.",
    "Why was the stadium so cool? It was filled with fans.",
    "I used to be a baker, but I couldn't make enough dough.",
    "Why don’t some couples go to the gym? Because some relationships don’t work out.",
    "What do you call a bear with no teeth? A gummy bear.",
    "Why did the photo go to jail? Because it was framed.",
    "Why did the man run around his bed? He was trying to catch up on sleep.",
    "Why are elevator jokes so good? They work on many levels.",
    "What do you call a can opener that doesn’t work? A can't opener."
]

motivations = [
    "Believe in yourself.",
    "You are stronger than you think.",
    "Dream big, start small.",
    "Keep going — you’re getting there.",
    "Small steps lead to big changes.",
    "Stay positive, work hard, make it happen.",
    "Progress is progress, no matter how small.",
    "You’ve got this.",
    "Don’t stop until you’re proud.",
    "Focus on the good.",
    "Success starts with self-belief.",
    "One day at a time.",
    "Great things take time.",
    "Push yourself — no one else will.",
    "Do something today that your future self will thank you for.",
    "Your potential is limitless.",
    "Be better than yesterday.",
    "It's never too late to start.",
    "You are capable of amazing things.",
    "Consistency beats perfection.",
    "Doubt kills more dreams than failure ever will.",
    "Believe you can and you're halfway there.",
    "Every step forward counts.",
    "Stay focused and never give up.",
    "Don't wait for opportunity — create it.",
    "You are your only limit.",
    "Turn your can'ts into cans.",
    "Rise above the excuses.",
    "Start where you are, use what you have, do what you can.",
    "Stay hungry, stay foolish.",
    "Your only competition is yourself.",
    "Hard work beats talent when talent doesn’t work hard.",
    "Nothing will work unless you do.",
    "Wake up with determination.",
    "Make every day count.",
    "Believe in your dreams.",
    "Stay dedicated to your goals.",
    "A little progress each day adds up to big results.",
    "Push through the tough days.",
    "Your mindset determines your success.",
    "Act as if what you do makes a difference — it does.",
    "Work hard in silence; let success make the noise.",
    "You’re closer than you think.",
    "Failure is not the opposite of success — it’s part of it.",
    "Keep moving forward.",
    "Success begins with effort.",
    "You have what it takes.",
    "Chase your dreams.",
    "Make yourself proud."
]


productivity_tips = [
    "Use a to-do list every day.",
    "Prioritize your top three tasks.",
    "Break tasks into smaller steps.",
    "Set specific goals.",
    "Use the Pomodoro Technique: 25 min work, 5 min break.",
    "Eliminate distractions while working.",
    "Turn off unnecessary notifications.",
    "Keep your workspace organized.",
    "Start with the hardest task first.",
    "Batch similar tasks together.",
    "Set deadlines for yourself.",
    "Plan your day the night before.",
    "Take regular breaks to recharge.",
    "Use keyboard shortcuts.",
    "Declutter your digital workspace.",
    "Use a calendar to schedule tasks.",
    "Avoid multitasking; focus on one thing.",
    "Automate repetitive tasks.",
    "Use templates for repeated work.",
    "Delegate tasks when possible.",
    "Track your time to see where it goes.",
    "Set reminders for important tasks.",
    "Use a timer to stay focused.",
    "Review your progress weekly.",
    "Limit social media use during work hours.",
    "Keep essential tools within reach.",
    "Use productivity apps.",
    "Start your day with a morning routine.",
    "End your day by reviewing accomplishments.",
    "Take care of your health and sleep well.",
    "Stay hydrated to maintain focus.",
    "Use positive reinforcement to stay motivated.",
    "Plan buffer time between tasks.",
    "Learn to say no to unnecessary commitments.",
    "Set long-term and short-term goals.",
    "Eliminate low-value activities.",
    "Break long tasks into timed sprints.",
    "Keep meetings short and purposeful.",
    "Focus on outcomes, not activity.",
    "Review and adjust priorities regularly.",
    "Keep a notebook to jot down ideas quickly.",
    "Reward yourself after completing big tasks.",
    "Start tasks even if you don’t feel ready.",
    "Minimize context switching between tasks.",
    "Batch emails to specific times.",
    "Use checklists for recurring tasks.",
    "Limit perfectionism — done is better than perfect.",
    "Decline meetings that aren’t necessary.",
    "Focus on progress, not perfection.",
    "Reflect on your productivity at the end of the week.",
    "Keep learning new productivity strategies."
]


# /start command handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [["Tell me a joke", "Motivate me", "Give me a productivity tip"]]
    reply_markup = ReplyKeyboardMarkup(keyboard, resize_keyboard=True)

    await update.message.reply_text(
        "Hello! I'm your helpful bot. Choose an option below:",
        reply_markup=reply_markup
    )

# Message handler for buttons
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "Tell me a joke":
        await update.message.reply_text(random.choice(jokes))
    elif text == "Motivate me":
        await update.message.reply_text(random.choice(motivations))
    elif text == "Give me a productivity tip":
        await update.message.reply_text(random.choice(productivity_tips))
    else:
        await update.message.reply_text("I didn't understand that. Please choose a button.")

# Main entry point
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot is running...")
    app.run_polling()()

if __name__ == "__main__":
    main()
