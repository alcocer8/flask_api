from marshmallow import Schema, fields
from marshmallow_sqlalchemy import SQLAlchemyAutoSchema, auto_field

from app.models import User


class UserRequestSchema(Schema):
    name = fields.String(required=True)
    email = fields.String(required=True)


class UserResponseSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = User
        load_instance = True

    id = fields.Integer()
    name = fields.String()
    email = fields.String()