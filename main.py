from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv
import database
import models
import auth
import os

load_dotenv()

# Initialize Alibaba DeepSeek OpenAI-compatible Client
ai_client = OpenAI(
    api_key=os.getenv("ALIBABA_API_KEY", ""),
    base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1"
)

# Create DB tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="AetherCompute AI Employee SaaS")

# Add CORS so the chat widget can be embedded anywhere
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure static directory exists
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")


from fastapi.responses import RedirectResponse

@app.get("/")
def serve_root():
    return RedirectResponse(url="/dashboard")


@app.get("/templates")
def serve_templates():
    return FileResponse("static/templates.html")

@app.get("/integrations")
def serve_integrations():
    return FileResponse("static/integrations.html")

@app.get("/settings")
def serve_settings():
    return FileResponse("static/settings.html")

@app.get("/agents")
def serve_agents():
    return FileResponse("static/agents.html")



@app.get("/login")
def serve_login():
    return FileResponse("static/login.html")

@app.get("/register")
def serve_register():
    return FileResponse("static/register.html")

@app.get("/onboarding")
def serve_onboarding():
    return FileResponse("static/onboarding.html")

@app.get("/dashboard")

def serve_dashboard():
    return FileResponse("static/dashboard.html")

@app.get("/configure")
def serve_configure():
    return FileResponse("static/configure.html")

# --- API Models ---


    message: str

# --- Endpoints ---


class OnboardingData(BaseModel):
    org_name: str
    org_type: str
    employee_size: str
    country: str
    address: str
    phone_number: str
    referral_source: str

class AgentConfig(BaseModel):
    name: str
    role: str
    system_prompt: str
    knowledge_base: str

class ChatRequest(BaseModel):
    customer_id: str
    message: str

class PreviewChatRequest(BaseModel):
    message: str
    agent_name: str
    agent_role: str
    system_prompt: str
    knowledge_base: str
    tone_of_voice: str = "professional"

# --- Endpoints ---

@app.get("/api/config")
def get_config():
    return {
        "SUPABASE_URL": os.getenv("SUPABASE_URL"),
        "SUPABASE_ANON_KEY": os.getenv("SUPABASE_ANON_KEY"),
        "ALIBABA_API_KEY": os.getenv("ALIBABA_API_KEY")
    }

@app.get("/api/check-username")
def check_username(username: str, db: Session = Depends(database.get_db)):
    user = db.query(models.BusinessOwner).filter(models.BusinessOwner.username == username).first()
    return {"available": user is None}

