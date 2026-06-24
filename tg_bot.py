from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, CommandHandler, filters, ContextTypes

TOKEN = "8619500166:AAF2IX2qa6qbO_7DkWQlfdPsYLiWxy4mpGk"

# 📁 ВСТАВЬ СВОЙ СПИСОК СЮДА
raw_data = """
269646	https://drive.google.com/uc?id=1QDevQ9vyu4XGSdqA41bv9Fk9wX88Gggk
1122	https://drive.google.com/uc?id=1xEUXFnFZfSgNb300VU8QZ3XLHOwiMvsy
1122	https://drive.google.com/uc?id=1P2tmFOf7BUAxygfv5QfvQ7rZYxaSIddS
1122	https://drive.google.com/uc?id=1bPCuqGv9k6tHTAGJvBdJEJuoUrEWA7fB
2684	https://drive.google.com/uc?id=1OW7aCwgkriw8Y1XS3G91d-dq-fbhlv-q
2684	https://drive.google.com/uc?id=18Damzak4h7SQdJb7-jlFQkGUoTmZd8cA
2489	https://drive.google.com/uc?id=1jLZa3sTuRpSVcILiVNKKUqVasxSIRATo
4038	https://drive.google.com/uc?id=1_RGKPYe5S-SJg4fmF4_TfExF23W4yRCC
4038	https://drive.google.com/uc?id=1QffnaAizz4gYIA0dS2MBHmZs6ApCCe6V
3414	https://drive.google.com/uc?id=1pFcfES0FD2uQrDVRH4LjCQsy204-QVDX
2618	https://drive.google.com/uc?id=1ZmPlSjhfCypN2ywsLTNQUJyO7xQ6OIvD
2463	https://drive.google.com/uc?id=1It2qWy10xaO8LGWGJyBb8jwU3jbHoPTc
2026	https://drive.google.com/uc?id=1GKfeI--_gSJ_B5Y3YMGYyNOvbxumVZqQ
4061	https://drive.google.com/uc?id=1ayQIue9mW-IVEfdtRInqs8RJ-6-Z5u-3
2060	https://drive.google.com/uc?id=16QnbEOu_2doFJEChhHAlbnOsx-kny7fy
2060	https://drive.google.com/uc?id=1z7mgPKSZOirEOAXhEf6esvNg4EPRqd1Z
2060	https://drive.google.com/uc?id=1mxXkHgo79nqleoNx6pdaX0-oEMoP3YID
190039	https://drive.google.com/uc?id=10430LG44-lJXF6FouTwViSEzJFUpoiqD
8730	https://drive.google.com/uc?id=12F6uIAhF7AzMP0NyvBrNjMDDMhCe_7V-
8730	https://drive.google.com/uc?id=1Yqq6_qBIo_squypAg3_H8PwocC8coLcr
266040	https://drive.google.com/uc?id=1d4prPdJbRHatGHsZrknac9pyRjFEhJsz
266067	https://drive.google.com/uc?id=1bBb47OeZvDNDeBPKKvRvPdnK7UuwjSfQ
266067	https://drive.google.com/uc?id=1d6Km7du_E2Y04g6ZON3G8U5XGjVQvE1P
8703	https://drive.google.com/uc?id=13lflQm0MnbRCwaQnuflRfnaRl5GZrQMx
8703	https://drive.google.com/uc?id=1UbfTu2y9aOs4TVM2Xwvlbtn893XKkmCF
3038	https://drive.google.com/uc?id=1kA2U1cvNKXVN1GE6moehAQpNbir6VlQL
2030	https://drive.google.com/uc?id=1aDKPoGdEi7MwJt1CdDDxaGSowwVgiV5C
2030	https://drive.google.com/uc?id=1RjCpLOC135JgZ63Qa9BIgQrD4ENLrGWW
3634	https://drive.google.com/uc?id=1yQkD10f5POHHYTcRVQWQa9J9xCc0TNkQ
3634	https://drive.google.com/uc?id=1C0QK9Wqst9naDPwIzmPMOFQkUtDrK-gV
3634	https://drive.google.com/uc?id=1OSovKa6I5XfK_QBHRPZkDDpsj0q0OxpH
677372	https://drive.google.com/uc?id=1UsUvtLhNn8zocqJR3-FGjGaTqU2yxkFX
677372	https://drive.google.com/uc?id=12hPv8DWIjc1rQkwNB9T_wrgortpDCAgO
2395	https://drive.google.com/uc?id=1WUKc8KOagcna1ucIugvKlJ_fYuOU9Yh6
2395	https://drive.google.com/uc?id=1IR5rQr0YRYrzMfbsMirV1gsbbgUFwty7
2395	https://drive.google.com/uc?id=1hI4h2lfeY0uv05eyt0HBfRuAXr9HltkE
2395	https://drive.google.com/uc?id=1uywDMnBKJh0wUpk7DQ9SHszB2V03Om_D
269752	https://drive.google.com/uc?id=1krD7pS4KyuozZoEkkRtnmcrlwdIpfMNf
7386	https://drive.google.com/uc?id=1g1tkf8ysSGmPywRC1gIyWY-ni7PqQMM
299741	https://drive.google.com/uc?id=156gpkuruEtu2a83hSTVJP9f5eMRykAst
"""

# 🔥 автоматически превращаем список в базу
products = {}

for line in raw_data.strip().split("\n"):
    if line.strip():
        art, url = line.split()

        if art not in products:
            products[art] = []

        products[art].append(url)


# 🚀 /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "👋 Напишите артикул товара\n"
        "и я пришлю фото с расцветками 📸"
    )


# 📦 обработка артикулов
async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    if text in products:
        for photo in products[text]:
            await update.message.reply_text(photo)
    else:
        await update.message.reply_text("❌ Артикул не найден")


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))

app.run_polling()