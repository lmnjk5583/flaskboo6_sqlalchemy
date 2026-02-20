import secrets

from flask import Flask, render_template, current_app
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from flask_wtf.csrf import CSRFProtect
from dotenv import load_dotenv
from pathlib import Path
from apps.config import config

print(Path(__file__))
print(Path(__file__).parent)

basedir = Path(__file__).parent.parent

load_dotenv(basedir/'.env')

# db 객체를 먼저 생성합니다.
db = SQLAlchemy()

# create_app 함수를 작성한다
# def create_app(config_key="local"):
#     # Flas
#     # k 인스턴스 생성
#     app = Flask(__name__)

#     db.init_app(app)
#     app.config.from_mapping(
#         SECRET_KEY = "2AZSMss3p5QPbcY2hBsJ",
#         SQLALCHEMY_DATABASE_URI=f"sqlite:///{basedir / 'local.sqlite'}",
#         SQLALCHEMY_TRACK_MODIFICATIONS=False
#     )
    
#     print("app:", app)
#     ctx=app.app_context()
#     print("ctx:", ctx)
#     ctx.push()
#     print("current_app:", current_app)
#     print("current_app.name:", current_app.name)

#     db.init_app(app)
#     Migrate(app, db)

#     # # crud 패키지로부터 views를 import한다
#     from apps.crud import views as crud_views

#     # # register_blueprint를 사용해 views의 crud를 앱에 등록한다
#     app.register_blueprint(crud_views.crud, url_prefix="/crud")

#     return app

def create_app(config_key="local"):
    app = Flask(__name__)

    # 1. [순서 변경] 설정을 먼저 앱에 등록해야 합니다!
    app.config.from_mapping(
        SECRET_KEY = "2AZSMss3p5QPbcY2hBsJ",
        # f-string 따옴표 중복 방지를 위해 바깥쪽을 "로 씁니다.
        SQLALCHEMY_DATABASE_URI=f"sqlite:///{basedir / 'local.sqlite'}",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
        SQLALCHEMY_ECHO = True,
    )

    # 2. [연결] 설정이 끝난 앱을 db 객체에 연결합니다.
    db.init_app(app)
    Migrate(app, db)
    
    # 디버깅용 출력 (유지)
    print("app:", app)
    with app.app_context(): # ctx.push() 대신 안전한 with 구문 추천
        print("current_app:", current_app)
        print("current_app.name:", current_app.name)

    # 3. Blueprint 등록
    from apps.crud import views as crud_views
    app.register_blueprint(crud_views.crud, url_prefix="/crud")

    return app
