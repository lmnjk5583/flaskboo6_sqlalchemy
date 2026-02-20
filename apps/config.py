from pathlib import Path
import os

basedir = os.path.abspath(os.path.dirname(__file__))
basedir = Path(__file__).parent.parent

print("basedir:", basedir)

class LocalConfig:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, '..', 'instance', 'app.db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False

config = {
    "local": LocalConfig,
}