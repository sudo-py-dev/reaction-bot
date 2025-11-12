# בוט ריגשונים אוטומטים

בוט טלגרם שמאפשר להגדיר ריגשונים אוטומטיים להודעות בקבוצות.

## תכונות עיקריות

- הגדרת ריגשונים אוטומטיים להודעות בקבוצות
- תמיכה במספר שפות
- ממשק ניהול נוח
- תמיכה במנהלי קבוצות

## התקנה

1. שכפל את המאגר:
```bash
git clone https://github.com/sudo-py-dev/reaction-bot.git
cd reaction-bot
```

2. התקן את ספריות הנדרשות:
```bash
pip install -r requirements.txt
```

3. צור קובץ `.env` והזן את פרטי הגישה שלך:
```env
API_ID=your_api_id
API_HASH=your_api_hash
BOT_TOKEN=your_bot_token
DATABASE_URL=sqlite:///database.db
```

## הפעלה

```bash
python main.py
```

## שימוש

1. הוסף את הבוט לקבוצה שלך
2. הגדר את הבוט כמנהל בקבוצה
3. השתמש בפקודות הבאות:
   - `/reactions` - עידכון רשימת ריגשונים
   - `/help` - הצג עזרה

## רישיון

MIT [LICENSE](LICENSE)

---
[English Version](README.en.md)
