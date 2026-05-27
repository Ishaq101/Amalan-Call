"""
Reminder Scheduler using APScheduler
"""
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
from datetime import datetime, timedelta
import pytz

from app.repositories import UserRepository, EventRepository
from app.services.database import SessionLocal
from app.bot import get_bot
from app.content import format_reminder_message


class ReminderScheduler:
    """Scheduler for sending reminders"""
    
    def __init__(self):
        self.scheduler = AsyncIOScheduler(timezone=pytz.timezone("Asia/Jakarta"))
        self.bot = get_bot()
    
    async def send_daily_reminders(self):
        """Send daily reminders for upcoming events"""
        db = SessionLocal()
        try:
            user_repo = UserRepository(db)
            event_repo = EventRepository(db)
            
            # Get upcoming events (next 3 days)
            now = datetime.now()
            upcoming_events = event_repo.get_events_by_date_range(
                now,
                now + timedelta(days=3)
            )
            
            # Get all active users
            users = user_repo.get_all_active_users()
            
            for event in upcoming_events:
                # Calculate hours until event
                hours_until = (event.gregorian_date - now).total_seconds() / 3600
                
                # Send reminders based on timing
                if hours_until <= 24 and hours_until > 20:
                    # H-1 reminder (around 8 PM previous day)
                    for user in users:
                        # Check user preferences
                        prefs = user_repo.get_user_preferences(user.id)
                        should_send = any(
                            p.event_type == event.category and p.enabled
                            for p in prefs
                        )
                        
                        if should_send or not prefs:  # Send if no preferences set
                            message = self._create_reminder_message(event, "H-1")
                            await self.bot.send_reminder(
                                user.telegram_id,
                                event.category.value,
                                message
                            )
                
                elif hours_until <= 3 and hours_until > 0:
                    # 3 hours before reminder
                    for user in users:
                        prefs = user_repo.get_user_preferences(user.id)
                        should_send = any(
                            p.event_type == event.category and 
                            p.reminder_time == "3_hours" and 
                            p.enabled
                            for p in prefs
                        )
                        
                        if should_send:
                            message = self._create_reminder_message(event, "3_hours")
                            await self.bot.send_reminder(
                                user.telegram_id,
                                event.category.value,
                                message
                            )
        
        finally:
            db.close()
    
    def _create_reminder_message(self, event, timing: str) -> str:
        """Create custom reminder message"""
        base_message = format_reminder_message(event.category.value)
        
        if timing == "H-1":
            return f"{base_message}\n\n⏰ _Reminder H-1_"
        elif timing == "3_hours":
            return f"{base_message}\n\n⏰ _Reminder 3 jam lagi_"
        
        return base_message
    
    async def check_senin_kamis(self):
        """Check and send reminder for Senin-Kamis fasting"""
        db = SessionLocal()
        try:
            today = datetime.now()
            
            # Check if today is Monday or Thursday
            if today.weekday() in [0, 3]:  # Monday = 0, Thursday = 3
                user_repo = UserRepository(db)
                users = user_repo.get_all_active_users()
                
                for user in users:
                    prefs = user_repo.get_user_preferences(user.id)
                    should_send = any(
                        p.event_type.value == "senin_kamis" and p.enabled
                        for p in prefs
                    )
                    
                    if should_send or not prefs:
                        message = format_reminder_message("senin_kamis")
                        await self.bot.send_reminder(
                            user.telegram_id,
                            "senin_kamis",
                            message
                        )
        finally:
            db.close()
    
    async def check_ayyamul_bidh(self):
        """Check and send reminder for Ayyamul Bidh fasting"""
        db = SessionLocal()
        try:
            today = datetime.now()
            
            # Check if today is 13th, 14th, or 15th
            if today.day in [13, 14, 15]:
                user_repo = UserRepository(db)
                users = user_repo.get_all_active_users()
                
                for user in users:
                    prefs = user_repo.get_user_preferences(user.id)
                    should_send = any(
                        p.event_type.value == "ayyamul_bidh" and p.enabled
                        for p in prefs
                    )
                    
                    if should_send or not prefs:
                        message = format_reminder_message("ayyamul_bidh")
                        await self.bot.send_reminder(
                            user.telegram_id,
                            "ayyamul_bidh",
                            message
                        )
        finally:
            db.close()
    
    def start(self):
        """Start the scheduler"""
        # Daily reminder job - runs at 8 PM every day
        self.scheduler.add_job(
            self.send_daily_reminders,
            CronTrigger(hour=20, minute=0),
            id='daily_reminders'
        )
        
        # Senin-Kamis check - runs at 6 AM on Monday and Thursday
        self.scheduler.add_job(
            self.check_senin_kamis,
            CronTrigger(hour=6, minute=0, day_of_week='mon,thu'),
            id='senin_kamis_check'
        )
        
        # Ayyamul Bidh check - runs at 6 AM on 13th, 14th, 15th of each month
        self.scheduler.add_job(
            self.check_ayyamul_bidh,
            CronTrigger(hour=6, minute=0, day='13-15'),
            id='ayyamul_bidh_check'
        )
        
        self.scheduler.start()
        print("✅ Scheduler started")
    
    def stop(self):
        """Stop the scheduler"""
        self.scheduler.shutdown()
        print("🛑 Scheduler stopped")


# Create scheduler instance
scheduler = ReminderScheduler()


def get_scheduler() -> ReminderScheduler:
    """Get scheduler instance"""
    return scheduler
