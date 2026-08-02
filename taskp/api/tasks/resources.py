from flask import request
from flask_restful import Resource
from marshmallow import ValidationError
from taskp.models import Task
from taskp.schemas import TaskSchema
from taskp.extensions import db


class TaskListResource(Resource):

    task_schema = TaskSchema()
    tasks_schema = TaskSchema(many=True)

    def get(self):
        tasks = Task.query.all()
        return self.tasks_schema.dump(tasks), 200

    def post(self):
        try:
            new_task = self.task_schema.load(request.get_json(), session=db.session)
        except ValidationError as err:
            return {"message":"Validation Error", "error": err.messages}, 400
        except Exception as err:
            return {"message":"An error occurred", "details": str(err)}, 500

        db.session.add(new_task)
        db.session.commit()
        return self.task_schema.dump(new_task), 201

class TaskItemResource(Resource):

    task_schema = TaskSchema()

    def get(self, task_id):
        task = Task.query.get_or_404(task_id)
        return self.task_schema.dump(task), 200

    def put(self, task_id):

        task = Task.query.get_or_404(task_id)

        try:
            updated_task = self.task_schema.load(
                request.get_json(),
                session=db.session,
                instance=task,
                partial=True
            )
        except ValidationError as err:
            return {"message": "Validation error", "error": err.messages}, 400
        except Exception as err:
            return {"message":"An error occurred", "details": str(err)}

        db.session.commit()
        return self.task_schema.dump(updated_task), 200

    def delete(self, task_id):
        task = Task.query.get_or_404(task_id)
        db.session.delete(task)
        db.session.commit()
        return "", 204