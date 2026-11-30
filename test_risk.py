from datetime import datetime,timezone,timedelta
from app.services.risk import assess_water_level
def test_thresholds():
    now=datetime.now(timezone.utc)
    assert assess_water_level(50,100,150,200,now,180)['level']=='normal'
    assert assess_water_level(110,100,150,200,now,180)['level']=='watch'
    assert assess_water_level(160,100,150,200,now,180)['level']=='warning'
    assert assess_water_level(210,100,150,200,now,180)['level']=='critical'
def test_stale_is_unknown():
    old=datetime.now(timezone.utc)-timedelta(hours=1)
    assert assess_water_level(210,100,150,200,old,180)['level']=='unknown'
