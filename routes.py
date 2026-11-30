from datetime import datetime, timezone, timedelta
from fastapi import APIRouter, Depends, HTTPException, Response, Request
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.db.session import get_db
from app.models.entities import User, Village, Station, Device, Reading, Alert, UserSession
from app.schemas.contracts import RegisterIn, LoginIn, UserOut, DeviceCreate, DeviceCreated, ReadingIn
from app.core.security import hash_password, verify_password, new_token, token_hash
from app.core.dependencies import current_user, current_device, require_roles
from app.services.risk import assess_water_level
from app.core.config import settings
router=APIRouter(prefix="/api")
@router.post('/auth/register',response_model=UserOut, status_code=201)
def register(payload:RegisterIn, db:Session=Depends(get_db)):
    if db.query(User).filter(User.email==payload.email.lower()).first(): raise HTTPException(409,"Email already registered")
    if payload.village_id and not db.get(Village,payload.village_id): raise HTTPException(400,"Unknown village")
    user=User(email=payload.email.lower(),password_hash=hash_password(payload.password),role='citizen',village_id=payload.village_id)
    db.add(user); db.commit(); db.refresh(user); return user
@router.post('/auth/login',response_model=UserOut)
def login(payload:LoginIn,response:Response,request:Request,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.email==payload.email.lower()).first()
    if not user or not verify_password(payload.password,user.password_hash) or not user.is_active: raise HTTPException(401,"Invalid email or password")
    token=new_token(); db.add(UserSession(token_hash=token_hash(token),user_id=user.id,expires_at=datetime.now(timezone.utc)+timedelta(hours=settings.session_ttl_hours))); db.commit()
    response.set_cookie('gs_session',token,httponly=True,secure=settings.app_env!='development',samesite='lax',max_age=settings.session_ttl_hours*3600,path='/')
    return user
@router.post('/auth/logout')
def logout(request:Request,response:Response,db:Session=Depends(get_db)):
    token=request.cookies.get('gs_session')
    if token:
        record=db.query(UserSession).filter_by(token_hash=token_hash(token)).first()
        if record: db.delete(record); db.commit()
    response.delete_cookie('gs_session',path='/'); return {'ok':True}
@router.get('/auth/me',response_model=UserOut)
def me(user:User=Depends(current_user)): return user
@router.get('/public/summary')
def summary(db:Session=Depends(get_db)):
    return {'villages':db.query(Village).count(),'stations':db.query(Station).filter_by(is_active=True).count(),'active_alerts':db.query(Alert).filter(Alert.status.notin_(['resolved','dismissed'])).count(),'notice':'Prototype data only. Statuses are not official emergency warnings.'}
@router.get('/villages')
def villages(db:Session=Depends(get_db),user:User=Depends(current_user)):
    q=db.query(Village)
    if user.role!='super_admin':
        if user.village_id is None: return []
        q=q.filter(Village.id==user.village_id)
    return [{'id':v.id,'name':v.name,'district':v.district} for v in q.order_by(Village.name).all()]
@router.get('/stations')
def stations(db:Session=Depends(get_db),user:User=Depends(current_user)):
    q=db.query(Station)
    if user.role!='super_admin':
        if user.village_id is None: return []
        q=q.filter(Station.village_id==user.village_id)
    return [{'id':s.id,'name':s.name,'village_id':s.village_id,'thresholds_cm':{'watch':s.water_watch_cm,'warning':s.water_warning_cm,'critical':s.water_critical_cm},'reference_note':s.reference_note} for s in q.all()]
@router.post('/admin/villages',dependencies=[Depends(require_roles('super_admin'))],status_code=201)
def create_village(payload:dict,db:Session=Depends(get_db)):
    name=str(payload.get('name','')).strip()
    if not name: raise HTTPException(400,'Village name required')
    v=Village(name=name,district=str(payload.get('district',''))); db.add(v); db.commit(); db.refresh(v); return {'id':v.id,'name':v.name}
@router.post('/admin/stations',dependencies=[Depends(require_roles('super_admin','village_admin'))],status_code=201)
def create_station(payload:dict,db:Session=Depends(get_db),user:User=Depends(current_user)):
    village_id=int(payload.get('village_id',0))
    if user.role!='super_admin' and user.village_id!=village_id: raise HTTPException(403,'Village access denied')
    if not db.get(Village,village_id): raise HTTPException(400,'Unknown village')
    s=Station(name=str(payload.get('name','Monitoring station')),village_id=village_id,water_watch_cm=float(payload.get('watch_cm',100)),water_warning_cm=float(payload.get('warning_cm',150)),water_critical_cm=float(payload.get('critical_cm',200)),reference_note=str(payload.get('reference_note','Set locally after calibration'))); db.add(s); db.commit(); db.refresh(s); return {'id':s.id,'name':s.name}
