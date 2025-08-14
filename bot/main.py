from telethon import TelegramClient, Button
from telethon.types import PeerUser, PeerChannel, MessageMediaContact
from telethon.events import NewMessage, CallbackQuery
from telethon.errors import ChatAdminRequiredError, ChannelPrivateError, UserNotParticipantError, FloodWaitError
from telethon.tl.functions.channels import GetParticipantRequest, GetFullChannelRequest
from telethon.custom import Message
from typing import Optional
from re import match
import asyncio
from database import Session, engine, User

class BotConfigs:

    SESSION_NAME = "Bot"
    API_ID = 123
    API_HASH = ""
    BOT_TOKEN = ""
    BOT_USERNAME = "BotBotVot" # withoud @
    REFERRALS_REQUIRED = 5
    
    START_MEDIA = "https://t.me/c/2838371658/4"
    REFERRAL_IMAGE = r"./referral.jpg"

    MEDIAS = {
        "windows": [
            "https://t.me/c/2817906092/21",

        ],
        "android": [
            "https://t.me/c/2817906092/19",

        ],
        "ipv6": [
            "https://t.me/c/2817906092/16",

        ],
        "add2": [
            "https://t.me/c/2817906092/16",

        ],
        "ipv2": [
            "https://t.me/c/2817906092/16",

        ],
        "ios": [
            "https://t.me/c/2817906092/20",
        ]
    }

    START_CAPTION = (
    "**😎 رایگان ولی لاکچری!**\n"
     "\n"
        "**🔥 با سرویس رایگان ما، محدودیت‌ها رو فراموش کن!**\n"
        "\n"
        "**🚀 اتصال پایدار و بروزرسانی سریع حتی روی اینترنت ملی**\n"
        "**🌍 سرورهای اختصاصی از هلند، آلمان و آمریکا**\n"
        "**⚡ سرعت و پایداری بی‌رقیب برای تجربه‌ای بی‌وقفه**\n"
        "**🛡️ حذف کامل تبلیغات پلتفرم‌ها**\n"
        "\n"
        "**ساب رایگان ⭐️** : `https://ir-sub.fun/?=yutlQRef`\n"
        "\n"
        "@MiTiVPN | **کانال اطلاع رسانی**\n"
    )
    
    HELP_CAPTION = (
        "🚨 **ویدیو آموزشی ارسالی ربات رو به صورت کامل مشاهده کنید**.\n"
        "\n"
        "🔗 **لینک دانلود نرم افزار مورد نیاز داخل  اندروید**\n"
        "https://github.com/2dust/v2rayNG/releases/tag/1.10.11\n"
        "\n"
        "🔗 **لینک دانلود V2Box داخل آیفون**\n"
        "https://apps.apple.com/us/app/v2box-v2ray-client/id6446814690\n"
        "\n"
        "🔗 **لینک دانلود نرم افزار مورد نیاز ویندوز**\n"
        "https://github.com/2dust/v2rayN/releases/tag/7.13.7\n"
        "\n"
        "@MiTiVPN | **کانال اطلاع رسانی**\n"
    )   
    
    IPV_CAPTION = (
    "**اینترنت آزاد برای همه,یا هیچکس** !\n"
    "\n"
    "**آموزش تنظیم APN برای استفاده از ipv6 در گوشی های ایفون :**\n"
    "\n"
    "**برای آیفون نیازمند به یک سایت واسط هستیم که طبق ویدیو به سادگی قابل انجام است.** !\n"
    "\n"
    " **آدرس سایت:**"
    "\n"
    "https://mobileconfig.azurewebsites.net\n"
    "\n"
    "**Support** : @SudoShark\n"
    "**Channel**: @SharkPublic"
    ) 
    
    ADD_CAPTION = (
    "**اینترنت آزاد برای همه,یا هیچکس** !\n"
    "\n"
    "**💡آموزش دستی اد کردن  برای موقعی که داخل برنامه میزنه شکست و بروزرسانی نمیشه**\n"
    "\n"
    "**🔹بعضی دیوایس ها یا اینترنت ها میتونن مشکل بخورن و اد نشه با این اموزش مشکلتون حل میشه**\n"
    "\n"
    "**Support** : @SudoShark\n"
    "**Channel**: @SharkPublic"
    ) 
    
    IPV2_CAPTION = (
    "**اینترنت آزاد برای همه,یا هیچکس** !\n"
    "\n"
    "**آموزش تنظیم APN برای استفاده از ipv6 در گوشی های اندروید** :\n"
    "\n"
    "**Support** : @SudoShark\n"
    "**Channel**: @SharkPublic"
    )
    
    CHANNELS = [
        2258272508,
        1201173165,
    ]

    ADMIN = 5671186665


