from marshmallow import fields
from .extensions import ma
from .models import Project, User

class ProjectSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Project
        load_instance = True

class UserSchema(ma.SQLAlchemyAutoSchema):

    password = fields.String(required=True, load_only=True)

    class Meta:
        model = User
        load_instance = True

        # Exclut 'password_hash' de toute sérialisation (dump)
        exclude = ("password_hash",)

        # On n'expose jamais le hash dans le json de sortie
        dump_only = ("id", "created_at")