"""
User repository for database operations
"""
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models import User, UserPreference
from typing import Optional, List
import secrets


class UserRepository:
    """Repository for User operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_by_telegram_id(self, telegram_id: str) -> Optional[User]:
        """Get user by Telegram ID"""
        return self.db.query(User).filter(User.telegram_id == telegram_id).first()
    
    def get_by_ics_token(self, ics_token: str) -> Optional[User]:
        """Get user by ICS token"""
        return self.db.query(User).filter(User.ics_token == ics_token).first()
    
    def create_user(
        self,
        telegram_id: str,
        username: Optional[str] = None,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        timezone: str = "Asia/Jakarta"
    ) -> User:
        """Create a new user"""
        ics_token = secrets.token_urlsafe(32)
        
        user = User(
            telegram_id=telegram_id,
            username=username,
            first_name=first_name,
            last_name=last_name,
            timezone=timezone,
            ics_token=ics_token
        )
        
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        
        return user
    
    def update_timezone(self, user: User, timezone: str) -> User:
        """Update user timezone"""
        user.timezone = timezone
        self.db.commit()
        self.db.refresh(user)
        return user
    
    def get_all_active_users(self) -> List[User]:
        """Get all active users"""
        return self.db.query(User).filter(User.is_active == True).all()


class UserPreferenceRepository:
    """Repository for UserPreference operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_user_preferences(self, user_id: int) -> List[UserPreference]:
        """Get all preferences for a user"""
        return self.db.query(UserPreference).filter(
            UserPreference.user_id == user_id
        ).all()
    
    def get_preference(self, user_id: int, event_type: str) -> Optional[UserPreference]:
        """Get specific preference for a user"""
        return self.db.query(UserPreference).filter(
            UserPreference.user_id == user_id,
            UserPreference.event_type == event_type
        ).first()
    
    def create_or_update_preference(
        self,
        user_id: int,
        event_type: str,
        reminder_time: str = "H-1",
        enabled: bool = True
    ) -> UserPreference:
        """Create or update user preference"""
        preference = self.get_preference(user_id, event_type)
        
        if preference:
            preference.reminder_time = reminder_time
            preference.enabled = enabled
        else:
            preference = UserPreference(
                user_id=user_id,
                event_type=event_type,
                reminder_time=reminder_time,
                enabled=enabled
            )
            self.db.add(preference)
        
        self.db.commit()
        self.db.refresh(preference)
        return preference
    
    def delete_preference(self, user_id: int, event_type: str) -> bool:
        """Delete user preference"""
        preference = self.get_preference(user_id, event_type)
        if preference:
            self.db.delete(preference)
            self.db.commit()
            return True
        return False
