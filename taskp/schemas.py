from .extensions import ma
from .models import Project, User

class ProjectSchema(ma.SQLAlchemyAutoSchema):

    class Meta:
        model = Project
        load_instance = True

# class UserSchema(ma.SQLAlchemyAutoSchema):

#     class Meta:
#         model = User
#         load_instance = True