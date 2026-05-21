import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # ============================================================
    # TELEGRAM
    # ============================================================
    TELEGRAM_TOKEN: str = os.getenv("TELEGRAM_TOKEN", "")
    
    # ============================================================
    # BINANCE API
    # ============================================================
    USE_API_KEY: bool = os.getenv("USE_API_KEY", "false").lower() == "true"
    BINANCE_API_KEY: str = os.getenv("BINANCE_API_KEY", "")
    BINANCE_API_SECRET: str = os.getenv("BINANCE_API_SECRET", "")
    BINANCE_FUTURES_BASE_URL: str = "https://fapi.binance.com"
    
    # ============================================================
    # CACHE
    # ============================================================
    CACHE_BACKEND: str = os.getenv("CACHE_BACKEND", "memory")  # memory | redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # TTL cache theo từng timeframe (giây)
    CACHE_TTL: dict = {
        "15m": 5 * 60,        # 5 phút
        "1h":  15 * 60,       # 15 phút
        "4h":  30 * 60,       # 30 phút
        "1d":  60 * 60,       # 60 phút
    }

    RR_MIN: float = 1.5        # R/R tối thiểu
    RR_TARGET: float = 2.0     # R/R mục tiêu lý tưởng
    RR_CAP: float = 8.0        # R/R tối đa (tránh phi thực tế)
    
    # ============================================================
    # PHÂN TÍCH
    # ============================================================
    TIMEFRAMES: list = ["15m", "1h", "4h", "1d"]
    KLINE_LIMIT: int = 200          # Số nến lấy về
    
    # Danh sách coin gợi ý mặc định
    DEFAULT_COINS: list = [
        "BTCUSDT", "ETHUSDT", "BNBUSDT", "SOLUSDT", "XRPUSDT",
        "DOGEUSDT", "ADAUSDT", "AVAXUSDT", "LINKUSDT", "DOTUSDT",
        "MATICUSDT", "NEARUSDT", "ATOMUSDT", "LTCUSDT", "UNIUSDT",
    ]
    
    # Trọng số timeframe cho điểm tổng hợp
    TIMEFRAME_WEIGHTS: dict = {
        "15m": 0.10,
        "1h":  0.20,
        "4h":  0.35,
        "1d":  0.35,
    }
    
    # ============================================================
    # RISK MANAGEMENT
    # ============================================================
    DEFAULT_RISK_REWARD: float = 2.0   # TP2 = SL * 2
    ATR_SL_MULTIPLIER: float   = 1.5   # SL = ATR * 1.5
    ATR_TP1_MULTIPLIER: float  = 1.5   # TP1 = ATR * 1.5
    ATR_TP2_MULTIPLIER: float  = 3.0   # TP2 = ATR * 3.0
    
    # ============================================================
    # RATE LIMIT PROTECTION
    # ============================================================
    MAX_CONCURRENT_REQUESTS: int = 5
    REQUEST_DELAY_SECONDS: float = 0.2

config = Config()