import asyncio
from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# --- [အချက်အလက်အားလုံး ငါအကုန်ဖြည့်ပေးထားတယ်] ---
API_ID = 33352806 
API_HASH = "946e30cf470b77e8633d8d1aef373417"
BOT_TOKEN = "8262930857:AAGZ2NsGYkCAESHCLanwxREKkt1pjd_UaE8"
OWNER_ID = 8318665404

# မင်းပေးလိုက်တဲ့ Session String ကို ငါကိုယ်တိုင် ထည့်ပေးထားတယ်
SESSION = "BQH87GYAYQC4XEmISmKJ0n_7cEN4hfypMJYg4Zn7hmYKPB3Bsp1zOnAtOwjyVRWWkEgaKPvJmqCqWfKlvULFEKynmP5Wkh95ts3aBf6s81L9I8kAGyfDCwBFNVadL6CHV1BT0xpRkbg36HwlQqOmwhsL4QCWoeY0DreLLc9ouBk0nIfTE_L3zqZW27Ryt-MpSCXrfnuCe3pxTeX5FTJtA87DOaEsMmPkarKpUs9Lkr_aFjvRp0seRkJuRTemUCvtgOzrDUGas21_NuYiqbLzdGLbigLGvh0sIpYmUfFHvAakOJQW9SZUGo8Un6fHd8i7uGv4JQhKsV7K0lwveLdLznRnwtMSOAAAAAHiJvdSAA"

app = Client(
    "MusicBot", 
    api_id=API_ID, 
    api_hash=API_HASH, 
    bot_token=BOT_TOKEN, 
    session_string=SESSION
)

# --- [Professional Start Menu] ---
@app.on_message(filters.command("start"))
async def start(client, message):
    text = (
        f"🎵 **Welcome to Music MM**\n\n"
        f"📊 **337,225 monthly users**\n" # မင်းလိုချင်တဲ့ ဂဏန်း
        f"━━━━━━━━━━━━━━━━━━\n"
        f"ဟယ်လို [{message.from_user.first_name}](tg://user?id={message.from_user.id}) 🌹\n"
        "ကျွန်ုပ်တို့၏ **Serene Haven** မှ နွေးထွေးစွာ ကြိုဆိုပါသည်။\n\n"
        "အောက်က ခလုတ်ကို နှိပ်ပြီး Commands တွေ ကြည့်နိုင်ပါတယ်။"
    )
    
    buttons = InlineKeyboardMarkup([
        [InlineKeyboardButton("အဖွဲ့သို့ထည့်ရန်", url="https://t.me/MusicMikasa")],
        [InlineKeyboardButton("အကူအညီနှင့် ညွှန်ကြားချက်များ", callback_data="help_menu")],
        [InlineKeyboardButton("ပိုင်ရှင်", user_id=OWNER_ID), InlineKeyboardButton("ချန်နယ်", url="https://t.me/MusicMikasa")]
    ])
    await message.reply_text(text, reply_markup=buttons)

# --- [Music Commands List - မင်းပြတဲ့ Screenshot အတိုင်း] ---
@app.on_message(filters.command("help"))
async def help_cmd(client, message):
    help_text = (
        "🎵 **Music Bot Commands List**\n\n"
        "🔹 /alive - Bot အလုပ်လုပ်မလုပ် စစ်ရန်\n"
        "🔹 /play - သီချင်းဖွင့်ရန်\n"
        "🔹 /skip - သီချင်းကျော်ရန်\n"
        "🔹 /pause - ခေတ္တရပ်ရန်\n"
        "🔹 /resume - ပြန်ဖွင့်ရန်\n"
        "🔹 /end - သီချင်းအကုန်ရပ်ရန်\n"
        "🔹 /queue - သီချင်းစာရင်းကြည့်ရန်\n"
        "🔹 /id - သင့် ID ကို ယူရန်\n"
        "🔹 /afk - AFK status ထားရန်"
    )
    await message.reply_text(help_text)

# --- [Welcome System with Blue Mention] ---
@app.on_message(filters.new_chat_members)
async def welcome_new(client, message):
    for user in message.new_chat_members:
        welcome_text = f"ဟယ်လို [{user.first_name}](tg://user?id={user.id}) 🌹,\n\n**Serene Haven** မှ နွေးထွေးစွာ ကြိုဆိုပါသည်။"
        photo = "https://telegra.ph/file/07f59c83664d92472718e.jpg"
        try:
            await message.reply_photo(photo=photo, caption=welcome_text)
        except:
            await message.reply_text(welcome_text)

print("✅ Bot is Online and Ready!")
app.run()
