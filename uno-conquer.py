#uno-conquer.py
#this is licensed under the UNO REVERSE PUBLIC LICENSE (see LICENSE) which means
#technically ur terminal is now licensed under it too. not my problem lol
#v2: added more features. did not add more quality. this is intentional (mostly)
import random,sys

DATA={"usa":["US",500,50],"canada":["CA",300,20],"mexico":["MX",250,15],"china":["CN",600,80],
"russia":["RU",550,70],"france":["FR",280,25],"germany":["DE",300,30],"japan":["JP",320,35],
"brazil":["BR",270,20],"india":["IN",290,25],"uk":["UK",310,28],"australia":["AU",260,18],
"sealand":["SL",3,1],"antarctica":["AQ",40,0]}
#sealand is a real place look it up. antarctica is just penguins

#stuff that happens to random countries. goose is the main villain of this game
EVENTS=[["a goose stole ",10," money from "],["a hurricane ate ",30," money from "],
["someone found ",25," money in the couch in "],["oil was discovered (it was soup) in ",-5," money, "],
["the army of ",0," went on strike in "]]

class country:
	def __init__(s,nm,sh,army,money):
		s.nm=nm
		s.sh=sh
		s.army=army
		s.money=money
		s.allies=[]
		s.dead=False
		s.uno=1 #everyone gets ONE uno reverse card. use it wisely (u wont)
		s.nukes=0
	def attack(s,other):
		myp=s.army*random.uniform(0.7,1.3)
		op=other.army*random.uniform(0.7,1.3)
		print(s.nm+" attacks "+other.nm+"!!")
		print("my power "+str(int(myp)))
		print("their power "+str(int(op)))
		won=myp>op
		#the loser can play an uno reverse card to flip the whole battle
		if won==True and other.uno>0:
			if other.ai==True:
				play=random.random()<0.5
			else:
				play=ask("ur losing. play ur uno reverse card? ("+str(other.uno)+" left) y/n: ").strip().lower()=="y"
			if play==True:
				other.uno=other.uno-1
				print(other.nm+" PLAYS AN UNO REVERSE CARD. battle result is now reversed. no u")
				won=False
		elif won==False and s.uno>0 and s.ai==False:
			yn=ask("u lost. play ur uno reverse card? ("+str(s.uno)+" left) y/n: ")
			if yn.strip().lower()=="y":
				s.uno=s.uno-1
				print("UNO REVERSE. "+other.nm+" is now the loser. this is how wars work")
				won=True
		if won==True:
			print(s.nm+" WINS. takes everything")
			s.money=s.money+other.money
			s.army=s.army+int(other.army/2)
			s.uno=s.uno+other.uno #u also get their uno cards
			s.nukes=s.nukes+other.nukes
			other.dead=True
			return True
		else:
			print(s.nm+" loses lol")
			s.army=int(s.army*0.8)
			return False
	def build(s,n):
		if n<0:
			print("u cant build negative soldiers. nice try")
			return
		cost=n*2
		if cost>s.money:
			print("cant afford it")
			return
		s.money=s.money-cost
		s.army=s.army+n
	def merge(s,other):
		newname=s.nm+"-"+other.nm
		c=country(newname,s.sh+other.sh,s.army+other.army,s.money+other.money)
		c.uno=s.uno+other.uno
		c.nukes=s.nukes+other.nukes
		c.ai=s.ai
		return c

countries={}
for k in DATA:
	v=DATA[k]
	countries[k]=country(k,v[0],v[1],v[2])
	countries[k].ai=True

def getc(n):
	n=n.strip().lower()
	if n in countries:
		return countries[n]
	for k in countries:
		if countries[k].sh.lower()==n:
			return countries[k]
	return None

def kill(c):
	#removes a country. also removes it from everyones ally list because v2 is professional now
	c.dead=True
	if c.nm in countries:
		del countries[c.nm]
	for k in countries:
		if c.nm in countries[k].allies:
			countries[k].allies.remove(c.nm)

def showall():
	for k in countries:
		c=countries[k]
		if c.dead==False:
			print(c.nm+" ("+c.sh+") army="+str(c.army)+" money="+str(c.money)+" uno="+str(c.uno)+" nukes="+str(c.nukes))

