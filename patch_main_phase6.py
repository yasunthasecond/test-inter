import os

with open('main.py', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update routes
routes_patch = """
from fastapi.responses import RedirectResponse

@app.get("/")
def serve_root():
    return RedirectResponse(url="/dashboard")

@app.get("/agents")
def serve_agents():
    return FileResponse("static/agents.html")
"""

content = content.replace("""@app.get("/")
def serve_ui():
    return FileResponse("static/index.html")""", routes_patch)

# 2. Add /api/stats endpoint
stats_endpoint = """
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

@app.get("/api/agents")"""

content = content.replace('@app.get("/api/agents")', stats_endpoint)

with open('main.py', 'w', encoding='utf-8') as f:
    f.write(content)

# 3. Rename index.html to agents.html
if os.path.exists('static/index.html'):
    os.rename('static/index.html', 'static/agents.html')
    print("Renamed index.html to agents.html")

print("main.py patched successfully.")
