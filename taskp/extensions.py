from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from sqlalchemy.orm import declarative_base
from flasgger import Swagger

Base = declarative_base()

# On instancie à vide (sans passer l'app Flask)
db = SQLAlchemy(model_class=Base)
ma = Marshmallow()
migrate = Migrate()
swagger = Swagger()
jwt = JWTManager()
