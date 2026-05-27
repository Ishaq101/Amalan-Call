"""
Islamic Event Generator
Generates Islamic calendar events based on known dates
"""
from datetime import datetime, timedelta
from typing import List, Dict
import pandas as pd

from app.models import IslamicEvent, EventType, ReminderContent
from app.content import get_reminder_content


# Known Islamic event dates (Gregorian) for 2024-2030
# Note: These are approximate and may vary by 1 day depending on moon sighting
ISLAMIC_EVENTS_DB = [
    # 2025
    {
        "title": "Puasa Arafah",
        "date": datetime(2025, 6, 5),
        "hijri_date": "9 Dzul Hijjah 1446",
        "category": EventType.ARAFAH,
        "content_key": "arafah"
    },
    {
        "title": "Idul Adha",
        "date": datetime(2025, 6, 6),
        "hijri_date": "10 Dzul Hijjah 1446",
        "category": EventType.IDUL_ADHA,
        "content_key": "idul_adha"
    },
    {
        "title": "Tahun Baru Hijriah",
        "date": datetime(2025, 6, 27),
        "hijri_date": "1 Muharram 1447",
        "category": EventType.TAHUN_BARU_HIJRIAH,
        "content_key": "tahun_baru_hijriah"
    },
    {
        "title": "Asyura",
        "date": datetime(2025, 7, 6),
        "hijri_date": "10 Muharram 1447",
        "category": EventType.ASYURA,
        "content_key": "asyura"
    },
    {
        "title": "Maulid Nabi",
        "date": datetime(2025, 9, 5),
        "hijri_date": "12 Rabiul Awal 1447",
        "category": EventType.MAULID_NABI,
        "content_key": "maulid_nabi"
    },
    {
        "title": "Isra Mi'raj",
        "date": datetime(2025, 8, 27),
        "hijri_date": "27 Rajab 1447",
        "category": EventType.ISRA_MIRAJ,
        "content_key": "isra_miraj"
    },
    {
        "title": "Ramadhan",
        "date": datetime(2025, 3, 1),
        "hijri_date": "1 Ramadhan 1446",
        "category": EventType.RAMADHAN,
        "content_key": "ramadhan",
        "duration_days": 29
    },
    {
        "title": "Idul Fitri",
        "date": datetime(2025, 3, 31),
        "hijri_date": "1 Syawal 1446",
        "category": EventType.IDUL_FITRI,
        "content_key": "idul_fitri"
    },
    
    # 2026
    {
        "title": "Puasa Arafah",
        "date": datetime(2026, 5, 26),
        "hijri_date": "9 Dzul Hijjah 1447",
        "category": EventType.ARAFAH,
        "content_key": "arafah"
    },
    {
        "title": "Idul Adha",
        "date": datetime(2026, 5, 27),
        "hijri_date": "10 Dzul Hijjah 1447",
        "category": EventType.IDUL_ADHA,
        "content_key": "idul_adha"
    },
    {
        "title": "Tahun Baru Hijriah",
        "date": datetime(2026, 6, 17),
        "hijri_date": "1 Muharram 1448",
        "category": EventType.TAHUN_BARU_HIJRIAH,
        "content_key": "tahun_baru_hijriah"
    },
    {
        "title": "Asyura",
        "date": datetime(2026, 6, 26),
        "hijri_date": "10 Muharram 1448",
        "category": EventType.ASYURA,
        "content_key": "asyura"
    },
    {
        "title": "Maulid Nabi",
        "date": datetime(2026, 8, 25),
        "hijri_date": "12 Rabiul Awal 1448",
        "category": EventType.MAULID_NABI,
        "content_key": "maulid_nabi"
    },
    {
        "title": "Isra Mi'raj",
        "date": datetime(2026, 8, 16),
        "hijri_date": "27 Rajab 1448",
        "category": EventType.ISRA_MIRAJ,
        "content_key": "isra_miraj"
    },
    {
        "title": "Ramadhan",
        "date": datetime(2026, 2, 18),
        "hijri_date": "1 Ramadhan 1447",
        "category": EventType.RAMADHAN,
        "content_key": "ramadhan",
        "duration_days": 29
    },
    {
        "title": "Idul Fitri",
        "date": datetime(2026, 3, 20),
        "hijri_date": "1 Syawal 1447",
        "category": EventType.IDUL_FITRI,
        "content_key": "idul_fitri"
    },
]


