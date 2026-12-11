from fastapi import FastAPI,Request,HTTPException,Form
from sqlmodel import Session,select
from db import engine, Task
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
from fastapi.responses import HTMLResponse


app = FastAPI()
template = Jinja2Templates(directory="templates")

@app.get("/")
def home (request:Request):
    return template.TemplateResponse(request, "index.html")


@app.get("/tasks")
def get_all_tasks(request:Request):
    with Session(engine) as session:
        all_tasks = session.exec(select(Task)).all() 
    return template.TemplateResponse(request,"listpage.html",{"tasks":all_tasks})
       # return {"tasks":all_tasks} 
      

@app.get("/tasks/{id}") #what if i did /id instead of /{id}
def get_one_task(id:int, request:Request):# request carries header info such as browser its coming from and what else url path for what?
 with Session(engine) as session:
     one_task = session.get(Task,id)
     if one_task is None:
         raise HTTPException(status_code=404, detail="No such task exists")
     return template.TemplateResponse(request,"onetask.html",{"task":one_task})

#page to show the form
@app.get("/addtask")
def task_form(request:Request):
    return template.TemplateResponse(request,"addtask.html")

@app.post("/addtask")
def add_a_task ( name:str=Form(), done:bool = Form(False), notes:str|None =Form(None) ):
    task = Task(name=name, notes= notes, done= done)
    with Session (engine) as session :
        session.add(task)
        session.commit()
        session.refresh(task) #is this necessary now
    return RedirectResponse(status_code=303, url="/tasks",)


##for deleting
@app.delete("/tasks/{id}")
def delete_a_task(id:int):
    with Session(engine) as session:
        the_task = session.get(Task,id)
        if the_task is None:
            raise HTTPException(status_code=404, detail="No such task exists")
        session.delete(the_task)
        session.commit()
    return HTMLResponse("")


@app.put("/tasks/{id}")
def update_task_status(id:int,request:Request ):
    with Session(engine) as session:
        the_task = session.get(Task,id)
        if the_task is None:
            raise HTTPException (status_code=404, detail="No such task")
        the_task.done = not the_task.done
        session.add(the_task)
        session.commit()
        session.refresh(the_task)
    return HTMLResponse("done" if the_task.done else "not done")
        
        