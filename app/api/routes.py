"""
API Routes for Amal Muslim Reminder Bot
"""
from fastapi import APIRouter, Depends, HTTPException, Response
from sqlalchemy.orm import Session
from typing import List

from app.services.database import get_db
from app.repositories import UserRepository, UserPreferenceRepository, EventRepository
from app.calendar import generate_ics_string
from app.models import EventType
from app.content import format_reminder_message

router = APIRouter()


@router.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "message": "Amal Muslim Reminder Bot is running"}


@router.post("/register")
async def register_user(
    telegram_id: str,
    username: str = None,
    first_name: str = None,
    last_name: str = None,
    db: Session = Depends(get_db)
):
    """Register a new user"""
    user_repo = UserRepository(db)
    
    # Check if user already exists
    existing_user = user_repo.get_by_telegram_id(telegram_id)
    if existing_user:
        return {
            "message": "User already registered",
            "user_id": existing_user.id,
            "ics_token": existing_user.ics_token
        }
    
    # Create new user
    user = user_repo.create_user(
        telegram_id=telegram_id,
        username=username,
        first_name=first_name,
        last_name=last_name
    )
    
    return {
        "message": "User registered successfully",
        "user_id": user.id,
        "ics_token": user.ics_token
    }


@router.get("/calendar/{token}.ics")
async def get_ics_calendar(token: str, db: Session = Depends(get_db)):
    """Get ICS calendar feed for a user"""
    user_repo = UserRepository(db)
    event_repo = EventRepository(db)
    
    # Find user by token
    user = user_repo.get_by_ics_token(token)
    if not user:
        raise HTTPException(status_code=404, detail="Invalid calendar token")
    
    # Get all events (for now, get upcoming year)
    from datetime import datetime, timedelta
    now = datetime.utcnow()
    end_date = now + timedelta(days=365)
    
    events = event_repo.get_events_by_date_range(now, end_date)
    
    # Generate ICS
    ics_content = generate_ics_string(events, user.timezone)
    
    return Response(
        content=ics_content,
        media_type="text/calendar",
        headers={
            "Content-Disposition": f"attachment; filename=amal_calendar_{token}.ics"
        }
    )


@router.post("/preferences")
async def update_preferences(
    telegram_id: str,
    event_type: str,
    reminder_time: str = "H-1",
    enabled: bool = True,
    db: Session = Depends(get_db)
):
    """Update user preferences"""
    user_repo = UserRepository(db)
    pref_repo = UserPreferenceRepository(db)
    
    # Find user
    user = user_repo.get_by_telegram_id(telegram_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Validate event type
    try:
        event_type_enum = EventType(event_type)
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Invalid event type: {event_type}")
    
    # Update preference
    preference = pref_repo.create_or_update_preference(
        user_id=user.id,
        event_type=event_type,
        reminder_time=reminder_time,
        enabled=enabled
    )
    
    return {
        "message": "Preference updated successfully",
        "preference": {
            "event_type": preference.event_type.value,
            "reminder_time": preference.reminder_time,
            "enabled": preference.enabled
        }
    }


@router.get("/preferences/{telegram_id}")
async def get_user_preferences(telegram_id: str, db: Session = Depends(get_db)):
    """Get user preferences"""
    user_repo = UserRepository(db)
    
    # Find user
    user = user_repo.get_by_telegram_id(telegram_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    # Get preferences
    prefs = user_repo.get_user_preferences(user.id)
    
    return {
        "user_id": user.id,
        "preferences": [
            {
                "event_type": p.event_type.value,
                "reminder_time": p.reminder_time,
                "enabled": p.enabled
            }
            for p in prefs
        ]
    }


@router.get("/events/upcoming")
async def get_upcoming_events(days: int = 7, db: Session = Depends(get_db)):
    """Get upcoming Islamic events"""
    event_repo = EventRepository(db)
    
    events = event_repo.get_upcoming_events(days_ahead=days)
    
    return {
        "count": len(events),
        "events": [
            {
                "id": e.id,
                "title": e.title,
                "date": e.gregorian_date.isoformat(),
                "hijri_date": e.hijri_date,
                "category": e.category.value
            }
            for e in events
        ]
    }


@router.get("/reminder/preview/{event_type}")
async def preview_reminder(event_type: str):
    """Preview reminder message for an event type"""
    message = format_reminder_message(event_type)
    
    if not message:
        raise HTTPException(status_code=404, detail=f"No content for event type: {event_type}")
    
    return {
        "event_type": event_type,
        "message": message
    }
