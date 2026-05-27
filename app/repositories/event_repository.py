"""
Event repository for Islamic events
"""
from sqlalchemy.orm import Session
from app.models import IslamicEvent, ReminderContent, EventType
from typing import Optional, List
from datetime import datetime, timedelta


class EventRepository:
    """Repository for IslamicEvent operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_event_by_id(self, event_id: int) -> Optional[IslamicEvent]:
        """Get event by ID"""
        return self.db.query(IslamicEvent).filter(IslamicEvent.id == event_id).first()
    
    def get_events_by_date_range(
        self,
        start_date: datetime,
        end_date: datetime
    ) -> List[IslamicEvent]:
        """Get events within a date range"""
        return self.db.query(IslamicEvent).filter(
            IslamicEvent.gregorian_date >= start_date,
            IslamicEvent.gregorian_date <= end_date
        ).all()
    
    def get_events_by_category(self, category: EventType) -> List[IslamicEvent]:
        """Get events by category"""
        return self.db.query(IslamicEvent).filter(
            IslamicEvent.category == category
        ).all()
    
    def get_upcoming_events(self, days_ahead: int = 7) -> List[IslamicEvent]:
        """Get upcoming events"""
        now = datetime.utcnow()
        end_date = now + timedelta(days=days_ahead)
        return self.get_events_by_date_range(now, end_date)
    
    def create_event(
        self,
        title: str,
        gregorian_date: datetime,
        category: EventType,
        hijri_date: Optional[str] = None,
        title_arabic: Optional[str] = None,
        description: Optional[str] = None,
        is_recurring: bool = False,
        recurring_pattern: Optional[str] = None,
        content_id: Optional[int] = None
    ) -> IslamicEvent:
        """Create a new Islamic event"""
        event = IslamicEvent(
            title=title,
            title_arabic=title_arabic,
            hijri_date=hijri_date,
            gregorian_date=gregorian_date,
            category=category,
            description=description,
            is_recurring=is_recurring,
            recurring_pattern=recurring_pattern,
            content_id=content_id
        )
        
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        
        return event
    
    def get_all_events(self) -> List[IslamicEvent]:
        """Get all events"""
        return self.db.query(IslamicEvent).all()


class ReminderContentRepository:
    """Repository for ReminderContent operations"""
    
    def __init__(self, db: Session):
        self.db = db
    
    def get_content_by_id(self, content_id: int) -> Optional[ReminderContent]:
        """Get reminder content by ID"""
        return self.db.query(ReminderContent).filter(
            ReminderContent.id == content_id
        ).first()
    
    def create_content(
        self,
        title: str,
        body: str,
        virtue: Optional[str] = None,
        hadith: Optional[str] = None,
        hadith_source: Optional[str] = None,
        quran_verse: Optional[str] = None,
        quran_reference: Optional[str] = None
    ) -> ReminderContent:
        """Create new reminder content"""
        content = ReminderContent(
            title=title,
            body=body,
            virtue=virtue,
            hadith=hadith,
            hadith_source=hadith_source,
            quran_verse=quran_verse,
            quran_reference=quran_reference
        )
        
        self.db.add(content)
        self.db.commit()
        self.db.refresh(content)
        
        return content
    
    def get_all_content(self) -> List[ReminderContent]:
        """Get all reminder content"""
        return self.db.query(ReminderContent).all()
