"""
Telegram Bot for Amal Muslim Reminder
"""
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters
)
from typing import Optional

from app.config.settings import settings
from app.repositories import UserRepository, UserPreferenceRepository
from app.services.database import SessionLocal
from app.content import format_reminder_message


class TelegramBot:
    """Telegram Bot handler class"""
    
    def __init__(self):
        self.token = settings.TELEGRAM_BOT_TOKEN
        self.application: Optional[Application] = None
    
    def create_application(self) -> Application:
        """Create and configure the bot application"""
        self.application = (
            Application.builder()
            .token(self.token)
            .build()
        )
        
        # Add handlers
        self.application.add_handler(CommandHandler("start", self.start_command))
        self.application.add_handler(CommandHandler("help", self.help_command))
        self.application.add_handler(CommandHandler("settings", self.settings_command))
        self.application.add_handler(CommandHandler("calendar", self.calendar_command))
        self.application.add_handler(CallbackQueryHandler(self.callback_handler))
        
        return self.application
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /start command"""
        user = update.effective_user
        
        # Save user to database
        db = SessionLocal()
        try:
            user_repo = UserRepository(db)
            existing_user = user_repo.get_by_telegram_id(str(user.id))
            
            if not existing_user:
                user_repo.create_user(
                    telegram_id=str(user.id),
                    username=user.username,
                    first_name=user.first_name,
                    last_name=user.last_name
                )
                welcome_message = (
                    "🎉 *Selamat datang di Amal Muslim Reminder Bot!*\n\n"
                    "Bot ini akan membantu Anda:\n"
                    "• 📅 Mengingat jadwal ibadah penting\n"
                    "• 🌙 Menerima reminder puasa sunnah\n"
                    "• 📲 Subscribe kalender Islam ke HP\n"
                    "• 📖 Mendapatkan edukasi singkat & dalil\n\n"
                    "Gunakan menu di bawah untuk memulai:"
                )
            else:
                welcome_message = (
                    f"👋 *Assalamu'alaikum {user.first_name}!*\n\n"
                    "Selamat kembali di Amal Muslim Reminder Bot.\n"
                    "Ada yang bisa kami bantu?"
                )
            
            keyboard = [
                [InlineKeyboardButton("📅 Kalender ICS", callback_data="calendar")],
                [InlineKeyboardButton("⚙️ Pengaturan", callback_data="settings")],
                [InlineKeyboardButton("❓ Bantuan", callback_data="help")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                welcome_message,
                reply_markup=reply_markup,
                parse_mode='Markdown'
            )
        finally:
            db.close()
    
    async def help_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /help command"""
        help_text = (
            "*📖 Panduan Penggunaan*\n\n"
            "*Perintah Tersedia:*\n"
            "/start - Mulai bot\n"
            "/help - Tampilkan bantuan\n"
            "/settings - Atur preferensi reminder\n"
            "/calendar - Dapatkan link kalender ICS\n\n"
            "*Fitur Bot:*\n"
            "• Reminder otomatis untuk ibadah\n"
            "• Kalender Islam (.ics) untuk HP\n"
            "• Edukasi singkat dengan dalil\n"
            "• Customizable sesuai kebutuhan\n\n"
            "Jika ada pertanyaan, silakan hubungi developer."
        )
        
        await update.message.reply_text(help_text, parse_mode='Markdown')
    
    async def settings_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /settings command"""
        user = update.effective_user
        
        db = SessionLocal()
        try:
            user_repo = UserRepository(db)
            db_user = user_repo.get_by_telegram_id(str(user.id))
            
            if not db_user:
                await update.message.reply_text(
                    "Silakan gunakan /start terlebih dahulu untuk mendaftar."
                )
                return
            
            keyboard = [
                [InlineKeyboardButton("✅ Semua Event", callback_data="pref_all")],
                [InlineKeyboardButton("🌙 Puasa Sunnah", callback_data="pref_puasa")],
                [InlineKeyboardButton("🎉 Hari Besar", callback_data="pref_hari_besar")],
                [InlineKeyboardButton("⏰ Waktu Reminder", callback_data="pref_time")],
                [InlineKeyboardButton("🔙 Kembali", callback_data="back_main")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await update.message.reply_text(
                "*⚙️ Pengaturan Reminder*\n\nPilih kategori event:",
                reply_markup=reply_markup,
                parse_mode='Markdown'
            )
        finally:
            db.close()
    
    async def calendar_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle /calendar command"""
        user = update.effective_user
        
        db = SessionLocal()
        try:
            user_repo = UserRepository(db)
            db_user = user_repo.get_by_telegram_id(str(user.id))
            
            if not db_user:
                await update.message.reply_text(
                    "Silakan gunakan /start terlebih dahulu untuk mendaftar."
                )
                return
            
            if not db_user.ics_token:
                await update.message.reply_text(
                    "⚠️ Token kalender belum tersedia. Silakan coba lagi nanti."
                )
                return
            
            ics_url = f"{settings.APP_URL}/calendar/{db_user.ics_token}.ics"
            
            calendar_text = (
                "*📅 Link Kalender ICS*\n\n"
                "Salin link berikut dan tambahkan ke kalender HP Anda:\n\n"
                f"`{ics_url}`\n\n"
                "*Cara Menggunakan:*\n"
                "1. **Google Calendar**: Settings → Add calendar → From URL\n"
                "2. **Apple Calendar**: File → New Calendar Subscription\n"
                "3. **Outlook**: Add calendar → Subscribe from web\n\n"
                "Kalender akan update otomatis! 🔄"
            )
            
            await update.message.reply_text(calendar_text, parse_mode='Markdown')
        finally:
            db.close()
    
    async def callback_handler(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """Handle callback queries from inline keyboards"""
        query = update.callback_query
        await query.answer()
        
        data = query.data
        
        if data == "calendar":
            await self.calendar_command(update, context)
        elif data == "settings":
            await self.settings_command(update, context)
        elif data == "help":
            await self.help_command(update, context)
        elif data == "back_main":
            keyboard = [
                [InlineKeyboardButton("📅 Kalender ICS", callback_data="calendar")],
                [InlineKeyboardButton("⚙️ Pengaturan", callback_data="settings")],
                [InlineKeyboardButton("❓ Bantuan", callback_data="help")]
            ]
            reply_markup = InlineKeyboardMarkup(keyboard)
            await query.edit_message_text(
                "Menu Utama:",
                reply_markup=reply_markup
            )
    
    async def send_reminder(
        self,
        telegram_id: str,
        event_type: str,
        custom_message: Optional[str] = None
    ):
        """Send a reminder to a user"""
        if not self.application:
            return False
        
        message = custom_message or format_reminder_message(event_type)
        
        if not message:
            return False
        
        try:
            await self.application.bot.send_message(
                chat_id=telegram_id,
                text=message,
                parse_mode='Markdown'
            )
            return True
        except Exception as e:
            print(f"Error sending reminder to {telegram_id}: {e}")
            return False
    
    def run_polling(self):
        """Run the bot in polling mode (for development)"""
        if not self.application:
            self.create_application()
        
        self.application.run_polling(allowed_updates=Update.ALL_TYPES)


# Create bot instance
bot = TelegramBot()


def get_bot() -> TelegramBot:
    """Get bot instance"""
    return bot
