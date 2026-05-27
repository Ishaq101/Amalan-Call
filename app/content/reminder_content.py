"""
Islamic event content - Educational material and reminders
"""

REMINDER_CONTENTS = {
    # Puasa Arafah
    "arafah": {
        "title": "Puasa Arafah",
        "body": "Besok Puasa Arafah",
        "virtue": "Puasa Arafah menghapus dosa setahun yang lalu dan setahun yang akan datang.",
        "hadith": "Rasulullah ﷺ bersabda: 'Puasa hari Arafah, aku berharap kepada Allah dapat menghapuskan dosa setahun sebelumnya dan setahun sesudahnya.'",
        "hadith_source": "HR. Muslim",
        "footer": "Jangan lupa persiapkan sahur malam ini 🤲"
    },
    
    # Puasa Asyura
    "asyura": {
        "title": "Puasa Asyura",
        "body": "Besok Puasa Asyura",
        "virtue": "Puasa Asyura menghapus dosa setahun yang lalu.",
        "hadith": "Rasulullah ﷺ bersabda: 'Puasa hari Asyura, aku berharap kepada Allah dapat menghapuskan dosa setahun yang lalu.'",
        "hadith_source": "HR. Muslim",
        "footer": "Disunnahkan juga puasa pada tanggal 9 Muharram (Tasu'a) 🤲"
    },
    
    # Puasa Senin Kamis
    "senin_kamis": {
        "title": "Puasa Senin Kamis",
        "body": "Hari ini Puasa Sunnah Senin-Kamis",
        "virtue": "Amal perbuatan diangkat pada hari Senin dan Kamis. Rasulullah ﷺ biasa berpuasa pada kedua hari ini.",
        "hadith": "Rasulullah ﷺ bersabda: 'Amal-amal manusia diperiksa pada setiap Senin dan Kamis, maka aku suka jika amalanku diperiksa saat aku sedang berpuasa.'",
        "hadith_source": "HR. Tirmidzi",
        "footer": "Semoga puasa kita diterima Allah ﷻ 🤲"
    },
    
    # Puasa Ayyamul Bidh
    "ayyamul_bidh": {
        "title": "Puasa Ayyamul Bidh",
        "body": "Hari ini Puasa Ayyamul Bidh (Hari Putih)",
        "virtue": "Puasa pada hari ke-13, 14, dan 15 setiap bulan Hijriah. Disebut hari putih karena malam harinya putih (terang bulan purnama).",
        "hadith": "Rasulullah ﷺ memerintahkan kami untuk berpuasa pada hari putih: 13, 14, dan 15 setiap bulan.",
        "hadith_source": "HR. Tirmidzi",
        "footer": "Puasa sunnah yang ringan dan penuh berkah 🤲"
    },
    
    # Puasa Syawal
    "syawal": {
        "title": "Puasa Syawal",
        "body": "Puasa Sunnah 6 Hari di Bulan Syawal",
        "virtue": "Barangsiapa berpuasa Ramadhan kemudian diikuti dengan 6 hari di bulan Syawal, maka seperti berpuasa sepanjang tahun.",
        "hadith": "Rasulullah ﷺ bersabda: 'Barangsiapa berpuasa Ramadhan, kemudian dia ikuti dengan enam hari dari bulan Syawal, maka dia seperti berpuasa selama setahun.'",
        "hadith_source": "HR. Muslim",
        "footer": "Dapat dilakukan secara berturut-turut atau terpisah di bulan Syawal 🤲"
    },
    
    # Idul Fitri
    "idul_fitri": {
        "title": "Idul Fitri",
        "body": "Selamat Hari Raya Idul Fitri",
        "virtue": "Hari kemenangan setelah sebulan berpuasa. Hari untuk bersyukur dan bersilaturahmi.",
        "hadith": "Dari Abu Hurairah radhiyallahu 'anhu, Rasulullah ﷺ bersabda: 'Umatku memiliki dua hari raya, mereka bergembira di keduanya.'",
        "hadith_source": "HR. Bukhari",
        "footer": "Taqabbalallahu minna wa minkum 🤲"
    },
    
    # Idul Adha
    "idul_adha": {
        "title": "Idul Adha",
        "body": "Selamat Hari Raya Idul Adha",
        "virtue": "Hari raya kurban. Mengenang keteladanan Nabi Ibrahim dan Ismail dalam ketaatan kepada Allah.",
        "hadith": "Rasulullah ﷺ berkurban dengan dua kambing kibas yang gemuk dan bertanduk.",
        "hadith_source": "HR. Bukhari & Muslim",
        "footer": "Mari berbagi kebahagiaan dengan menyembelih hewan kurban 🤲"
    },
    
    # Tahun Baru Hijriah
    "tahun_baru_hijriah": {
        "title": "Tahun Baru Hijriah",
        "body": "Selamat Tahun Baru Hijriah",
        "virtue": "Momentum untuk muhasabah dan meningkatkan kualitas ibadah di tahun baru.",
        "hadith": "Sesungguhnya bilangan bulan pada sisi Allah adalah dua belas bulan, dalam ketetapan Allah di waktu Dia menciptakan langit dan bumi.",
        "hadith_source": "QS. At-Taubah: 36",
        "footer": "Semoga tahun ini lebih baik dari tahun sebelumnya 🤲"
    },
    
    # Isra Mi'raj
    "isra_miraj": {
        "title": "Isra Mi'raj",
        "body": "Peringatan Isra Mi'raj Nabi Muhammad ﷺ",
        "virtue": "Perjalanan suci Nabi Muhammad ﷺ dari Masjidil Haram ke Masjidil Aqsa, kemudian naik ke Sidratul Muntaha untuk menerima perintah shalat 5 waktu.",
        "hadith": "Kemudian Allah mewajibkan atas umatku 50 shalat, lalu aku kembali kepada Musa, maka ia berkata: 'Apa yang telah diwajibkan Allah atas umatmu?' Aku jawab: '50 kali shalat.'...",
        "hadith_source": "HR. Bukhari",
        "footer": "Mari jaga shalat 5 waktu kita 🤲"
    },
    
    # Maulid Nabi
    "maulid_nabi": {
        "title": "Maulid Nabi",
        "body": "Maulid Nabi Muhammad ﷺ",
        "virtue": "Hari kelahiran Nabi Muhammad ﷺ. Momentum untuk memperbanyak shalawat dan meneladani akhlak beliau.",
        "hadith": "Sesungguhnya telah ada pada diri Rasulullah suri tauladan yang baik bagimu.",
        "hadith_source": "QS. Al-Ahzab: 21",
        "footer": "Allahumma shalli 'ala Muhammad 🤲"
    },
    
    # Ramadhan
    "ramadhan": {
        "title": "Ramadhan",
        "body": "Selamat Menunaikan Ibadah Puasa Ramadhan",
        "virtue": "Bulan penuh berkah, ampunan, dan pembebasan dari api neraka. Bulan diturunkannya Al-Qur'an.",
        "hadith": "Apabila datang bulan Ramadhan, dibukalah pintu-pintu surga, ditutuplah pintu-pintu neraka, dan setan-setan pun dibelenggu.",
        "hadith_source": "HR. Bukhari & Muslim",
        "footer": "Marhaban ya Ramadhan 🌙"
    }
}

