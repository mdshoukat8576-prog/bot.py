import sqlite3
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.constants import ParseMode
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# --- CONFIGURATION ---
TOKEN = "8070899049:AAFYCJdZdD-bPP9LJP64schQx0mucXW1ViM"
ADMIN_IDS = [7932057377]  # Apni ID yahan daal
OWNER_USERNAME = "@orewaaizennn"
BUY_LINK = "https://t.me/orewaaizennn"

# --- DATABASE SETUP ---
def init_db():
    conn = sqlite3.connect('bot_data.db')
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS autolike 
                      (uid TEXT PRIMARY KEY, name TEXT, days TEXT)''')
    conn.commit()
    conn.close()

init_db()

# --- CHANNELS LIST ---
CHANNELS = [
    ("riyazapi", "https://t.me/riyazapi"),
    ("AutoLikeGrp", "https://t.me/AutoLikeGrp"),
    ("riyazautolikee", "https://t.me/riyazautolikee"),
    ("aizenlike", "https://t.me/aizenlike"),
    ("riyazautolike", "https://t.me/riyazautolike"),
    ("aizennnlikesss", "https://t.me/aizennnlikesss"),
    ("ffboostzone", "https://t.me/ffboostzone"),
    ("riyazxstoree", "https://t.me/riyazxstoree")
]

async def is_subscribed(bot, user_id):
    for channel_username, _ in CHANNELS:
        try:
            member = await bot.get_chat_member(chat_id=f"@{channel_username}", user_id=user_id)
            if member.status in ['left', 'kicked']: return False
        except: return False
    return True

# --- SHARED UI (VIP MENU) ---
async def send_vip_menu(update: Update):
    text = (
        '<tg-emoji emoji-id="5926740232060800842">❤️</tg-emoji> <b>𝐖𝐇𝐄𝐍𝐄𝐕𝐄𝐑 𝐘𝐎𝐔 𝐓𝐑𝐘𝐈𝐍𝐆 𝐓𝐎 𝐆𝐄𝐓 𝐋𝐈𝐊𝐄𝐒 𝐁𝐔𝐓 𝐃𝐎𝐍𝐓 𝐆𝐄𝐓</b> <tg-emoji emoji-id="5303178192624823421">🎊</tg-emoji>\n\n'
        '<code>/like &lt;region&gt; &lt;uid&gt;</code>\n\n'
        '<tg-emoji emoji-id="5267102644886853973">❤️</tg-emoji> <b>BUY VIP AUTOLIKE</b> <tg-emoji emoji-id="5303190008079860636">❤️</tg-emoji>\n\n'
        '<tg-emoji emoji-id="6154635564768300782">📌</tg-emoji> <b>BENEFITS</b>\n'
        '<tg-emoji emoji-id="6154611916678369390">👑</tg-emoji> DAILY FIX TIME DELIVERY\n'
        '<tg-emoji emoji-id="6154611916678369390">👑</tg-emoji> NO MANUAL NEEDED\n'
        '<tg-emoji emoji-id="6154611916678369390">👑</tg-emoji> LOW PRICES\n\n'
        '<tg-emoji emoji-id="6154611916678369390">👑</tg-emoji> <b>WANT TO BUY CONTACT ADMIN</b>'
    )
    btn = InlineKeyboardMarkup([[InlineKeyboardButton("✉ BUY NOW", url=BUY_LINK)]])
    await update.message.reply_text(text, reply_markup=btn, parse_mode=ParseMode.HTML)

# --- START & LIKE ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if not await is_subscribed(context.bot, user_id):
        text = (
            '<tg-emoji emoji-id="5303178192624823421">🎊</tg-emoji><b>𝐀𝐂𝐂𝐒𝐄𝐒 𝐑𝐄𝐒𝐓𝐑𝐈𝐂𝐓𝐄𝐃</b><tg-emoji emoji-id="5303040006347046717">🔫</tg-emoji>\n\n'
            '<tg-emoji emoji-id="6154635564768300782">📌</tg-emoji><i>𝑭𝑶𝑹 𝑳𝑰𝑲𝑬𝑺 𝒀𝑶𝑼 𝑯𝑨𝑽𝑬 𝑻𝑶 𝑱𝑶𝑰𝑵 𝑨𝑳𝑳 𝑪𝑯𝑯𝑨𝑵𝑬𝑳</i> <tg-emoji emoji-id="5870942868809455263">✨</tg-emoji>\n\n'
            '<tg-emoji emoji-id="6154718341672997377">✔</tg-emoji> 🇦​​🇫​​🇹​​🇪​​🇷​ ​🇯​​🇴​​🇮​​🇳​​🇳​​🇮​​🇬​ ​🇦​​🇱​​🇱​ ​🇨​​🇭​​🇭​​🇦​​🇳​​🇪​​🇱​ ​🇵​​🇷​​🇪​​🇸​​🇸​ ​🇯​​🇴​​🇮​​🇳​​🇪​​🇩​ ​🇹​​🇴​ ​🇵​​🇷​​🇴​​🇨​​🇪​​🇪​​🇩 <tg-emoji emoji-id="5443127283898405358">📥</tg-emoji>\n\n'
            '<tg-emoji emoji-id="5870955264085069706">😐</tg-emoji> ʜᴀᴠᴇ ᴀ ɢᴏᴏᴅ ᴅᴀʏ <tg-emoji emoji-id="5926888399842577955">❤️</tg-emoji>'
        )
        keyboard = []
        row = []
        for name, url in CHANNELS:
            row.append(InlineKeyboardButton(f"📎 {name}", url=url))
            if len(row) == 2:
                keyboard.append(row)
                row = []
        if row: keyboard.append(row)
        keyboard.append([InlineKeyboardButton("👑 Joined", callback_data="check_joined")])
        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode=ParseMode.HTML)
    else:
        await send_vip_menu(update)

async def like_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not await is_subscribed(context.bot, update.effective_user.id):
        await start(update, context)
        return
    await send_vip_menu(update)

# --- ADMIN COMMANDS ---

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS:
        return # Normal users can't see admin help
    
    help_text = (
        "<b>🛠 RIYAZ BOT ADMIN PANEL</b>\n\n"
        "🚀 <b>Commands:</b>\n"
        "🔹 <code>/autolike &lt;uid&gt; &lt;name&gt; &lt;days&gt;</code> - Add player\n"
        "🔹 <code>/removeuid &lt;uid&gt;</code> - Remove player\n"
        "🔹 <code>/runnow</code> - Give 500 likes to all added UIDs\n"
        "🔹 <code>/stats</code> - View all active subscriptions\n"
        "🔹 <code>/help</code> - Show this menu"
    )
    await update.message.reply_text(help_text, parse_mode=ParseMode.HTML)

async def autolike_add(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS: return
    try:
        uid, name, days = context.args[0], context.args[1], context.args[2]
        conn = sqlite3.connect('bot_data.db')
        cursor = conn.cursor()
        cursor.execute("REPLACE INTO autolike (uid, name, days) VALUES (?, ?, ?)", (uid, name, days))
        conn.commit()
        conn.close()
        
        text = (
            f'<tg-emoji emoji-id="5927224403724078814">✨</tg-emoji> <b>ADDED TO AUTOLIKE</b>\n\n'
            f'<tg-emoji emoji-id="5870450163046158737">❤️</tg-emoji> <code>{uid}</code>\n'
            f'<tg-emoji emoji-id="6154631793787015439">📣</tg-emoji> <b>{name}</b>\n'
            f'<tg-emoji emoji-id="5267394977540889773">🌟</tg-emoji> <b>{days} DAYS</b>\n\n'
            f'<tg-emoji emoji-id="5872864080695397676">✨</tg-emoji> <b>OWNER</b> {OWNER_USERNAME}'
        )
        await update.message.reply_text(text, parse_mode=ParseMode.HTML)
    except:
        await update.message.reply_text("❌ <b>Format:</b> <code>/autolike &lt;uid&gt; &lt;name&gt; &lt;days&gt;</code>", parse_mode=ParseMode.HTML)

async def remove_uid(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS: return
    try:
        uid = context.args[0]
        conn = sqlite3.connect('bot_data.db')
        cursor = conn.cursor()
        cursor.execute("DELETE FROM autolike WHERE uid = ?", (uid,))
        conn.commit()
        conn.close()
        await update.message.reply_text(f"✅ <b>UID {uid} removed from database.</b>", parse_mode=ParseMode.HTML)
    except:
        await update.message.reply_text("❌ <b>Format:</b> <code>/removeuid &lt;uid&gt;</code>", parse_mode=ParseMode.HTML)

async def stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS: return
    conn = sqlite3.connect('bot_data.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM autolike")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        await update.message.reply_text("<b>Database is empty.</b>", parse_mode=ParseMode.HTML)
        return
    
    text = "<b>📊 CURRENT ACTIVE STATUS:</b>\n\n"
    for row in rows:
        text += (f'<tg-emoji emoji-id="5462921117423384478">🛠</tg-emoji> <code>{row[0]}</code>\n'
                 f'<tg-emoji emoji-id="5267080804978151215">⭐</tg-emoji> <b>{row[1]}</b>\n'
                 f'<tg-emoji emoji-id="5269258413526768025">👁</tg-emoji> <b>{row[2]} DAYS REMAINING</b>\n'
                 f'---------------------------\n')
    await update.message.reply_text(text, parse_mode=ParseMode.HTML)

async def run_now(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS: return
    conn = sqlite3.connect('bot_data.db')
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM autolike")
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        await update.message.reply_text("<b>No UIDs to process.</b>", parse_mode=ParseMode.HTML)
        return
    
    for row in rows:
        res = (f'<tg-emoji emoji-id="5267069346005407193">💔</tg-emoji> <code>{row[0]}</code>\n'
               f'<tg-emoji emoji-id="5269258413526768025">👁</tg-emoji> <b>{row[1]}</b>\n'
               f'<tg-emoji emoji-id="5465465194056525619">👍</tg-emoji> <b>LIKE GIVEN 500</b>\n'
               f'<tg-emoji emoji-id="5465154440287757794">🛡</tg-emoji> <b>OWNER</b> {OWNER_USERNAME}')
        await update.message.reply_text(res, parse_mode=ParseMode.HTML)

# --- CALLBACK ---
async def callback_query(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "check_joined":
        if await is_subscribed(context.bot, query.from_user.id):
            await query.edit_message_text("<b>✅ Verification Successful!</b> Click /start again to see menu.", parse_mode=ParseMode.HTML)
        else:
            await query.answer("❌ You haven't joined all channels yet!", show_alert=True)

# --- MAIN ---
def main():
    app = Application.builder().token(TOKEN).build()

    # Handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(CommandHandler("like", like_command))
    app.add_handler(CommandHandler("autolike", autolike_add))
    app.add_handler(CommandHandler("removeuid", remove_uid))
    app.add_handler(CommandHandler("runnow", run_now))
    app.add_handler(CommandHandler("stats", stats))
    app.add_handler(CallbackQueryHandler(callback_query))

    print("Bot is working...")
    app.run_polling()

if __name__ == "__main__":
    main()
