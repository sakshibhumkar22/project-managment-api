from fastapi import FastAPI
from src.router import (
    auth,
    user,
    organization,
    org_member,
    workspace,
    project,
    project_member,
    board,
    board_column,
    sprint,
    labels,
    issue,
    issue_link,
    comment
)

# import uvicorn


app = FastAPI()

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(organization.router)
app.include_router(org_member.router)
app.include_router(workspace.router)
app.include_router(project.router)
app.include_router(project_member.router)
app.include_router(board.router)
app.include_router(board_column.router)
app.include_router(sprint.router)
app.include_router(labels.router)
app.include_router(issue.router)
app.include_router(issue_link.router)
app.include_router(comment.router)

@app.get("/")
def health():
    return {"message": "Your API Is Running Fine"}


# if __name__=="__main__":
#     uvicorn.run("main:app" , reload=True, port=8000)
