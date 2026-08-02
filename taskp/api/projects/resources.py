from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from taskp.models import Project, User, ProjectMember, Role
from taskp.extensions import db
from taskp.schemas import ProjectSchema, ProjectMemberSchema


# Définition des ressources (endpoints)
class ProjectListResource(Resource):

    project_schema = ProjectSchema()
    projects_schema = ProjectSchema(many=True)

    def get(self):
        """
        Récupérer la liste de tous les projets
        ---
        tag:
            - projects
        responses:
            200:
                description: Liste des projets retournés avec succès
                schema:
                    type: array
                    items:
                        properties:
                            id:
                                type: integer
                                example: 1
                            name:
                                type: string
                                example: "TaskPulse API"
                            description:
                                type: string
                                exemple: "Création de la nouvelle API"
        """
        projects = Project.query.all()
        return self.projects_schema.dump(projects), 200

    def post(self):
        """
        Créer un nouveau projet
        ---
        tag:
            - Projects
        responses:
            201:
                description: Projet créé avec succès
        """
        try:
            new_project_data = self.project_schema.load(request.json, session=db.session)
        except ValidationError as err:
            return {"message":"Validation Error", "Error": err.messages}, 400
        except Exception as err:
            return err.messages, 400

        db.session.add(new_project_data)
        db.session.commit()
        return self.project_schema.dump(new_project_data), 201

class ProjectItemResource(Resource):

    project_schema = ProjectSchema()

    def get(self, project_id):
        """
        Récupérer un projet spécifique
        """
        project = Project.query.get_or_404(project_id)
        return self.project_schema.dump(project), 200

    def put(self, project_id):

        project = Project.query.get_or_404(project_id)

        try:
            updated_project = self.project_schema.load(
                request.get_json(), 
                session=db.session, 
                instance=project, 
                partial=True
            )
        except ValidationError as err:
            return {"message":"Validation error", "error": err.messages}, 400
        except Exception as err:
            return {"message":"An error occurred", "details": str(err)}

        db.session.commit()
        return self.project_schema.dump(updated_project), 200

    def delete(self, project_id):
        project = Project.query.get_or_404(project_id)
        db.session.delete(project)
        db.session.commit()
        return "", 204

# Les membres d'un projet
class ProjectMemberListResource(Resource):

    project_member_schema = ProjectMemberSchema()
    project_members_schema = ProjectMemberSchema(many=True)

    def get(self, project_id):
        """
        Récupérer la liste des membre d'un projet
        """
        project = Project.query.get_or_404(project_id)

        # On sérialise la liste des membres liés à ce projet
        return self.project_members_schema.dump(project.members), 200

    def post(self, project_id):
        """
        Ajouter un membre à un projet (ou mettre à jour son rôle)
        """
        project = Project.query.get_or_404(project_id)
        data = request.get_json()

        user_id = data.get("user_id")
        role_name = data.get("role", "member")

        # Vérification si l'utilisateur existe
        user = User.query.get_or_404(user_id)

        # Vérification si l'utilisateur est DEJA membre de ce projet
        existing_member = ProjectMember.query.filter_by(
            project_id=project_id,
            user_id=user_id
        )

        if existing_member:
            # s'il existe déjà, on met à jour son rôle
            existing_member.role = Role[role_name]
            db.session.commit()
            return self.project_member_schema.dump(existing_member), 200

        # Sinon, création d'une nouvelle association
        new_member = ProjectMember(
            project_id=project.id,
            user_id=user.id,
            role=Role[role_name]
        )

        db.session.add(new_member)
        db.session.commit()
        return self.project_member_schema.dump(new_member), 201

    