client = TelegramClient(
    session=BotConfigs.SESSION_NAME,
    api_id=BotConfigs.API_ID,
    api_hash=BotConfigs.API_HASH,
).start(
    bot_token=BotConfigs.BOT_TOKEN
)


async def check_join(user_id: int, send_message: Optional[bool] = False) -> bool:

    if not BotConfigs.CHANNELS:
        return True

    not_joined = []
    not_admin = []

    for channel in BotConfigs.CHANNELS[:]:

        try:

            await client(GetParticipantRequest(PeerChannel(channel), PeerUser(int(user_id))))

        except UserNotParticipantError:

            full_channel = await client(GetFullChannelRequest(PeerChannel(channel_id=channel)))

            if not full_channel:
                continue
            
            not_joined.append(
                (
                    Button.url(text=full_channel.chats[0].title, url=full_channel.full_chat.exported_invite.link),
                )
            )
        
        except (ChatAdminRequiredError, ChannelPrivateError):
            not_admin.append(channel)
            BotConfigs.CHANNELS.remove(channel)

        except Exception as e:
            not_admin.append(channel)
            BotConfigs.CHANNELS.remove(channel)
        
    
    for channel in not_admin:
        try:
            await client.send_message((BotConfigs.ADMIN), message=f"کانال با ایدی {channel} ربات رو از ادمینی دراورد و ربات اونو حذف کرد")
        except Exception as e:
            print(e)
    
    if not not_joined:
        return True

    try:
        if send_message and not_joined:

            not_joined.append(
                (
                    Button.inline(text="تایید عضویت✅", data="acc_join"),
                )
            )

            await client.send_message(
                entity=PeerUser(user_id), 
                message= "⚠️ فقط با یکبار عضویت در کانال زیر"

        "میتونید از تمامی امکانات ربات استفاده کنید.\n"
        "بعد از عضویت دکمه **تایید عضویت** رو لمس کنید.", 
                buttons=not_joined
            )

    except Exception as e:
        print("error in send message for join channel : ". e)
    finally:
        return False
    
    
async def add_user(user_id: int, invited_by_user_id: int | None = None) -> None:
    is_joined = await check_join(user_id=user_id, send_message=True)
    with Session(engine) as session:
        user = session.query(User).filter_by(user_id=int(user_id)).first()

        inviter_user = None
        if invited_by_user_id or (user and user.invited_by):
            inviter_user = session.query(User).filter_by(
                user_id=int(invited_by_user_id or user.invited_by)
            ).first()

        if not user:
            user = User(
                user_id=int(user_id),
                invited_by=inviter_user.user_id if inviter_user else None,
                referral_active=False if inviter_user else None
            )
            session.add(user)
            session.commit()

        if not is_joined:
            return False

        if is_joined and inviter_user and not user.referral_active:
            user.referral_active = True
            inviter_user.balance += 1
            try:
                await client.send_message(
                    PeerUser(inviter_user.user_id),
                    f"🚨 یک نفر با لینک شما وارد ربات شد، موجودی شما : {inviter_user.balance}"
                )
            except:
                pass
            session.commit()

        return True

            

@client.on(event=NewMessage(incoming=True))
async def check_phone_number(event: Message) -> None:
    try:
        if not isinstance(event.media, MessageMediaContact):
            return
        # if not event.media.phone_number.startswith(('+98', '98, 0098')):
        if not match(r'^(98|\+98|0098)', event.media.phone_number):
            await event.reply(f"فقط شماره های ایرانی مورد قبول است\n{event.media.phone_number}")
            return
        if event.media.user_id != event.sender_id:
            await event.reply("لطفا شماره خودتان را ارسال کنید نه اشخاص دیگر را")
            return
        
        if await add_user(event.sender_id, phone_number=event.media.phone_number):
            await event.reply("حساب شما تایید شد", buttons=Button.clear())
            event.message.message = '/start'
            
    except Exception as e:
        print(e)


