from datetime import datetime, timezone
from fastapi import Depends, HTTPException, Request
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.models.entities import User, UserSession, Device
from app.core.security import token_hash

def current_user(request:Request, db:Session=Depends(get_db)) -> User:
    token=request.cookies.get("gs_session")
    if not token: raise HTTPException(401,"Authentication required")
    session=db.query(UserSession).filter_by(token_hash=token_hash(token)).first()
    if not session: raise HTTPException(401,"Session expired")
    expiry=session.expires_at
    if expiry.tzinfo is None: expiry=expiry.replace(tzinfo=timezone.utc)
    if expiry <= datetime.now(timezone.utc):
        db.delete(session); db.commit(); raise HTTPException(401,"Session expired")
    user=db.get(User,session.user_id)
    if not user or not user.is_active: raise HTTPException(401,"Session expired")
    return user

def require_roles(*roles):
    def check(user:User=Depends(current_user)):
        if user.role not in roles: raise HTTPException(403,"Insufficient permissions")
        return user
    return check

def current_device(request:Request, db:Session=Depends(get_db))->Device:
    auth=request.headers.get("Authorization","")
    if not auth.startswith("Bearer "): raise HTTPException(401,"Device token required")
    device=db.query(Device).filter(Device.token_hash==token_hash(auth[7:]),Device.is_active==True).first()
    if not device: raise HTTPException(401,"Invalid device credential")
    return device
