#uno-conquer.py
#this is licensed under the UNO REVERSE PUBLIC LICENSE (see LICENSE) which means
#technically ur terminal is now licensed under it too. not my problem lol
import random,sys

DATA={"usa":["US",500,50],"canada":["CA",300,20],"mexico":["MX",250,15],"china":["CN",600,80],
"russia":["RU",550,70],"france":["FR",280,25],"germany":["DE",300,30],"japan":["JP",320,35],
"brazil":["BR",270,20],"india":["IN",290,25],"uk":["UK",310,28],"australia":["AU",260,18]}

class country:
	def __init__(s,nm,sh,army,money):
		s.nm=nm
		s.sh=sh
		s.army=army
		s.money=money
		s.allies=[]
		s.dead=False
	def attack(s,other):
		myp=s.army*random.uniform(0.7,1.3)
		op=other.army*random.uniform(0.7,1.3)
		print(s.nm+" attacks "+other.nm+"!!")
		print("my power "+str(int(myp)))
		print("their power "+str(int(op)))
		if myp>op:
			print(s.nm+" WINS. takes everything")
			s.money=s.money+other.money
			s.army=s.army+int(other.army/2)
			other.dead=True
			return True
		else:
			print(s.nm+" loses lol")
			s.army=int(s.army*0.8)
			return False
	def build(s,n):
		cost=n*2
		if cost>s.money:
			print("cant afford it")
			return
		s.money=s.money-cost
		s.army=s.army+n
	def merge(s,other):
		newname=s.nm+"-"+other.nm
		c=country(newname,s.sh+other.sh,s.army+other.army,s.money+other.money)
		return c

countries={}
for k in DATA:
	v=DATA[k]
	countries[k]=country(k,v[0],v[1],v[2])

def getc(n):
	if n in countries:
		return countries[n]
	for k in countries:
		if countries[k].sh.lower()==n.lower():
			return countries[k]
	return None

def showall():
	for k in countries:
		c=countries[k]
		if c.dead==False:
			print(c.nm+" ("+c.sh+") army="+str(c.army)+" money="+str(c.money))

print("=======================")
print(" UNO-CONQUER")
print(" (old jank version, missing like 15 features from the real game)")
print("=======================")
showall()

pname=input("pick your country: ")
player=getc(pname)
while player==None:
	pname=input("thats not real, try again: ")
	player=getc(pname)

turn=1
running=True
maxturns=30

while running==True:
	print("")
	print("--turn "+str(turn)+"/"+str(maxturns)+"--")
	if player.dead==True:
		print("u got conquered lol game over")
		running=False
		break
	print(player.nm+" army:"+str(player.army)+" money:"+str(player.money))

	#income, everyone gets some money every turn, no upkeep no nothing
	for k in countries:
		c=countries[k]
		if c.dead==False:
			c.money=c.money+int(c.money*0.1)+5

	act=input("attack/build/ally/merge/status/exit: ").strip().lower()

	if act=="exit":
		running=False
		break
	elif act=="status":
		showall()
	elif act=="build":
		amt=input("how much (2 money each): ")
		try:
			amt=int(amt)
		except:
			amt=0
		player.build(amt)
	elif act=="attack":
		showall()
		t=input("attack who: ")
		targ=getc(t)
		if targ==None or targ==player or targ.dead==True:
			print("bad target, wasted turn")
		else:
			won=player.attack(targ)
			if won==True and targ.nm in countries:
				del countries[targ.nm]
	elif act=="ally":
		t=input("ally with who: ")
		targ=getc(t)
		if targ==None or targ==player:
			print("bad target")
		else:
			#no actual accept/reject logic, they just always say yes, no AI decision at all
			player.allies.append(targ.nm)
			targ.allies.append(player.nm)
			print("ok now allies i guess, this doesnt actually do anything yet")
	elif act=="merge":
		if len(player.allies)==0:
			print("no allies to merge with")
		else:
			t=input("merge with which ally ("+",".join(player.allies)+"): ")
			targ=getc(t)
			if targ==None or targ.nm not in player.allies:
				print("bad ally name")
			else:
				newc=player.merge(targ)
				del countries[player.nm]
				del countries[targ.nm]
				countries[newc.nm]=newc
				player=newc
	else:
		print("dont know that command, u lose the turn i guess")

	#ai just does random stuff, no strategy, no thinking, nothing
	for k in list(countries.keys()):
		if k not in countries:
			continue
		c=countries[k]
		if c is player or c.dead==True or c.nm not in countries:
			continue
		r=random.random()
		if r<0.4:
			targs=[x for x in countries.values() if x is not c and x.dead==False and x.nm not in c.allies]
			if len(targs)>0:
				t2=random.choice(targs)
				w=c.attack(t2)
				if w==True and t2.nm in countries:
					del countries[t2.nm]
		elif r<0.7 and c.money>10:
			c.build(int(c.money/4))
		#else do nothing, ai is lazy

	turn=turn+1
	if turn>maxturns:
		running=False

print("")
print("GAME OVER")
if player.dead==False:
	print("u survived with army="+str(player.army)+" money="+str(player.money))
else:
	print("u lost, better luck next time i guess")
print("this has been uno-conquer, the bad old version. go play the real one instead")