@app.get("/api/user/profile")
def get_user_profile(current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    org = db.query(models.Organization).filter(models.Organization.owner_id == current_user.id).first()
    
    first_name = current_user.first_name or ""
    last_name = current_user.last_name or ""
    full_name = f"{first_name} {last_name}".strip()
    if not full_name:
        full_name = current_user.username or "User"

    job_title = "Admin"
    company_name = current_user.company_name or (org.org_name if org else "")

    return {
        "email": current_user.email,
        "username": current_user.username,
        "full_name": full_name,
        "company_name": company_name,
        "job_title": job_title,
        "plan_type": current_user.plan_type
    }

@app.post("/api/onboarding")
def save_onboarding(data: OnboardingData, current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    existing_org = db.query(models.Organization).filter(models.Organization.owner_id == current_user.id).first()
    if existing_org:
        raise HTTPException(status_code=400, detail="Organization already exists for this user")
        
    org = models.Organization(
        owner_id=current_user.id,
        org_name=data.org_name,
        org_type=data.org_type,
        employee_size=data.employee_size,
        country=data.country,
        address=data.address,
        phone_number=data.phone_number,
        referral_source=data.referral_source
    )
    db.add(org)
    
    # Update legacy company_name field for compatibility
    current_user.company_name = data.org_name
    
    db.commit()
    return {"status": "success"}

@app.post("/api/configure")
def save_agent_config(config: AgentConfig, current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    try:
        # Re-fetch the user in THIS session to avoid cross-session FK issues
        user = db.query(models.BusinessOwner).filter(models.BusinessOwner.email == current_user.email).first()
        if not user:
            # User was auto-created in auth but might be in a different session - create here too
            user = models.BusinessOwner(
                email=current_user.email,
                username=current_user.username,
                hashed_password="SUPABASE_AUTH_USER"
            )
            db.add(user)
            db.commit()
            db.refresh(user)
        
        agent = models.AIEmployee(
            owner_id=user.id,
            name=config.name,
            role=config.role,
            system_prompt=config.system_prompt,
            knowledge_base=config.knowledge_base
        )
        db.add(agent)
        db.commit()
        db.refresh(agent)
        return {"status": "success", "agent_id": agent.id}
    except Exception as e:
        db.rollback()
        print(f"Configure error: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/stats")
def get_dashboard_stats(current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    agents = db.query(models.AIEmployee).filter(models.AIEmployee.owner_id == current_user.id).all()
    agent_ids = [a.id for a in agents]
    
    total_conversations = 0
    if agent_ids:
        total_conversations = db.query(models.InteractionLog).filter(models.InteractionLog.agent_id.in_(agent_ids)).count()
        
    return {
        "total_conversations": total_conversations,
        "leads_captured": 0,
        "estimated_bill": 0.0
    }

@app.get("/api/agents")
def get_all_agents(current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    agents = db.query(models.AIEmployee).filter(models.AIEmployee.owner_id == current_user.id).all()
    return {
        "agents": [
            {
                "id": a.id,
                "name": a.name,
                "role": a.role,
                "is_active": a.is_active if hasattr(a, "is_active") else True,
                "conversations_count": db.query(models.InteractionLog).filter(models.InteractionLog.agent_id == a.id).count()
            } for a in agents
        ]
    }

@app.get("/api/agents/{agent_id}")
def get_agent_details(agent_id: int, current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    agent = db.query(models.AIEmployee).filter(models.AIEmployee.id == agent_id, models.AIEmployee.owner_id == current_user.id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    return {
        "id": agent.id,
        "name": agent.name,
        "role": agent.role,
        "system_prompt": agent.system_prompt,
        "knowledge_base": agent.knowledge_base,
        "is_active": agent.is_active
    }

@app.put("/api/agents/{agent_id}")
def update_agent_config(agent_id: int, config: AgentConfig, current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    agent = db.query(models.AIEmployee).filter(models.AIEmployee.id == agent_id, models.AIEmployee.owner_id == current_user.id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    try:
        agent.name = config.name
        agent.role = config.role
        agent.system_prompt = config.system_prompt
        agent.knowledge_base = config.knowledge_base
        db.commit()
        return {"status": "success"}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/agents/{agent_id}/toggle")
def toggle_agent_status(agent_id: int, current_user: models.BusinessOwner = Depends(auth.get_current_user), db: Session = Depends(database.get_db)):
    agent = db.query(models.AIEmployee).filter(models.AIEmployee.id == agent_id, models.AIEmployee.owner_id == current_user.id).first()
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")
    try:
        agent.is_active = not agent.is_active
        db.commit()
        return {"status": "success", "is_active": agent.is_active}
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/chat/preview")
def chat_preview(req: PreviewChatRequest):
    full_system_prompt = f"Your Name: {req.agent_name}\nYour Role: {req.agent_role}\nYour Instructions: {req.system_prompt}\nTone of Voice: {req.tone_of_voice}\n\nKNOWLEDGE BASE:\n{req.knowledge_base}"
    
    try:
        response = ai_client.chat.completions.create(
            model="deepseek-v4-pro",
            messages=[
                {"role": "system", "content": full_system_prompt},
                {"role": "user", "content": req.message}
            ]
        )
        ai_response = response.choices[0].message.content
    except Exception as e:
        ai_response = f"Failed to connect to AI API. Error: {str(e)}"
        
    return {
        "agent": req.agent_name,
        "reply": ai_response,
        "status": "success"
    }

@app.post("/api/chat/{agent_id}")
def chat_with_agent(agent_id: int, chat_req: ChatRequest, db: Session = Depends(database.get_db)):
    agent = db.query(models.AIEmployee).filter(models.AIEmployee.id == agent_id).first()
    
    if agent and not agent.is_active:
        return {
            "agent": agent.name,
            "reply": "This assistant is currently offline.",
            "status": "success"
        }
        
    agent_name = agent.name if agent else "Sarah"
    agent_role = agent.role if agent else "Customer Support"
    kb = agent.knowledge_base if agent else "Default KB"
    sys_prompt = agent.system_prompt if agent else "You are a helpful assistant."
    
    full_system_prompt = f"Your Name: {agent_name}\\nYour Role: {agent_role}\\nYour Instructions: {sys_prompt}\\n\\nKNOWLEDGE BASE (Use this to answer questions):\\n{kb}"
    
    try:
        response = ai_client.chat.completions.create(
            model="deepseek-v4-pro",
            messages=[
                {"role": "system", "content": full_system_prompt},
                {"role": "user", "content": chat_req.message}
            ]
        )
        ai_response = response.choices[0].message.content
    except Exception as e:
        ai_response = f"Sorry, I am having trouble connecting to my AI brain. Did you paste the Alibaba API key in the .env file? (Error: {str(e)})"

    # Log interaction
    log_entry = models.InteractionLog(
        agent_id=agent_id if agent else 1,
        customer_id=chat_req.customer_id,
        message_in=chat_req.message,
        message_out=ai_response
    )
    db.add(log_entry)
    db.commit()

    return {
        "agent": agent_name,
        "reply": ai_response,
        "status": "success"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
