"""Annual equivalent model. Money is in one consistent currency."""
from decimal import Decimal as D
from itertools import product
import csv

def model(count, baseline, proposed, hours, overhead, powered, tariff, service, fixed, years, premium):
    n,b,p,h,w,t,r,f,g,y,c=map(lambda x:D(str(x)),(count,baseline,proposed,hours,overhead,powered,tariff,service,fixed,years,premium))
    if n<1 or n!=int(n) or min(b,p,h,w,r,f,g,c)<0 or not h<=t<=24 or y<1 or y!=int(y):
        raise ValueError('Invalid schedule, counts or costs')
    energy=((b-p)*h-w*t)*365*n/1000
    net=energy*r-n*f-g
    return energy,net,net*y/n,net*y-n*c

if __name__=='__main__':
    assert model(100,80,60,6,2,24,.15,3,120,5,20)==(2628,D('-25.80'),D('-1.29'),-2129)
    assert model(100,100,60,6,2,24,.15,3,120,5,20)[3]==1156
    with open('cases.csv','w',newline='') as f:
        out=csv.writer(f)
        out.writerow('lights baseline_W proposed_W hours node_W powered_h tariff fee_per_light fixed_annual years premium_per_light saved_kWh_yr net_annual signed_ceiling_each horizon_balance'.split())
        for n,b,h,w,r in product([50,100,200,500],[80,100],[4,6,8],[0,1,2],[.10,.15,.25]):
            row=(n,b,60,h,w,24,r,3,120,5,20)
            out.writerow([*row,*model(*row)])