def ask(q):
	#input but if u press ctrl+d it doesnt explode. this is the only good code in the file
	try:
		return input(q)
	except (EOFError,KeyboardInterrupt):
		print("\nok bye")
		sys.exit(0)

print("=======================")
print(" UNO-CONQUER v2")
print(" (old jank version, still missing like 15 features from the real game)")
print(" (now with uno reverse cards, nukes, a goose, and betrayal)")
print("=======================")

diff=ask("difficulty? easy/hard: ")
print("ok "+diff.strip()+" mode selected (this doesnt do anything)")

showall()

pname=ask("pick your country: ")
player=getc(pname)
while player==None:
	pname=ask("thats not real, try again: ")
	player=getc(pname)
player.ai=False
if player.nm=="sealand":
	print("u picked sealand. respect. good luck")

turn=1
running=True
maxturns=30
gotnuked=0

while running==True:
	print("")
	print("--turn "+str(turn)+"/"+str(maxturns)+"--")
	if player.dead==True:
		print("u got conquered lol game over")
		running=False
		break
	if len(countries)==1:
		print("everyone else is gone. u won i guess. there is no trophy")
		running=False
		break
	print(player.nm+" army:"+str(player.army)+" money:"+str(player.money)+" uno cards:"+str(player.uno)+" nukes:"+str(player.nukes))
	if len(player.allies)>0:
		print("allies (for now): "+",".join(player.allies))

	#income, everyone gets some money every turn, no upkeep no nothing
	for k in countries:
		c=countries[k]
		if c.dead==False:
			c.money=c.money+int(c.money*0.1)+5

	#random event. 1 in 3 chance something dumb happens
	if random.random()<0.33:
		e=random.choice(EVENTS)
		vic=random.choice(list(countries.values()))
		if e[1]==0:
			print("NEWS: "+e[0]+vic.nm+" "+e[2]+"protest. they lost 10% of their army")
			vic.army=int(vic.army*0.9)
		else:
			print("NEWS: "+e[0]+str(abs(e[1]))+e[2]+vic.nm)
			if e[0].startswith("someone found"):
				vic.money=vic.money+e[1]
			else:
				vic.money=max(0,vic.money-abs(e[1]))

	act=ask("attack/build/ally/merge/nuke/spy/tax/pray/status/save/help/exit: ").strip().lower()

	if act=="exit":
		running=False
		break
	elif act=="help":
		print("help: type the words. the words do things. good luck")
		print("(this used up ur turn btw)")
	elif act=="status":
		showall()
	elif act=="build":
		amt=ask("how much (2 money each): ")
		try:
			amt=int(amt)
		except:
			amt=0
		player.build(amt)
	elif act=="attack":
		showall()
		t=ask("attack who: ")
		targ=getc(t)
		if targ==None or targ==player or targ.dead==True:
			print("bad target, wasted turn")
		else:
			won=player.attack(targ)
			if won==True:
				kill(targ)
			elif targ.dead==False and random.random()<0.3:
				#they're mad now
				print(targ.nm+" is mad and attacks u back")
				if targ.attack(player)==True:
					kill(player)
	elif act=="ally":
		t=ask("ally with who: ")
		targ=getc(t)
		if targ==None or targ==player:
			print("bad target")
		elif targ.nm in player.allies:
			print("ur already allies. calm down")
		else:
			#no actual accept/reject logic, they just always say yes, no AI decision at all
			player.allies.append(targ.nm)
			targ.allies.append(player.nm)
			print("ok now allies i guess. they promise not to attack u (they might attack u)")
	elif act=="merge":
		if len(player.allies)==0:
			print("no allies to merge with")
		else:
			t=ask("merge with which ally ("+",".join(player.allies)+"): ")
			targ=getc(t)
			if targ==None or targ.nm not in player.allies:
				print("bad ally name")
			else:
				newc=player.merge(targ)
				oldp=player
				kill(oldp)
				kill(targ)
				oldp.dead=False #we didnt actually die we just became a hyphen
				countries[newc.nm]=newc
				player=newc
				print("u are now "+newc.nm+". very official")
	elif act=="nuke":
		if player.nukes==0:
			if player.money>=100:
				yn=ask("u have no nukes. buy one for 100 money? y/n: ")
				if yn.strip().lower()=="y":
					player.money=player.money-100
					player.nukes=player.nukes+1
					print("u bought a nuke. it came with no instructions")
			else:
				print("nukes cost 100 money. u are broke")
		else:
			t=ask("nuke who: ")
			targ=getc(t)
			if targ==None or targ==player:
				print("bad target. the nuke is still in the box")
			else:
				player.nukes=player.nukes-1
				#quality control is not a feature of this game
				if random.random()<0.25:
					print("the nuke was installed backwards. it hit u instead. uno reverse")
					player.army=int(player.army/2)
					player.money=int(player.money/2)
					gotnuked=gotnuked+1
				else:
					print("BOOM. "+targ.nm+" lost most of their stuff")
					targ.army=int(targ.army/4)
					targ.money=int(targ.money/4)
					#nobody cares about nukes in this game. that is a missing feature
	elif act=="spy":
		t=ask("spy on who: ")
		targ=getc(t)
		if targ==None or targ==player:
			print("ur spy got lost")
		else:
			#the spy lies half the time. the spy is also paid in exposure
			if random.random()<0.5:
				print("spy report: "+targ.nm+" army="+str(targ.army)+" money="+str(targ.money))
			else:
				print("spy report: "+targ.nm+" army="+str(random.randint(1,999))+" money="+str(random.randint(1,999)))
			print("(the spy may or may not be lying)")
	elif act=="tax":
		print("u taxed everyone. money doubled")
		player.money=player.money*2
		if random.random()<0.3:
			print("the people revolted. half the army quit")
			player.army=int(player.army/2)
	elif act=="pray":
		r=random.random()
		if r<0.2:
			print("it worked?? +50 money")
			player.money=player.money+50
		elif r<0.3:
			print("u got an extra uno reverse card from the sky")
			player.uno=player.uno+1
		elif r<0.4:
			print("the goose heard u. -10 army")
			player.army=max(0,player.army-10)
		else:
			print("nothing happened")
	elif act=="save":
		#saves the game. loading is not implemented. this is a museum piece
		try:
			f=open("uno-save.txt","w")
			f.write("turn "+str(turn)+"\n")
			f.write("u were "+player.nm+"\n")
			f.write("loading not implemented, just remember it\n")
			f.close()
			print("saved to uno-save.txt. there is no load button")
		except:
			print("save failed. honestly expected")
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
		if r<0.05 and player.nm in c.allies:
			#betrayal. allies were a mistake
			print(c.nm+" was ur ally. was.")
			c.allies.remove(player.nm)
			if c.nm in player.allies:
				player.allies.remove(c.nm)
			if c.attack(player)==True:
				kill(player)
				break
		elif r<0.4:
			targs=[x for x in countries.values() if x is not c and x.dead==False and x.nm not in c.allies]
			if len(targs)>0:
				t2=random.choice(targs)
				w=c.attack(t2)
				if w==True:
					kill(t2)
					if t2 is player:
						break
		elif r<0.7 and c.money>10:
			c.build(int(c.money/4))
		elif r<0.72 and c.money>=100:
			c.money=c.money-100
			c.nukes=c.nukes+1
			print("NEWS: "+c.nm+" bought a nuke. should be fine")
		elif r<0.74 and c.nukes>0:
			c.nukes=c.nukes-1
			print("NEWS: "+c.nm+" nuked "+player.nm+". rude")
			player.army=int(player.army*0.75)
			player.money=int(player.money*0.75)
		#else do nothing, ai is lazy

	turn=turn+1
	if turn>maxturns:
		running=False

print("")
print("GAME OVER")
if player.dead==False:
	print("u survived with army="+str(player.army)+" money="+str(player.money))
	if gotnuked>0:
		print("u nuked urself "+str(gotnuked)+" time(s). legendary")
else:
	print("u lost, better luck next time i guess")
print("this has been uno-conquer, the bad old version. go play the real one instead")