@client.on(event=NewMessage(pattern="^/start", incoming=True))
async def text_handler(event: Message) -> None:

    try:
        
        text = str(event.message.message)
        
        inviter = None
        if text.startswith('/start '):
            inviter = int(text.replace('/start ', ''))

        if not await add_user(event.sender_id, inviter):
            return

        info = BotConfigs.START_MEDIA.split('/')
        channel_id, post_id = info[-2], info[-1]

        if not channel_id and not post_id:
            await event.respond("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
            return

        message = await client.get_messages(PeerChannel(int(channel_id)), ids=int(post_id))

        if message:

            if message.media:

                await client.send_file(
                    event.chat_id, 
                    message.media, 
                    buttons=(
                        (
                            Button.inline(text="🎁 کانفیگ اختصاصی رایگان", data="vip_config"),
                        ),
                        (
                            Button.inline(text="📚 آموزش اتصال", data="help"),
                        ),
                    ),
                    caption=BotConfigs.START_CAPTION
                )
            else:

                await event.respond(message)
        
        else:
            await event.respond("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
            return

    except Exception as e:
        print("error in send media : ", e)
        await event.respond("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")


@client.on(event=CallbackQuery())
async def callback_handler(event: CallbackQuery.Event) -> None:

    data = str(event.data.decode())

    if not await add_user(event.sender_id):
        if data == "acc_join":
            await event.delete()
        return
    

    match data:

        case "help":
            await event.delete()
            
            await event.respond(
                "**📖 به بخش راهنمای ربات خوش آمدید**\n"
                "\n"
                "📱 اتصال به سرویس ها در همه نوع دیوایس ها ( **آیفون** **اندروید** **ویندوز** ) امکان پذیر است.\n"
                "\n"
                "💎 **نوع سرویس ها بصورت Subscription هستند، یعنی شما هیچ نگرانی بابت قطعی ندارید، همواره میتونید با یه دکمه متصل بشید.**\n"
                "\n"
                "🔗 **نحوه اتصال به سرویس هارا از طریق لینک های زیر مطالعه بفرمایید **برنامه مورد نیاز** + **آموزش قدم به قدم",
                buttons=(
                    (
                        Button.inline(text="آموزش اتصال ویندوز 💻", data="windows_help"),
                        Button.inline(text="آموزش اتصال اندروید 📱", data="android_help")
                    ),
                    (
                        Button.inline(text="آموزش اتصال آیفون 🔌", data="ios_help"),
                    ),
                    (
                    Button.inline(text="بازگشت ↪️", data="acc_join"),
                    )
                )
            )

        case "acc_join":

            try:
                info = BotConfigs.START_MEDIA.split('/')
                channel_id, post_id = info[-2], info[-1]

                if not channel_id and not post_id:
                    await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                    return

                message = await client.get_messages(PeerChannel(int(channel_id)), ids=int(post_id))

                if message:

                    if message.media:

                        await client.send_file(
                            event.chat_id, 
                            message.media, 
                            caption=BotConfigs.START_CAPTION, 
                            buttons=(
                                (
                                    Button.inline(text="🎁 کانفیگ اختصاصی رایگان", data="vip_config"),
                                ),
                                (
                                    Button.inline(text="📚 آموزش اتصال", data="help"),
                                ),
                            ),
                        )
                    else:

                        await event.respond(message)
                
                else:
                    await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                    return

            except Exception as e:
                print("error in send media : ", e)
                await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")

        case data if data.endswith("_help"):

            try:

                opration = data.split("_")[0]

                for media in BotConfigs.MEDIAS.get(opration, []):

                    info = media.split('/')
                    channel_id, post_id = info[-2], info[-1]

                    if not channel_id and not post_id:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

                    message = await client.get_messages(PeerChannel(int(channel_id)), ids=int(post_id))

                    if message:

                        if message.media:

                            await client.send_file(event.chat_id, message.media, caption=BotConfigs.HELP_CAPTION)
                        else:

                            await event.respond(message)
                    
                    else:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

            except Exception as e:
                print("error in send media : ", e)
                await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                
        case data if data.endswith("_ipv6"):
 
            try:

                opration = data.split("_")[0]

                for media in BotConfigs.MEDIAS.get(opration, []):

                    info = media.split('/')
                    channel_id, post_id = info[-2], info[-1]

                    if not channel_id and not post_id:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

                    message = await client.get_messages(PeerChannel(int(channel_id)), ids=int(post_id))

                    if message:

                        if message.media:

                            await client.send_file(event.chat_id, message.media, caption=BotConfigs.IPV_CAPTION)
                        else:

                            await event.respond(message)
                    
                    else:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

            except Exception as e:
                print("error in send media : ", e)
                await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")

        case data if data.endswith("_add2"):
 
            try:

                opration = data.split("_")[0]

                for media in BotConfigs.MEDIAS.get(opration, []):

                    info = media.split('/')
                    channel_id, post_id = info[-2], info[-1]

                    if not channel_id and not post_id:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

                    message = await client.get_messages(PeerChannel(int(channel_id)), ids=int(post_id))

                    if message:

                        if message.media:

                            await client.send_file(event.chat_id, message.media, caption=BotConfigs.ADD_CAPTION)
                        else:

                            await event.respond(message)
                    
                    else:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

            except Exception as e:
                print("error in send media : ", e)
                await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                
        case data if data.endswith("_ipv2"):
 
            try:

                opration = data.split("_")[0]

                for media in BotConfigs.MEDIAS.get(opration, []):

                    info = media.split('/')
                    channel_id, post_id = info[-2], info[-1]

                    if not channel_id and not post_id:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

                    message = await client.get_messages(PeerChannel(int(channel_id)), ids=int(post_id))

                    if message:

                        if message.media:

                            await client.send_file(event.chat_id, message.media, caption=BotConfigs.IPV2_CAPTION)
                        else:

                            await event.respond(message)
                    
                    else:
                        await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                        return

            except Exception as e:
                print("error in send media : ", e)
                await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
        
        case "referral":

            message = await client.send_file(
                entity=event.chat_id,
                file=BotConfigs.REFERRAL_IMAGE,
                message=f"لینک زیرمجموعه گیری شما : https://t.me/{BotConfigs.BOT_USERNAME}?start={event.sender_id}",
            )

            await client.send_message(
                entity=event.chat_id,
                message='این لینکو برا دوستات بفرست',
                reply_to=message
            )

        case "vip_config":
            
            with Session(engine) as session:
                user = session.query(User).filter_by(user_id=event.sender_id).first()
                
                if user.balance < BotConfigs.REFERRALS_REQUIRED:
                    await event.delete()
                    await event.respond(
                    f"**با دعوت دوستان از طریق لینک اختصاصی، بدون پرداخت حتی ۱ ریال کانفیگ اختصاصی بگیر و از اینترنت بدون مرز نامحدود استفاده کن!**\n\n"
                    f"**💡 برای استفاده از سرویس رایگان و حمایت از ما، کافیه دوستانتون رو به ربات دعوت کنید.**\n\n"
                    f"📢 شما باید {BotConfigs.REFERRALS_REQUIRED - user.balance} نفر دیگر را به ربات اضافه کنید.\n\n"
                    f"**منتظرت هستیم!** 💪",
                        buttons=(
                            (
                                Button.inline(text="با دعوت هر دوست، امتیاز بگیر!⭐️", data="referral"),
                            ),
                            (
                                Button.inline(text="🔙 برگشت", data="back_to_menu"),
                            ),
                        )
                    )
                    return
                
                user.balance -= BotConfigs.REFERRALS_REQUIRED
                session.commit()
                await event.respond("VIP : https://irlink.online/?mitivpn=eZMuxWfH#@MiTiConfigBot")
        
        case "back_to_menu":
            try:
                info = BotConfigs.START_MEDIA.split('/')
                channel_id, post_id = info[-2], info[-1]

                if not channel_id and not post_id:
                    await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                    return

                message = await client.get_messages(PeerChannel(int(channel_id)), ids=int(post_id))

                if message:
                    await event.delete()

                    if message.media:

                        await client.send_file(
                            event.chat_id, 
                            message.media, 
                            caption=BotConfigs.START_CAPTION, 
                            buttons=(
                                (
                                    Button.inline(text="🎁 کانفیگ اختصاصی رایگان", data="vip_config"),
                                ),
                                (
                                    Button.inline(text="📚 آموزش اتصال", data="help"),
                                ),
                            ),
                        )
                    else:

                        await event.respond(message)
                
                else:
                    await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")
                    return

            except Exception as e:
                print("error in send media : ", e)
                await event.edit("❌ مشکلی پیش آمد, این مورد را به پشتیبانی گزارش دهید")   
            

@client.on(event=NewMessage(pattern="/send", from_users=BotConfigs.ADMIN))
async def send_to_all(event: Message) -> None:
    try:
        
        if msg_id := event.reply_to_msg_id:
            
            msg = await client.get_messages(event.chat, ids=msg_id)
            if not msg:
                await event.reply('📍 پیامی یافت نشد')
                return
            
            with Session(engine) as session:
                users = session.query(User.user_id).all()
                
                for user in users:
                    try:
                        await asyncio.sleep(0.1)
                        await client.send_message(PeerUser(user[0]), msg)
                    except FloodWaitError as e:
                        await asyncio.sleep(e.seconds + 5)
                    except Exception as e:
                        print(e)
        
        else:
            await event.reply("📌 لطفا روی پیامی که میخواید ارسال کنید دستور /send رو ریپلای کنید")
    
    except Exception as e:
        print(e)


if __name__ == "__main__":
    print("bot is run")
    client.run_until_disconnected()
    