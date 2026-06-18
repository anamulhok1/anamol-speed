import telebot
import sys

# এখানে মেম্বাররা রান করার সময় তাদের নিজস্ব বট টোকেন ইনপুট দেবে
print("⚡ 「 𝙰𝙽𝙰𝙼𝙾𝙻 𝚄𝙻𝚃𝚁𝙰 𝚂𝙿𝙴𝙴𝙳 𝙱𝙾𝚃 」 ⚡")
print("=============================================")
BOT_TOKEN = input("➔ অনুগ্রহ করে আপনার BotFather থেকে পাওয়া টোকেনটি দিন: ").strip()

if not BOT_TOKEN:
    print("[X] টোকেন দেওয়া বাধ্যতামূলক! স্ক্রিপ্ট বন্ধ হচ্ছে।")
    sys.exit()

try:
    bot = telebot.TeleBot(BOT_TOKEN)
except Exception as e:
    print(f"[X] টোকেনটি সঠিক নয়! এরর: {e}")
    sys.exit()

@bot.message_handler(commands=['start'])
def send_welcome(message):
    welcome_text = (
        "⚡ 「 𝙰𝙽𝙰𝙼𝙾𝙻 𝚄𝙻𝚃𝚁𝙰 𝚂𝙿𝙴𝙴𝙳 𝙱𝙾𝚃 」 ⚡\n\n"
        "◈ Status: ACTIVE 🟢\n"
        "◈ Owner: ANAMOL-OWNER 👑\n"
        "=============================\n"
        "Welcome! আপনার বটটি সফলভাবে চালু হয়েছে মামা।\n"
        "এটি একটি নিরাপদ ডেমো ওয়েলকাম বট।"
    )
    bot.reply_to(message, welcome_text)

print("\n[✓] আপনার টেলিগ্রাম বটটি এখন সচল আছে...")
print("[*] বন্ধ করতে টার্মাক্সে CTRL + C চাপুন।")

try:
    bot.infinity_polling()
except Exception as e:
    print(f"\n[X] বট রান করতে সমস্যা হয়েছে: {e}")
