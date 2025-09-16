from fastapi import APIRouter, Form, HTTPException
import jwt, datetime

router = APIRouter()
SECRET = "changeme"  # replace with env var in production

@router.post("/token")
def token(username: str = Form(...), password: str = Form(...)):
    if not username or not password:
        raise HTTPException(status_code=400, detail="missing credentials")
    payload = {"sub": username, "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)}
    token = jwt.encode(payload, SECRET, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}
