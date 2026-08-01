from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from werkzeug.security import check_password_hash, generate_password_hash
from taskp.schemas import UserSchema
from taskp.models import User
from taskp.extensions import db

class UserListResource(Resource):

    user_schema = UserSchema()
    users_schema = UserSchema(many=True)

    def get(self):
        users = User.query.all()
        return self.users_schema.dump(users), 200

    def post(self):
        json_data = request.get_json()

        try:
            new_user = self.user_schema.load(json_data, session=db.session)
        except ValidationError as err:
            return {"message":"Validation Error", "error": err.messages}, 400
        except Exception as err:
            return {"message":"An error occurred", "details": str(err)}, 500

        # Récupérer le mot de passe en clair du JSON et générer le hash sur la colonne DB
        plain_password = json_data.get("password")

        if plain_password:
            new_user.password_hash = generate_password_hash(plain_password)
        

        db.session.add(new_user)
        db.session.commit()
        return self.user_schema.dump(new_user), 201

class UserItemResource(Resource):

    user_schema = UserSchema()

    def get(self, user_id):
        user = User.query.get_or_404(user_id)
        return self.user_schema.dump(user), 200

    def put(self, user_id):
        user = User.query.get_or_404(user_id)

        try:
            updated_user = self.user_schema.load(
                request.get_json(), 
                session=db.session,
                partial=True,
                instance=user
            )
        except ValidationError as err:
            return {"message":"Validation Error", "error": err.messages}, 400
        except Exception as err:
            return {"message":"An error occurred", "details": str(err)}, 500

        db.session.commit()
        return self.user_schema.dump(updated_user), 200

    def delete(self, user_id):
        user = User.query.get_or_404(user_id)
        db.session.delete(user)
        db.session.commit()
        return "", 204
        