# Mapping event types to content keys
EVENT_TYPE_TO_CONTENT = {
    "arafah": "arafah",
    "asyura": "asyura",
    "senin_kamis": "senin_kamis",
    "ayyamul_bidh": "ayyamul_bidh",
    "syawal": "syawal",
    "idul_fitri": "idul_fitri",
    "idul_adha": "idul_adha",
    "tahun_baru_hijriah": "tahun_baru_hijriah",
    "isra_miraj": "isra_miraj",
    "maulid_nabi": "maulid_nabi",
    "ramadhan": "ramadhan"
}


def get_reminder_content(event_type: str) -> dict:
    """Get reminder content by event type"""
    content_key = EVENT_TYPE_TO_CONTENT.get(event_type)
    if content_key and content_key in REMINDER_CONTENTS:
        return REMINDER_CONTENTS[content_key]
    return None


def format_reminder_message(event_type: str, include_footer: bool = True) -> str:
    """Format a complete reminder message"""
    content = get_reminder_content(event_type)
    if not content:
        return None
    
    message = f"🌙 *{content['title']}*\n\n"
    message += f"{content['body']}\n\n"
    
    if content.get('virtue'):
        message += f"*Keutamaan:*\n{content['virtue']}\n\n"
    
    if content.get('hadith'):
        message += f"{content['hadith']}\n"
        message += f"_{content['hadith_source']}_\n\n"
    
    if include_footer and content.get('footer'):
        message += f"{content['footer']}"
    
    return message
