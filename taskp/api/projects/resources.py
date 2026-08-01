from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from taskp.models import Project
from taskp.extensions import db
from taskp.schemas import ProjectSchema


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