@router.post('/admin/devices',response_model=DeviceCreated,dependencies=[Depends(require_roles('super_admin'))],status_code=201)
def create_device(payload:DeviceCreate,db:Session=Depends(get_db)):
    if not db.get(Station,payload.station_id): raise HTTPException(400,'Unknown station')
    if db.query(Device).filter_by(device_uid=payload.device_uid).first(): raise HTTPException(409,'Device ID already exists')
    token=new_token(); d=Device(device_uid=payload.device_uid,station_id=payload.station_id,token_hash=token_hash(token),firmware_version=payload.firmware_version); db.add(d); db.commit(); return {'device_uid':d.device_uid,'token':token}
@router.post('/device/readings',status_code=201)
def ingest(payload:ReadingIn,device:Device=Depends(current_device),db:Session=Depends(get_db)):
    if not payload.device_time.tzinfo: raise HTTPException(422,'device_time must include timezone')
    if not (-100000 <= payload.value <= 100000): raise HTTPException(422,'Measurement outside accepted numeric bounds')
    r=Reading(device_id=device.id,station_id=device.station_id,reading_uid=payload.reading_uid,measurement=payload.measurement,value=payload.value,unit=payload.unit,device_time=payload.device_time,valid=payload.valid,quality_note=payload.quality_note[:300],rssi=payload.rssi)
    db.add(r); device.last_seen=datetime.now(timezone.utc); device.firmware_version=payload.firmware_version[:60]
    try: db.commit()
    except IntegrityError: db.rollback(); raise HTTPException(409,'Duplicate reading_uid for this device')
    if payload.measurement=='water_level' and payload.valid and payload.unit=='cm':
        s=db.get(Station,device.station_id); risk=assess_water_level(payload.value,s.water_watch_cm,s.water_warning_cm,s.water_critical_cm,r.received_at,settings.device_stale_seconds)
        if risk['level'] in ('watch','warning','critical'):
            db.add(Alert(village_id=s.village_id,station_id=s.id,category='water_level',severity=risk['level'],description=risk['explanation'],status='pending_review')); db.commit()
    return {'accepted':True,'reading_id':r.id,'received_at':r.received_at.isoformat()}
@router.get('/readings/latest')
def latest(db:Session=Depends(get_db),user:User=Depends(current_user)):
    q=db.query(Reading,Station).join(Station,Reading.station_id==Station.id).order_by(Reading.received_at.desc())
    if user.role!='super_admin':
        if user.village_id is None: return []
        q=q.filter(Station.village_id==user.village_id)
    return [{'id':r.id,'station_id':s.id,'station':s.name,'measurement':r.measurement,'value':r.value,'unit':r.unit,'valid':r.valid,'received_at':r.received_at.isoformat(),'quality_note':r.quality_note} for r,s in q.limit(100).all()]
@router.get('/alerts')
def alerts(db:Session=Depends(get_db),user:User=Depends(current_user)):
    q=db.query(Alert).order_by(Alert.created_at.desc())
    if user.role!='super_admin':
        if user.village_id is None: return []
        q=q.filter(Alert.village_id==user.village_id)
    return [{'id':a.id,'village_id':a.village_id,'station_id':a.station_id,'category':a.category,'severity':a.severity,'description':a.description,'status':a.status,'created_at':a.created_at.isoformat()} for a in q.limit(100).all()]
@router.patch('/alerts/{alert_id}')
def update_alert(alert_id:int,payload:dict,db:Session=Depends(get_db),user:User=Depends(require_roles('field_operator','village_admin','super_admin'))):
    a=db.get(Alert,alert_id)
    if not a: raise HTTPException(404,'Alert not found')
    if user.role!='super_admin' and user.village_id!=a.village_id: raise HTTPException(403,'Village access denied')
    status=str(payload.get('status',''))
    if status not in {'acknowledged','under_investigation','confirmed','resolved','dismissed'}: raise HTTPException(400,'Invalid status')
    a.status=status; db.commit(); return {'id':a.id,'status':a.status}
