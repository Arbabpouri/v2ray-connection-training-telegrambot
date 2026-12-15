🌐 [English](README.md) · **فارسی**

# ربات تلگرام آموزش اتصال V2Ray

یک ربات تلگرام فارسی‌زبان نوشته‌شده با **Telethon** و **SQLAlchemy** برای ارائه آموزش‌های اتصال V2Ray روی ویندوز، اندروید و آیفون، بررسی عضویت اجباری در کانال‌ها و ارائه کانفیگ اختصاصی از طریق سیستم زیرمجموعه‌گیری.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Telethon](https://img.shields.io/badge/Telegram-Telethon-26A5E4?logo=telegram&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/ORM-SQLAlchemy-D71F00)
![SQLite](https://img.shields.io/badge/Database-SQLite-003B57?logo=sqlite&logoColor=white)

## امکانات

- **بررسی عضویت اجباری در کانال‌ها**: پیش از دسترسی به امکانات ربات، عضویت کاربر در کانال‌های تعریف‌شده در `BotConfigs.CHANNELS` بررسی می‌شود. در صورت ادمین نبودن ربات در یک کانال، آن کانال به‌صورت خودکار حذف شده و به ادمین اطلاع داده می‌شود.
- **منوی شروع و لینک دعوت اختصاصی**: پشتیبانی از دستور `/start` و لینک‌های رفرال `/start <inviter_id>`، دریافت مدیای خوش‌آمدگویی از پست کانال تلگرام و نمایش منوی شیشه‌ای اصلی.
- **آموزش اتصال برای پلتفرم‌های مختلف**: منوی تعاملی راهنما همراه با ارسال ویدیو/مدیا از کانال و لینک دانلود کلاینت‌ها برای:
  - **ویندوز** (`v2rayN`)
  - **اندروید** (`v2rayNG`)
  - **آیفون** (`V2Box`)
  - هندلرهای آموزشی تکمیلی برای تنظیم APN و IPv6 (`_ipv6`، `_ipv2`) و افزودن دستی ساب (`_add2`).
- **سیستم زیرمجموعه‌گیری و دریافت کانفیگ VIP**: ساخت لینک دعوت اختصاصی به همراه تصویر `bot/referral.jpg`، افزایش امتیاز دعوت‌کننده پس از تایید عضویت کاربر جدید (`+1` به `balance`)، ارسال اعلان به دعوت‌کننده و ارائه لینک کانفیگ VIP پس از رسیدن به حدنصاب `REFERRALS_REQUIRED`.
- **ذخیره‌سازی با SQLite و SQLAlchemy**: نگهداری شناسه کاربران، شماره تماس، موجودی امتیاز، وضعیت فعال‌سازی رفرال و معرف هر کاربر در فایل `database.db`.
- **تایید مخاطب با پیش‌شماره ایران**: بررسی مخاطب ارسال‌شده (`MessageMediaContact`) از نظر مطابقت با پیش‌شماره‌های ایران (`+98`، `98`، `0098`) و تطابق شناسه فرستنده.
- **ارسال پیام همگانی (`/send`)**: امکان ریپلای کردن دستور `/send` روی هر پیام توسط ادمین برای ارسال آن به تمام کاربران ثبت‌شده در دیتابیس همراه با مدیریت `FloodWaitError`.

## فناوری‌های استفاده‌شده

- **زبان**: Python 3.10 به بالا (استفاده از `match`/`case` و `int | None`)
- **کتابخانه تلگرام**: [Telethon](https://github.com/LonamiWebs/Telethon)
- **دیتابیس و ORM**: [SQLAlchemy](https://www.sqlalchemy.org/) + SQLite

## ساختار پروژه

```text
v2ray-connection-training-telegrambot/
├── bot/
│   ├── database.py      # مدل User، Base و پیکربندی موتور SQLite در SQLAlchemy
│   ├── main.py          # کلاس تنظیمات BotConfigs، کلاینت Telethon و هندلرهای ربات
│   └── referral.jpg     # تصویر ارسالی همراه با لینک زیرمجموعه‌گیری
├── .gitignore
├── README.fa.md
└── README.md
```

## راه‌اندازی و نصب

### پیش‌نیازها

- Python نسخه 3.10 یا بالاتر
- دریافت `API_ID` و `API_HASH` از [my.telegram.org](https://my.telegram.org)
- توکن ربات تلگرام از [@BotFather](https://t.me/BotFather)

### مراحل نصب

۱. کلون کردن مخزن:

```bash
git clone https://github.com/Arbabpouri/v2ray-connection-training-telegrambot.git
cd v2ray-connection-training-telegrambot
```

۲. ساخت و فعال‌سازی محیط مجازی (توصیه‌شده):

```bash
python -m venv venv
source venv/bin/activate
```

۳. نصب پیش‌نیازها:

```bash
pip install telethon sqlalchemy
```

## پیکربندی

تمامی تنظیمات ربات در کلاس `BotConfigs` در فایل [`bot/main.py`](bot/main.py) قرار دارند. پیش از اجرا مقادیر زیر را مقداردهی کنید:

| کلید | توضیح |
| --- | --- |
| `SESSION_NAME` | نام فایل سشن Telethon (پیش‌فرض: `"Bot"`). |
| `API_ID` | شناسه عددی API تلگرام از `my.telegram.org`. |
| `API_HASH` | مقدار هش API تلگرام از `my.telegram.org`. |
| `BOT_TOKEN` | توکن ربات دریافت‌شده از `@BotFather`. |
| `BOT_USERNAME` | نام کاربری ربات بدون `@` برای ساخت لینک دعوت. |
| `REFERRALS_REQUIRED` | تعداد دعوت‌های تاییدشده مورد نیاز برای دریافت کانفیگ VIP (پیش‌فرض: `5`). |
| `START_MEDIA` | لینک پست کانال تلگرام (`https://t.me/c/<channel_id>/<post_id>`) برای مدیای پیام شروع. |
| `REFERRAL_IMAGE` | مسیر تصویر ارسالی در بخش زیرمجموعه‌گیری (پیش‌فرض: `./referral.jpg`). |
| `MEDIAS` | نگاشت کلیدهای آموزشی (`windows`، `android`، `ios`، `ipv6`، `add2`، `ipv2`) به لیست لینک پست‌های کانال. |
| `START_CAPTION` | متن کپشن پیام `/start` و منوی اصلی. |
| `HELP_CAPTION` | متن راهنما شامل لینک دانلود `v2rayNG`، `V2Box` و `v2rayN`. |
| `IPV_CAPTION`، `ADD_CAPTION`، `IPV2_CAPTION` | متن کپشن‌های آموزشی تنظیم IPv6 در آیفون/اندروید و افزودن دستی. |
| `CHANNELS` | لیست شناسه عددی کانال‌های عضویت اجباری (ربات باید در آن‌ها ادمین باشد). |
| `ADMIN` | شناسه عددی تلگرام ادمین برای استفاده از `/send` و دریافت هشدارهای کانال. |

> **نکته:** فایل `bot/main.py` ماژول `database` را به‌صورت محلی ایمپورت می‌کند و مسیرهای `./referral.jpg` و `sqlite:///database.db` را نسبت به مسیر اجرای فعلی می‌خواند؛ بنابراین ربات را از داخل پوشه `bot/` اجرا کنید.

## نحوه استفاده

ربات را از داخل پوشه `bot/` اجرا کنید:

```bash
cd bot
python main.py
```

در اولین اجرا، در صورت نبود فایل `database.db`، دیتابیس به‌صورت خودکار در پوشه `bot/` ساخته می‌شود.

### دستورات و بخش‌های ربات

| دستور / دکمه | سطح دسترسی | عملکرد |
| --- | --- | --- |
| `/start` | کاربران | بررسی عضویت در کانال‌ها، ثبت کاربر و نمایش منوی اصلی. |
| `/start <user_id>` | کاربران | ثبت کاربر جدید و ثبت `<user_id>` به‌عنوان معرف (`invited_by`). |
| دکمه‌های شیشه‌ای منو | کاربران | مشاهده آموزش اتصال (`windows_help`، `android_help`، `ios_help`)، دریافت لینک دعوت (`referral`) و دریافت کانفیگ اختصاصی (`vip_config`). |
| `/send` *(به‌صورت ریپلای روی پیام)* | ادمین (`BotConfigs.ADMIN`) | ارسال همگانی پیام ریپلای‌شده به تمام کاربران ثبت‌شده در `database.db`. |
