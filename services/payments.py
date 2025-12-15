import requests

class PaymentService:

    @staticmethod
    def get_crypto_price(symbol="USDT"):
        try:
            url = "https://api.binance.com/api/v3/ticker/price"
            data = requests.get(url, params={"symbol": f"{symbol}BRL"}).json()
            return float(data["price"])
        except:
            return None

    @staticmethod
    def generate_pix_qr(amount: float):
        return f"PIX:{amount}:NEXTRUSTX"
