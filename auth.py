import os
import jwt
from jwt import PyJWKClient
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import database
import models
from dotenv import load_dotenv
import base64

load_dotenv()

SECRET_KEY = os.getenv("SUPABASE_JWT_SECRET")
if SECRET_KEY:
    try:
        # Supabase JWT secrets are base64-encoded
        decoded_key = base64.b64decode(SECRET_KEY)
        if len(decoded_key) == 64:
            SECRET_KEY = decoded_key
            print("Successfully decoded SUPABASE_JWT_SECRET from base64", flush=True)
    except Exception as e:
        print(f"Error decoding SUPABASE_JWT_SECRET: {e}", flush=True)

SUPABASE_URL = os.getenv("SUPABASE_URL")
JWKS_URL = f"{SUPABASE_URL}/auth/v1/.well-known/jwks.json" if SUPABASE_URL else None
jwks_client = PyJWKClient(JWKS_URL) if JWKS_URL else None

ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/login")

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(database.get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        # Debug: check what alg the token uses
        alg = "HS256"
        try:
            header = jwt.get_unverified_header(token)
            print(f"Token header: {header}", flush=True)
            alg = header.get("alg", "HS256")
        except Exception as he:
            print(f"Header decode error: {he}", flush=True)
        
        if alg == "ES256" and jwks_client:
            signing_key = jwks_client.get_signing_key_from_jwt(token)
            payload = jwt.decode(token, signing_key.key, algorithms=["ES256"], audience="authenticated", leeway=120, options={"verify_iat": False})
        else:
            payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"], audience="authenticated", leeway=120, options={"verify_iat": False})
        
        email = payload.get("email")
        if not email:
            email = payload.get("user_metadata", {}).get("email")
        
        if not email:
            raise credentials_exception
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Token expired")
    except jwt.PyJWTError as e:
        print(f"JWT Error: {e}")
        raise credentials_exception
        
    user = db.query(models.BusinessOwner).filter(models.BusinessOwner.email == email).first()
    
    # Auto-sync user from Supabase Auth to our public.business_owners table
    if user is None:
        user_metadata = payload.get("user_metadata", {})
        username = user_metadata.get("username", email.split("@")[0])
        
        user = models.BusinessOwner(
            email=email,
            username=username,
            hashed_password="SUPABASE_AUTH_USER" 
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        
    return user
