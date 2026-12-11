from sqlmodel import SQLModel, Field, create_engine

class Task (SQLModel, table = True):
    id :int |None =Field(default = None, primary_key =True)
    name: str
    done:bool = False
    notes: str|None=None
    

engine = create_engine("sqlite:///task.db",echo=True)
SQLModel.metadata.create_all(engine)