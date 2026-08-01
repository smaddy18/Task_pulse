from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_migrate import Migrate
from flasgger import Swagger
from sqlalchemy.orm import declarative_base

Base = declarative_base()

# On instancie à vide (sans passer l'app Flask)
db = SQLAlchemy(model_class=Base)
ma = Marshmallow()
migrate = Migrate()
swagger = Swagger()
