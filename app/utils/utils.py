from sqlalchemy.ext.declarative import DeclarativeMeta
from functools import wraps
from flask import abort
from sqlalchemy import select
import json

from app.database import session

class AlchemyEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj.__class__, DeclarativeMeta):
            # Convert SQLAlchemy model to dictionary
            fields = {}
            for field in [x for x in dir(obj) if not x.startswith('_') and x != 'metadata']:
                data = obj.__getattribute__(field)
                try:
                    json.dumps(data)
                    fields[field] = data
                except TypeError:
                    fields[field] = None
            return fields
        return json.JSONEncoder.default(self, obj)
    


def bind_model(model, param="id"):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            model_id = kwargs.get(param)
            instance = session.get(model, model_id)
            if not instance:
                abort(404, description=f"{model.__name__} not found")
            kwargs[model.__name__.lower()] = instance
            return fn(*args, **kwargs)
        return wrapper
    return decorator
