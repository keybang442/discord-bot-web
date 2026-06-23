import threading
import asyncio
from flask import Flask, request

import discord

TOKEN = "YOUR_TOKEN_HERE"
CHANNEL_ID = 880777543614095384

app = Flask(__name__)

intents = discord.Intents.default()
client = discord.Client(intents=intents)

@app.route("/")
def home():
    return """
    <h2>봇 채팅</h2>
    <form method="POST" action="/send">
        <input name="msg" style="width:300px">
        <button type="submit">전송</button>
    </form>
    """

@app.route("/send", methods=["POST"])
def send():
    msg = request.form["msg"]

    channel = client.get_channel(CHANNEL_ID)

    if channel:
        asyncio.run_coroutine_threadsafe(
            channel.send(msg),
            client.loop
        )

    return "전송 완료! <a href='/'>돌아가기</a>"

def run_web():
    app.run(host="0.0.0.0", port=5000)

@client.event
async def on_ready():
    print(f"로그인 완료: {client.user}")

threading.Thread(target=run_web).start()

client.run(TOKEN)