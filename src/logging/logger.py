# Python ka built-in logging module
# Ye application ke logs generate aur manage karne ke kaam aata hai
import logging

# OS related utilities (paths, env variables, directories, etc.)
import os

# RotatingFileHandler:
# Ye log file ko size limit ke baad rotate (new file banana) karta hai
# Taaki ek hi file unlimited size ki na ho jaaye
from logging.handlers import RotatingFileHandler

# dotenv library ka function
# Ye .env file se environment variables load karta hai
from dotenv import load_dotenv


# .env file ko read karke saare environment variables
# system environment me load kar deta hai
load_dotenv()


# Environment variable se LOG_LEVEL read kar rahe hain
# Agar LOG_LEVEL set nahi hai, to default "INFO" use hoga - in general "INFO" hi use hota hai production mai
# .upper() isliye taaki "info", "Info" bhi "INFO" ban jaaye
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()


# Logs directory ka naam define kar rahe hain
LOG_DIR = "logs"

# Ensure kar rahe hain ki logs directory exist karti ho
# exist_ok=True ka matlab:
# - Agar directory already exist karti hai to error mat do
# - Agar nahi hai to create kar do
os.makedirs(LOG_DIR, exist_ok=True)


# Log file ka full path bana rahe hain
# Example: logs/app.log
LOG_FILE_PATH = os.path.join(LOG_DIR, "app.log")


def get_logger(name: str) -> logging.Logger: #Type Hinting” / “Type Annotations
    """
    Ye function ek fully configured logger return karta hai.

    Logger:
    - Console par bhi logs print karega
    - File me bhi logs likhega (with rotation)
    - Production + debugging dono ke liye suitable
    """

    # Logger instance create / fetch kar rahe hain
    # name usually __name__ hota hai
    # Isse pata chalta hai log kis module se aa raha hai
    logger = logging.getLogger(name)

    # IMPORTANT SAFETY CHECK 🔥
    # Agar is logger pe pehle se handlers lage hue hain
    # to wahi logger return kar do
    #
    # Ye FastAPI, LangGraph, multi-import cases me
    # duplicate logs se bachata hai
    if logger.handlers:
        return logger

    # Logger ka level set kar rahe hain
    # Example: DEBUG, INFO, WARNING, ERROR
    # Ye env variable se control hota hai
    logger.setLevel(LOG_LEVEL)

    # Log ka format define kar rahe hain
    # Ye format audit logs aur debugging ke liye kaafi clean hota hai
    #
    # %(asctime)s  -> log ka timestamp
    # %(levelname)s -> INFO / ERROR / DEBUG
    # %(name)s -> logger ka naam (module name)
    # %(message)s -> actual log message
    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(name)s] - %(message)s"
    )

    # -------------------------
    # Console Handler
    # -------------------------

    # Console handler logs ko terminal / stdout par print karta hai
    console_handler = logging.StreamHandler()

    # Console handler ke liye format set kar rahe hain
    console_handler.setFormatter(formatter)

    # -------------------------
    # File Handler (Rotating)
    # -------------------------

    # RotatingFileHandler use kar rahe hain taaki:
    # - Log file ka size limited rahe
    # - Old logs delete na ho, backup ke form me rahein
    file_handler = RotatingFileHandler(
        LOG_FILE_PATH,              # logs/app.log
        maxBytes=5 * 1024 * 1024,    # 5 MB max file size
        backupCount=5               # 5 backup files rakho
    )

    # File handler ke liye bhi same format use kar rahe hain
    file_handler.setFormatter(formatter)

    # -------------------------
    # Handlers attach karna
    # -------------------------

    # Logger me console handler add kar rahe hain
    logger.addHandler(console_handler)

    # Logger me file handler add kar rahe hain
    logger.addHandler(file_handler)

    # propagate = False ka matlab:
    # Ye logs parent logger (root logger) tak forward nahi honge
    # Isse duplicate logging aur unwanted noise avoid hota hai
    logger.propagate = False

    # Fully configured logger return kar rahe hain
    return logger