"""Parking Fee Calculator - slabs, caps, passes."""
from dataclasses import dataclass
from math import ceil

RATES={"bike":10,"car":30,"suv":40,"ev":30}
MULT={"bike":1.0,"car":1.0,"suv":1.0,"ev":0.7}  # EV discount
DAILY_CAP={"bike":80,"car":250,"suv":320,"ev":200}

def fee(hours, vehicle="car", grace_min=15):
    if hours*60<=grace_min: return 0.0
    full_days=int(hours//24); rem=hours-full_days*24
    hourly=ceil(rem)*RATES[vehicle] if rem>0 else 0
    day_charge=min(hourly,DAILY_CAP[vehicle])
    total=full_days*DAILY_CAP[vehicle]+day_charge
    return round(total*MULT[vehicle],2)

def breakeven_days(pass_price, hours_per_day, vehicle="car"):
    daily=fee(hours_per_day,vehicle)
    return ceil(pass_price/daily) if daily else None

if __name__=="__main__":
    for veh in RATES:
        for h in (0.2,1,3,8,26,72):
            print(f"{veh:5} {h:5}h -> Rs {fee(h,veh)}")
        print()
    print("Monthly pass Rs 3000, 8h/day car break-even days:",breakeven_days(3000,8,"car"))
    print("Office month (22 days x 8h) pay-as-you-go: Rs",22*fee(8,"car"),"vs pass Rs 3000")
