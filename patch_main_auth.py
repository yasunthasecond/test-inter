import re

def update_main():
    with open("main.py", "r", encoding="utf-8") as f:
        content = f.read()

    # 1. Add new imports
    if "import auth" not in content:
        content = content.replace("import models\n", "import models\nimport auth\nfrom fastapi.security import OAuth2PasswordRequestForm\n")

    # 2. Add Register Model
    models_code = """
class UserCreate(BaseModel):
    company_name: str
    email: str
    password: str

class AgentConfig(BaseModel):
"""
    content = content.replace("class AgentConfig(BaseModel):", models_code, 1)

    # 3. Add Register & Login Endpoints
    auth_endpoints = """
@app.post("/api/register")
def register_user(user: UserCreate, db: Session = Depends(database.get_db)):
    db_user = db.query(models.BusinessOwner).filter(models.BusinessOwner.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = auth.get_password_hash(user.password)
    new_user = models.BusinessOwner(
        company_name=user.company_name,
        email=user.email,
        hashed_password=hashed_password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    access_token = auth.create_access_token(data={"sub": new_user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(database.get_db)):
    user = db.query(models.BusinessOwner).filter(models.BusinessOwner.email == form_data.username).first()
    if not user or not auth.verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=401,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = auth.create_access_token(data={"sub": user.email})
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/configure")
"""
    content = content.replace("@app.post(\"/api/configure\")", auth_endpoints, 1)

    # 4. Protect existing endpoints
    content = content.replace(
        "def save_agent_config(config: AgentConfig, db: Session = Depends(database.get_db)):",
        "def save_agent_config(config: AgentConfig, current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):"
    )
    content = content.replace(
        "owner_id=1,",
        "owner_id=current_user.id,"
    )
    content = content.replace(
        "def get_all_agents(db: Session = Depends(database.get_db)):",
        "def get_all_agents(current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):"
    )
    content = content.replace(
        "filter(models.AIEmployee.owner_id == 1)",
        "filter(models.AIEmployee.owner_id == current_user.id)"
    )

    # 5. Add routes for the new UI pages
    html_routes = """
@app.get("/login")
def serve_login():
    return FileResponse("static/login.html")

@app.get("/register")
def serve_register():
    return FileResponse("static/register.html")

@app.get("/dashboard")
"""
    content = content.replace("@app.get(\"/dashboard\")", html_routes, 1)

    with open("main.py", "w", encoding="utf-8") as f:
        f.write(content)

update_main()
print("main.py patched with authentication logic.")
