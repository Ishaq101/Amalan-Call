# Amal Muslim Reminder Bot

Amal Muslim Reminder Bot adalah sistem pengingat ibadah berbasis Telegram dan kalender (`.ics`) yang membantu pengguna:

- mengetahui jadwal ibadah penting umat Islam
- menerima reminder otomatis
- sinkronisasi event ke kalender HP
- mendapatkan edukasi singkat dan dalil terkait ibadah

## Features

- 🌙 Islamic Calendar Events (Puasa Sunnah, Hari Besar Islam)
- 🤖 Telegram Reminder Bot
- 📅 ICS Calendar Subscription (Google Calendar, Apple Calendar, Outlook)
- ⚙️ User Preferences & Customization

## Tech Stack

- **Bot Platform**: Telegram Bot API
- **Backend**: FastAPI
- **Database**: PostgreSQL (Supabase)
- **ORM**: SQLAlchemy
- **Scheduler**: APScheduler
- **Calendar Generator**: Python `icalendar`
- **Hosting**: Render

## Project Structure

```
app/
├── api/              # API endpoints
├── bot/              # Telegram bot handlers
├── scheduler/        # APScheduler jobs
├── calendar/         # ICS calendar generation
├── services/         # Business logic
├── models/           # Database models
├── repositories/     # Data access layer
├── content/          # Reminder content & educational material
├── utils/            # Utility functions
└── config/           # Configuration settings
```

## Getting Started

### Prerequisites

- Python 3.9+
- PostgreSQL database
- Telegram Bot Token

### Installation

```bash
pip install -r requirements.txt
```

### Configuration

Create a `.env` file with the following variables:

```env
TELEGRAM_BOT_TOKEN=your_bot_token
DATABASE_URL=postgresql://user:password@host:port/dbname
SECRET_KEY=your_secret_key
```

### Running the Application

```bash
uvicorn app.main:app --reload
```

## License

MIT