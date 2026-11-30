import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from lib import doc
import importlib
BR='CommScope (TE Connectivity, раніше Tyco Electronics), AMP NETCONNECT, AMP Hi-D, MPOptimate, AMP Sigma-Link, MRJ21, AMPTRAC, Lightrax, XG і Secure є торговельними марками відповідних власників. Cisco і Catalyst є торговельними марками Cisco Systems, Inc.'
parts=[p for p in ('part1','part2','part3','part4','part5') if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)),p+'.py'))]
body=''.join(importlib.import_module(p).body for p in parts)
doc('net/AMP-NETCONNECT-FOR-DATACENTERS.html','Модульні кабельні системи AMP NETCONNECT для ЦОД','AMP NETCONNECT · Кабельні системи для ЦОД','CommScope (TE Connectivity) · AMP NETCONNECT · Центри обробки даних','Модульні кабельні системи AMP NETCONNECT','для центрів обробки даних',body,BR)
