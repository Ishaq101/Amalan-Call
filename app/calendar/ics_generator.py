"""
ICS Calendar Generator for Islamic Events
"""
from icalendar import Calendar, Event
from datetime import datetime, timedelta
from typing import List
import pytz

from app.models import IslamicEvent
from app.config.settings import settings


def generate_ics_calendar(
    events: List[IslamicEvent],
    user_timezone: str = "Asia/Jakarta"
) -> Calendar:
    """
    Generate an ICS calendar from Islamic events
    
    Args:
        events: List of IslamicEvent objects
        user_timezone: User's timezone
        
    Returns:
        Calendar object
    """
    cal = Calendar()
    cal.add('prodid', '-//Amal Muslim Reminder Bot//amal.bot//')
    cal.add('version', '2.0')
    cal.add('calscale', 'GREGORIAN')
    cal.add('method', 'PUBLISH')
    cal.add('x-wr-calname', 'Kalender Islam - Amal Bot')
    cal.add('x-wr-timezone', user_timezone)
    
    tz = pytz.timezone(user_timezone)
    
    for event in events:
        ics_event = Event()
        
        # Unique ID
        ics_event.add('uid', f'islamic-event-{event.id}@amal.bot')
        
        # Summary/Title
        summary = event.title
        if event.title_arabic:
            summary = f"{event.title} - {event.title_arabic}"
        ics_event.add('summary', summary)
        
        # Description
        description = ""
        if event.description:
            description += f"{event.description}\n\n"
        
        if event.hijri_date:
            description += f"Tanggal Hijriah: {event.hijri_date}\n"
        
        # Add content information if available
        if event.content:
            if event.content.virtue:
                description += f"\nKeutamaan:\n{event.content.virtue}\n"
            if event.content.hadith:
                description += f"\n{event.content.hadith}\n"
                description += f"({event.content.hadith_source})\n"
        
        ics_event.add('description', description)
        
        # Start and end time
        start_date = event.gregorian_date
        if not isinstance(start_date, datetime):
            start_date = datetime.combine(start_date, datetime.min.time())
        
        # Make sure it's timezone-aware
        if start_date.tzinfo is None:
            start_date = tz.localize(start_date)
        
        ics_event.add('dtstart', start_date)
        
        # End date (if specified, otherwise same as start + 1 day for all-day events)
        if event.end_date:
            end_date = event.end_date
            if not isinstance(end_date, datetime):
                end_date = datetime.combine(end_date, datetime.min.time())
            if end_date.tzinfo is None:
                end_date = tz.localize(end_date)
        else:
            # All-day event: end is next day
            end_date = start_date + timedelta(days=1)
        
        ics_event.add('dtend', end_date)
        
        # Timestamp
        ics_event.add('dtstamp', datetime.now(tz))
        
        # Category
        if event.category:
            ics_event.add('categories', [event.category.value])
        
        # Transparency (show as busy or free)
        ics_event.add('transp', 'TRANSPARENT')  # Show as free time
        
        # Alarm/Reminder (1 day before at 8 PM)
        alarm = {'action': 'DISPLAY', 'trigger': timedelta(hours=-24)}
        ics_event.add('alarm', alarm)
        
        cal.add_component(ics_event)
    
    return cal


def generate_ics_string(events: List[IslamicEvent], user_timezone: str = "Asia/Jakarta") -> str:
    """
    Generate ICS string from events
    
    Args:
        events: List of IslamicEvent objects
        user_timezone: User's timezone
        
    Returns:
        ICS calendar as string
    """
    cal = generate_ics_calendar(events, user_timezone)
    return cal.to_ical().decode('utf-8')


def create_all_day_event(
    title: str,
    date: datetime,
    description: str = "",
    location: str = ""
) -> Event:
    """
    Create an all-day event for the calendar
    
    Args:
        title: Event title
        date: Event date
        description: Event description
        location: Event location
        
    Returns:
        Event object
    """
    event = Event()
    event.add('summary', title)
    event.add('dtstart', date)
    event.add('dtend', date + timedelta(days=1))
    event.add('dtstamp', datetime.utcnow())
    
    if description:
        event.add('description', description)
    
    if location:
        event.add('location', location)
    
    return event
