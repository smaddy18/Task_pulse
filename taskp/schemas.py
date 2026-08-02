from marshmallow import fields, EXCLUDE
from .extensions import ma
from .models import Project, User, Task, ProjectMember, Status, Priority, Role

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

class TaskSchema(ma.SQLAlchemyAutoSchema):

    status = fields.Enum(Status, by_value=False)
    priority = fields.Enum(Priority, by_value=False)

    class Meta:
        model = Task
        load_instance = True
        dump_only = ("id", "created_at")
        unknown = EXCLUDE # Ignore id et created_at si envoyé par erreur
        include_fk = True # Permet à Marshmallow d'inclure project_id et assignee_id


class ProjectMemberSchema(ma.SQLAlchemyAutoSchema):

    role = fields.Enum(Role, by_value=False)

    # Inclure les détails de l'utilisateur directement au lieu d'avoir uniquement user_id
    user = fields.Nested("UserSchema", only=("id", "first_name", "last_name", "email"))

    class Meta:
        model = ProjectMember
        load_instance = True
        unknown = EXCLUDE
        include_fk = True
        dump_only = ("joined_at",)
        exclude = ("user_id",)