from datetime import datetime

from starlette.responses import JSONResponse
from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr, BaseModel, SecretStr
from typing import List

import os
from dotenv import load_dotenv



class EmailSchema(BaseModel):
    email: List[EmailStr]
    date_time: datetime
    user_name: str
    master_name: str
    service_name: str
load_dotenv()
password = os.getenv("MAIL_PASSWORD")
mail_username = os.getenv("MAIL_USERNAME")
mail_password_secret = SecretStr(password) # type: ignore
conf = ConnectionConfig(
    MAIL_USERNAME = mail_username,       # type: ignore
    MAIL_PASSWORD = mail_password_secret, 
    MAIL_FROM = mail_username, # type: ignore
    MAIL_PORT = 587,
    MAIL_SERVER = "smtp.mail.ru",
    MAIL_FROM_NAME = "barbershop",
    MAIL_STARTTLS = True,  
    MAIL_SSL_TLS = False,   
    USE_CREDENTIALS = True,
    VALIDATE_CERTS = False
)

DAYS_RU = ['понедельник', 'вторник', 'среду', 'четверг', 'пятницу', 'субботу', 'воскресенье']
MONTHS_RU = {
    "January": "Января",
    "February": "Февраля",
    "March": "Марта",
    "April": "Апреля",
    "May": "Мая",
    "June": "Июня",
    "July": "Июля",
    "August": "Августа",
    "September": "Сентября",
    "October": "Октября",
    "November": "Ноября",
    "December": "Декабря"
    }


def format_datetime(dt:datetime):
    return {
        "time": dt.strftime("%H:%M"),
        "day": dt.strftime("%d"),
        "date":dt.date(),
        "day_of_week": DAYS_RU[dt.weekday()],
        "month_ru": MONTHS_RU[dt.strftime("%B")]
    }



