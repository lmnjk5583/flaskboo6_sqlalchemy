import email

from flask import Blueprint, redirect, render_template, url_for
from flask_login import login_required

from apps.app import db
# from apps.crud.forms import UserForm
from apps.crud.models import User

# Blueprint로 crud 앱을 생성한다
crud = Blueprint(
    "crud",
    __name__,
    template_folder="templates",
    static_folder="static",
)

# index 엔드포인트를 작성하고 index.html을 반환한다
@crud.route("/")
def index():
    return render_template("crud/index.html")

@crud.route("/sql")
def sql():
    # db.session.query(User).all()
    # db.session.query(User).first()
    # db.session.query(User).get(2)
    # db.session.query(User).count()
    # db.session.query(User).paginate()
    # db.session.query(User).filter_by(id=2, username="admin").all()
    # db.session.query(User).limit(1).all()
    # db.session.query(User).limit(1).offset(2).all()
    # db.session.query(User).order_by("username").all()
    # db.session.query(User).group_by("username").all()

    db.session.query(User).all()

    # user = User(username="hong3", email="hong3@example.com", password="1234")
    # user = User(username="hong4", email="hong4@example.com", password="1234")
    user = User(username="hong5", email="hong5@example.com", password="1234")
    db.session.add(user)
    db.session.commit()

    db.session.query(User).all()
    return f"{user.username} 콘솔 로그를 확인바람"
