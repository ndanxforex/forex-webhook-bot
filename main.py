from fastapi import FastAPI, Request
import requests
import os

app = FastAPI()

OANDA_API_KEY = os.getenv("OANDA_API_KEY")
OANDA_ACCOUNT_ID = os.getenv("OANDA_ACCOUNT_ID")

@app.post("/webhook")
async def webhook(request: Request):
    data = await request.json()
    action = data.get("action")
    symbol = data.get("symbol", "EUR_USD")

    if action == "buy":
        units = "100"
    elif action == "sell":
        units = "-100"
    else:
        return {"status": "ignored"}

    order = {
        "order": {
            "units": units,
            "instrument": symbol,
            "type": "MARKET",
            "positionFill": "DEFAULT"
        }
    }

    url = f"https://api-fxpractice.oanda.com/v3/accounts/{OANDA_ACCOUNT_ID}/orders"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {OANDA_API_KEY}"
    }

    r = requests.post(url, json=order, headers=headers)

    return {"status": "executed", "oanda_response": r.json()}