async def confirmation_by_mail(email: EmailSchema, token_confirm:str, token_cancel:str):
    formatted=format_datetime(email.date_time)
    html = f"""<!DOCTYPE html>
    <html lang="ru">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Подтверждение записи</title>
        <style>
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}
            
            body {{
                font-family: 'Segoe UI', 'Arial', sans-serif;
                background-color: #f4f6f9;
                margin: 0;
                padding: 0;
                line-height: 1.6;
            }}
            
            .container {{
                max-width: 600px;
                margin: 40px auto;
                background: #ffffff;
                border-radius: 16px;
                box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
                overflow: hidden;
            }}
            
            .header {{
                background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
                padding: 40px 30px;
                text-align: center;
                border-bottom: 4px solid #e94560;
            }}
            
            .header h1 {{
                color: #ffffff;
                font-size: 32px;
                font-weight: 700;
                margin-bottom: 8px;
                letter-spacing: 1px;
            }}
            
            .header .subtitle {{
                color: #a8b5c9;
                font-size: 16px;
                font-weight: 300;
            }}
            
            .content {{
                padding: 40px 35px;
                background: #ffffff;
            }}
            
            .greeting {{
                font-size: 22px;
                color: #1a1a2e;
                margin-bottom: 20px;
                font-weight: 600;
                text-align: center;
            }}
            
            .greeting span {{
                color: #e94560;
            }}
            
            .info-card {{
                background: linear-gradient(135deg, #f8f9fc 0%, #eef1f5 100%);
                border-radius: 12px;
                padding: 25px;
                margin: 25px 0;
                border-left: 5px solid #e94560;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
            }}
            
            .info-item {{
                display: flex;
                align-items: center;
                padding: 10px 0;
                border-bottom: 1px solid rgba(0, 0, 0, 0.06);
            }}
            
            .info-item:last-child {{
                border-bottom: none;
            }}
            
            .info-icon {{
                font-size: 22px;
                width: 40px;
                text-align: center;
                flex-shrink: 0;
            }}
            
            .info-label {{
                font-weight: 600;
                color: #4a4a6a;
                min-width: 100px;
                font-size: 15px;
            }}
            
            .info-value {{
                color: #1a1a2e;
                font-weight: 500;
                font-size: 16px;
            }}
            
            .info-value.highlight {{
                color: #e94560;
                font-weight: 700;
            }}
            
            .datetime-box {{
                background: linear-gradient(135deg, #e94560 0%, #c23152 100%);
                border-radius: 10px;
                padding: 20px;
                margin: 20px 0;
                text-align: center;
                color: #ffffff;
            }}
            
            .datetime-box .date {{
                font-size: 28px;
                font-weight: 700;
                letter-spacing: 1px;
            }}
            
            .datetime-box .time {{
                font-size: 22px;
                font-weight: 600;
                margin-top: 5px;
                opacity: 0.95;
            }}
            
            .datetime-box .day {{
                font-size: 16px;
                font-weight: 400;
                opacity: 0.85;
                margin-top: 5px;
            }}
            
            .action-box {{
                background: #f8f9fc;
                border-radius: 12px;
                padding: 30px 25px;
                margin: 25px 0;
                text-align: center;
                border: 2px solid #e8ecf1;
            }}
            
            .action-box .title {{
                font-size: 20px;
                font-weight: 700;
                color: #1a1a2e;
                margin-bottom: 25px;
            }}
            
            .button-group {{
                display: flex;
                gap: 15px;
                justify-content: center;
                flex-wrap: wrap;
            }}
            
            .btn {{
                display: inline-block;
                padding: 15px 35px;
                border-radius: 10px;
                text-decoration: none;
                font-weight: 700;
                font-size: 16px;
                text-align: center;
                transition: all 0.3s ease;
                min-width: 200px;
                letter-spacing: 0.5px;
            }}
            
            .btn-confirm {{
                background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
                color: #ffffff;
                box-shadow: 0 4px 15px rgba(76, 175, 80, 0.3);
            }}
            
            .btn-confirm:hover {{
                background: linear-gradient(135deg, #45a049 0%, #3d8b40 100%);
                box-shadow: 0 6px 20px rgba(76, 175, 80, 0.4);
                transform: translateY(-2px);
            }}
            
            .btn-cancel {{
                background: linear-gradient(135deg, #f44336 0%, #d32f2f 100%);
                color: #ffffff;
                box-shadow: 0 4px 15px rgba(244, 67, 54, 0.3);
            }}
            
            .btn-cancel:hover {{
                background: linear-gradient(135deg, #d32f2f 0%, #b71c1c 100%);
                box-shadow: 0 6px 20px rgba(244, 67, 54, 0.4);
                transform: translateY(-2px);
            }}
            
            .btn-icon {{
                font-size: 20px;
                margin-right: 8px;
            }}
            
            .message-box {{
                background: #fff3cd;
                border-radius: 10px;
                padding: 20px;
                margin: 25px 0;
                text-align: center;
                border: 1px solid #ffc107;
            }}
            
            .message-box .emoji {{
                font-size: 28px;
                display: block;
                margin-bottom: 8px;
            }}
            
            .message-box p {{
                color: #856404;
                font-size: 15px;
                margin: 5px 0;
            }}
            
            .divider {{
                height: 2px;
                background: linear-gradient(to right, transparent, #e94560, transparent);
                margin: 20px 0;
            }}
            
            .footer {{
                background: #f8f9fc;
                padding: 25px 35px;
                text-align: center;
                border-top: 1px solid #e8ecf1;
            }}
            
            .footer p {{
                color: #7a8a9e;
                font-size: 13px;
                margin: 5px 0;
            }}
            
            .footer .brand {{
                color: #1a1a2e;
                font-weight: 600;
                font-size: 15px;
            }}
            
            @media (max-width: 480px) {{
                .container {{
                    margin: 10px;
                    border-radius: 12px;
                }}
                
                .header {{
                    padding: 30px 20px;
                }}
                
                .header h1 {{
                    font-size: 24px;
                }}
                
                .content {{
                    padding: 25px 20px;
                }}
                
                .datetime-box .date {{
                    font-size: 22px;
                }}
                
                .datetime-box .time {{
                    font-size: 18px;
                }}
                
                .info-item {{
                    flex-wrap: wrap;
                }}
                
                .info-label {{
                    min-width: 80px;
                    font-size: 14px;
                }}
                
                .info-value {{
                    font-size: 14px;
                }}
                
                .button-group {{
                    flex-direction: column;
                    align-items: center;
                }}
                
                .btn {{
                    width: 100%;
                    max-width: 280px;
                }}
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <!-- Header -->
            <div class="header">
                <h1>Подтверждение записи</h1>
                <div class="subtitle">Барбершоп — стиль, который вас выделяет</div>
            </div>
            
            <!-- Content -->
            <div class="content">
                <!-- Greeting -->
                <div class="greeting">
                    Здравствуйте, <span>{email.user_name}</span>! 👋
                </div>
                
                <p style="color: #4a4a6a; font-size: 16px; margin-bottom: 20px; text-align: center;">
                    Пожалуйста, подтвердите или отмените вашу запись:
                </p>
                
                <!-- Date & Time Box -->
                <div class="datetime-box">
                    <div class="day">📅 {formatted['day_of_week']}</div>
                    <div class="date">{formatted['day']} {formatted['month_ru']}</div>
                    <div class="time">⏰ {formatted['time']}</div>
                </div>
                
                <!-- Info Card -->
                <div class="info-card">
                    <div class="info-item">
                        <span class="info-icon">💇</span>
                        <span class="info-label">Услуга:</span>
                        <span class="info-value highlight">{email.service_name}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-icon">👨</span>
                        <span class="info-label">Мастер:</span>
                        <span class="info-value highlight">{email.master_name}</span>
                    </div>
                    <div class="info-item">
                        <span class="info-icon">📍</span>
                        <span class="info-label">Адрес:</span>
                        <span class="info-value">г. Ульяновск, 1-пер Казанский, д. 32</span>
                    </div>
                </div>
                
                <div class="divider"></div>
                
                <!-- Action Buttons -->
                <div class="action-box">
                    <div class="title">Что вы хотите сделать?</div>
                    <div class="button-group">
                        <a href="http://127.0.0.1:8000/confirm/{token_confirm}" class="btn btn-confirm">
                            <span class="btn-icon">✅</span> Подтвердить запись
                        </a>
                        <a href="http://127.0.0.1:8000/confirm/{token_cancel}" class="btn btn-cancel">
                            <span class="btn-icon">❌</span> Отменить запись
                        </a>
                    </div>
                </div>
                
                <!-- Warning Message -->
                <div class="message-box">
                    <span class="emoji">⏰</span>
                    <p><strong>Важно:</strong> Пожалуйста, подтвердите запись в течение 24 часов.</p>
                    <p style="font-size: 14px; margin-top: 8px;">
                        Если вы не подтвердите запись, она будет автоматически отменена.
                    </p>
                </div>
            </div>
            
            <!-- Footer -->
            <div class="footer">
                <p class="brand">✂️ Парикмахерская «Здесь стригут»</p>
                <p>📞 +7 (999) 123-45-67  |  📧 http://127.0.0.1:8000</p>
                <p style="font-size: 12px; color: #a0b0c4;">
                    Это письмо сгенерировано автоматически. Пожалуйста, не отвечайте на него.
                </p>
                <p style="font-size: 12px; color: #a0b0c4; margin-top: 10px;">
                    © 2026 Здесь стригут. Все права защищены.
                </p>
            </div>
        </div>
    </body>
    </html>
    """

    message = MessageSchema(
        subject="ПАРИКМАХЕРСКАЯ",
        recipients=email.dict().get("email"), # type: ignore
        body=html,
        subtype=MessageType.html)
    
    fm = FastMail(conf)
    await fm.send_message(message)
    return JSONResponse(status_code=200, content={"message": "email has been sent"})


