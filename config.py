import os

class Config:
    SECRET_KEY = "smart-health-sense-secret"


    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:@localhost/leapcell_db"
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JWT_SECRET_KEY = "jwt-smart-health-sense"
    UPLOAD_FOLDER = "static/uploads"

    HF_CHATBOT_API = "https://api-inference.huggingface.co/models/izath/chatbot"