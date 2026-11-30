from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.db.session import Base,engine,SessionLocal
from app.models.entities import User
from app.core.security import hash_password
from app.api.routes import router
app=FastAPI(title='GRAMSURAKSHA 2.0 API',version='0.1.0',description='Prototype village monitoring and community safety API')
app.add_middleware(CORSMiddleware,allow_origins=settings.origins,allow_credentials=True,allow_methods=['GET','POST','PATCH','DELETE'],allow_headers=['Content-Type','Authorization'])
app.include_router(router)
@app.on_event('startup')
def startup():
    Base.metadata.create_all(bind=engine)
    if settings.bootstrap_admin_email and settings.bootstrap_admin_password:
        with SessionLocal() as db:
            if not db.query(User).filter_by(email=settings.bootstrap_admin_email.lower()).first():
                db.add(User(email=settings.bootstrap_admin_email.lower(),password_hash=hash_password(settings.bootstrap_admin_password),role='super_admin')); db.commit()
@app.get('/health')
def health(): return {'status':'ok','environment':settings.app_env,'service':'api'}
