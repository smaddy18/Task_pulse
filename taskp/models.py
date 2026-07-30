import enum
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# Définir les différents Rôles
class Role(enum.Enum):
    owner = 0
    admin = 1
    member = 2

class Status(enum.Enum):
    todo = 0
    in_progress = 1
    done = 2

class Priority(enum.Enum):
    low = 0
    medium = 1
    high = 2

# Table d'association / Membres du projet (Relation N-N avec attribut)
class ProjetMember(db.Model):
    __tablename__ = "project_members"

    user_id = db.Column(db.Integer, db.ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    project_id = db.Column(db.Integer, db.ForeingKey("projects.id", ondelete="CASCADE"), primary_key=True)
    role = db.Column(db.Enum(Role), default=Role.member, nullable=False)
    joined_at = db.Column(db.DateTime, default=datetime.now())


# Table des Membres
class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(100), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(50), unique=True, index=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.now())

    # Relations
    assigned_tasks = db.relationship("Task", backref="assignee", lazy=True)
    projects = db.relationship("ProjectMember", backref="user", cascade="all, delete-orphan")


# Table des projets
class Project(db.Model):
    __tablename__ = "projects"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now())

    # Relations
    tasks = db.relationship("Task", backref="project", cascade="all, delete-orphan", lazy=True)
    members = db.relationship("ProjectMember", backref="project", cascade="all, delete-orphan")


# Table des tâches
class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status = db.Column(db.Enum(Status), default=Status.todo, nullable=False)
    priority = db.Column(db.Enum(Priority), default=Priority.medium, nullalbe=False)
    due_date = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.now())

    # Clés étrangères
    project_id = db.Column(db.Integer, db.ForeignKey("projects.id", ondelete="CASCADE"), nullable=False)
    assignee_id = db.Column(db.Integer, db.ForeignKey("users.id"), ondelete="SET NULL", nullalbe=True)