class IslamicEventGenerator:
    """Generate Islamic calendar events"""
    
    def __init__(self):
        self.events_db = ISLAMIC_EVENTS_DB
    
    def generate_fixed_events(self, start_year: int = None, end_year: int = None) -> List[Dict]:
        """
        Generate fixed Islamic events (yearly recurring)
        
        Returns:
            List of event dictionaries
        """
        if not start_year:
            start_year = datetime.now().year
        if not end_year:
            end_year = start_year + 5
        
        return [
            event for event in self.events_db
            if start_year <= event["date"].year <= end_year
        ]
    
    def generate_senin_kamis(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """
        Generate Senin-Kamis (Monday-Thursday) fasting dates
        
        Returns:
            List of event dictionaries
        """
        events = []
        current = start_date
        
        while current <= end_date:
            # Monday = 0, Thursday = 3
            if current.weekday() in [0, 3]:
                events.append({
                    "title": "Puasa Senin Kamis",
                    "date": current,
                    "category": EventType.SENIN_KAMIS,
                    "content_key": "senin_kamis",
                    "is_recurring": True,
                    "recurring_pattern": "weekly"
                })
            current += timedelta(days=1)
        
        return events
    
    def generate_ayyamul_bidh(self, start_date: datetime, end_date: datetime) -> List[Dict]:
        """
        Generate Ayyamul Bidh (13th, 14th, 15th of Islamic month)
        Approximate using Gregorian calendar
        
        Returns:
            List of event dictionaries
        """
        events = []
        current = start_date
        
        while current <= end_date:
            # 13th, 14th, 15th of each Gregorian month (approximation)
            if current.day in [13, 14, 15]:
                events.append({
                    "title": "Puasa Ayyamul Bidh",
                    "date": current,
                    "category": EventType.AYYAMUL_BIDH,
                    "content_key": "ayyamul_bidh",
                    "is_recurring": True,
                    "recurring_pattern": "monthly"
                })
            current += timedelta(days=1)
        
        return events
    
    def generate_puasa_syawal(self, year: int) -> List[Dict]:
        """
        Generate 6 days of Syawal fasting
        Starting from 2nd Syawal (after Idul Fitri)
        
        Returns:
            List of event dictionaries
        """
        events = []
        
        # Find Idul Fitri for the year
        idul_fitri = None
        for event in self.events_db:
            if event["category"] == EventType.IDUL_FITRI and event["date"].year == year:
                idul_fitri = event["date"]
                break
        
        if idul_fitri:
            # 6 days starting from 2nd Syawal
            for i in range(6):
                date = idul_fitri + timedelta(days=i+1)
                events.append({
                    "title": f"Puasa Syawal Hari {i+1}",
                    "date": date,
                    "category": EventType.SYAWAL,
                    "content_key": "syawal",
                    "is_recurring": False
                })
        
        return events
    
    def get_all_events_for_year(self, year: int) -> List[Dict]:
        """
        Get all Islamic events for a specific year
        
        Returns:
            List of all event dictionaries
        """
        all_events = []
        
        # Fixed events
        fixed_events = self.generate_fixed_events(year, year)
        all_events.extend(fixed_events)
        
        # Senin-Kamis (whole year)
        start_date = datetime(year, 1, 1)
        end_date = datetime(year, 12, 31)
        
        senin_kamis = self.generate_senin_kamis(start_date, end_date)
        all_events.extend(senin_kamis)
        
        # Ayyamul Bidh (whole year)
        ayyamul_bidh = self.generate_ayyamul_bidh(start_date, end_date)
        all_events.extend(ayyamul_bidh)
        
        # Puasa Syawal
        syawal = self.generate_puasa_syawal(year)
        all_events.extend(syawal)
        
        # Sort by date
        all_events.sort(key=lambda x: x["date"])
        
        return all_events


def create_event_from_dict(event_data: Dict) -> IslamicEvent:
    """Create an IslamicEvent object from dictionary"""
    content_key = event_data.get("content_key")
    content_id = None
    
    return IslamicEvent(
        title=event_data["title"],
        gregorian_date=event_data["date"],
        hijri_date=event_data.get("hijri_date"),
        category=event_data["category"],
        is_recurring=event_data.get("is_recurring", False),
        recurring_pattern=event_data.get("recurring_pattern"),
        content_id=content_id
    )