async def email_send(email: EmailSchema) -> JSONResponse:
 
    formatted=format_datetime(email.date_time)



    html = f"""
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Уведомление о записи</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', 'Arial', sans-serif;
            background-color: #f4f6f9;
            margin: 0;
            padding: 0;
            line-height: 1.6;
        }}
        
        .container {{
            max-width: 600px;
            margin: 40px auto;
            background: #ffffff;
            border-radius: 16px;
            box-shadow: 0 10px 40px rgba(0, 0, 0, 0.1);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            padding: 40px 30px;
            text-align: center;
            border-bottom: 4px solid #e94560;
        }}
        
        .header h1 {{
            color: #ffffff;
            font-size: 32px;
            font-weight: 700;
            margin-bottom: 8px;
            letter-spacing: 1px;
        }}
        
        .header .subtitle {{
            color: #a8b5c9;
            font-size: 16px;
            font-weight: 300;
        }}
        
        .content {{
            padding: 40px 35px;
            background: #ffffff;
        }}
        
        .greeting {{
            font-size: 22px;
            color: #1a1a2e;
            margin-bottom: 20px;
            font-weight: 600;
        }}
        
        .greeting span {{
            color: #e94560;
        }}
        
        .info-card {{
            background: linear-gradient(135deg, #f8f9fc 0%, #eef1f5 100%);
            border-radius: 12px;
            padding: 25px;
            margin: 25px 0;
            border-left: 5px solid #e94560;
            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
        }}
        
        .info-item {{
            display: flex;
            align-items: center;
            padding: 10px 0;
            border-bottom: 1px solid rgba(0, 0, 0, 0.06);
        }}
        
        .info-item:last-child {{
            border-bottom: none;
        }}
        
        .info-icon {{
            font-size: 22px;
            width: 40px;
            text-align: center;
            flex-shrink: 0;
        }}
        
        .info-label {{
            font-weight: 600;
            color: #4a4a6a;
            min-width: 100px;
            font-size: 15px;
        }}
        
        .info-value {{
            color: #1a1a2e;
            font-weight: 500;
            font-size: 16px;
        }}
        
        .info-value.highlight {{
            color: #e94560;
            font-weight: 700;
        }}
        
        .datetime-box {{
            background: linear-gradient(135deg, #e94560 0%, #c23152 100%);
            border-radius: 10px;
            padding: 20px;
            margin: 20px 0;
            text-align: center;
            color: #ffffff;
        }}
        
        .datetime-box .date {{
            font-size: 28px;
            font-weight: 700;
            letter-spacing: 1px;
        }}
        
        .datetime-box .time {{
            font-size: 22px;
            font-weight: 600;
            margin-top: 5px;
            opacity: 0.95;
        }}
        
        .datetime-box .day {{
            font-size: 16px;
            font-weight: 400;
            opacity: 0.85;
            margin-top: 5px;
        }}
        
        .message-box {{
            background: #f0f7ff;
            border-radius: 10px;
            padding: 20px;
            margin: 25px 0;
            text-align: center;
            border: 1px dashed #4a90d9;
        }}
        
        .message-box p {{
            color: #2c3e50;
            font-size: 15px;
            margin: 5px 0;
        }}
        
        .message-box .emoji {{
            font-size: 28px;
            display: block;
            margin-bottom: 8px;
        }}
        
        .footer {{
            background: #f8f9fc;
            padding: 25px 35px;
            text-align: center;
            border-top: 1px solid #e8ecf1;
        }}
        
        .footer p {{
            color: #7a8a9e;
            font-size: 13px;
            margin: 5px 0;
        }}
        
        .footer .brand {{
            color: #1a1a2e;
            font-weight: 600;
            font-size: 15px;
        }}
        
        .btn {{
            display: inline-block;
            background: #1a1a2e;
            color: #ffffff;
            padding: 12px 30px;
            border-radius: 8px;
            text-decoration: none;
            font-weight: 600;
            font-size: 15px;
            margin-top: 10px;
            transition: background 0.3s;
        }}
        
        .btn:hover {{
            background: #e94560;
        }}
        
        .divider {{
            height: 2px;
            background: linear-gradient(to right, transparent, #e94560, transparent);
            margin: 20px 0;
        }}
        
        @media (max-width: 480px) {{
            .container {{
                margin: 10px;
                border-radius: 12px;
            }}
            
            .header {{
                padding: 30px 20px;
            }}
            
            .header h1 {{
                font-size: 24px;
            }}
            
            .content {{
                padding: 25px 20px;
            }}
            
            .datetime-box .date {{
                font-size: 22px;
            }}
            
            .datetime-box .time {{
                font-size: 18px;
            }}
            
            .info-item {{
                flex-wrap: wrap;
            }}
            
            .info-label {{
                min-width: 80px;
                font-size: 14px;
            }}
            
            .info-value {{
                font-size: 14px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <div class="header">
            <h1>Подтверждение записи</h1>
            <div class="subtitle">Барбершоп — стиль, который вас выделяет</div>
        </div>
        
        <!-- Content -->
        <div class="content">
            <!-- Greeting -->
            <div class="greeting">
                Здравствуйте, <span>{email.user_name}</span>! 👋
            </div>
            
            <p style="color: #4a4a6a; font-size: 16px; margin-bottom: 20px;">
                Ждем вас в назначенное время!
            </p>
            
            <!-- Date & Time Box -->
            <div class="datetime-box">
                <div class="day">📅 {formatted['day_of_week']}</div>
                <div class="date">{formatted['day']} {formatted['month_ru']}</div>
                <div class="time">⏰ {formatted['time']}</div>
            </div>
            
            <!-- Info Card -->
            <div class="info-card">
                <div class="info-item">
                    <span class="info-icon">💇</span>
                    <span class="info-label">Услуга:</span>
                    <span class="info-value highlight">{email.service_name}</span>
                </div>
                <div class="info-item">
                    <span class="info-icon">👨</span>
                    <span class="info-label">Мастер:</span>
                    <span class="info-value highlight">{email.master_name}</span>
                </div>
                <div class="info-item">
                    <span class="info-icon">📍</span>
                    <span class="info-label">Адрес:</span>
                    <span class="info-value">г. Ульяновск, 1-пер Казанский, д. 32</span>
                </div>
            </div>
            
            <div class="divider"></div>
            
            <!-- Additional Info -->
            <div class="message-box">
                <span class="emoji">💡</span>
                <p><strong>Важно:</strong> Пожалуйста, приходите за 5-10 минут до записи.</p>
                <p style="font-size: 14px; color: #5a6a7e;">
                    Если вам нужно отменить или перенести запись, свяжитесь с нами за 2 часа до визита.
                </p>
            </div>
        </div>
        
        <!-- Footer -->
        <div class="footer">
            <p class="brand">✂️ Парикмахерская «Здесь стригут»</p>
            <p>📞 +7 (999) 123-45-67  |  📧 http://127.0.0.1:8000</p>
            <p style="font-size: 12px; color: #a0b0c4;">
                Это письмо сгенерировано автоматически. Пожалуйста, не отвечайте на него.
            </p>
            <p style="font-size: 12px; color: #a0b0c4; margin-top: 10px;">
                © 2026 Здесь стригут. Все права защищены.
            </p>
        </div>
    </div>
</body>
</html>
"""

    message = MessageSchema(
        subject="ПАРИКМАХЕРСКАЯ",
        recipients=email.dict().get("email"), # type: ignore
        body=html,
        subtype=MessageType.html)

    fm = FastMail(conf)
    await fm.send_message(message)
    return JSONResponse(status_code=200, content={"message": "email has been sent"})
