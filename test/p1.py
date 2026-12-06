import os
from datetime import date

MIN_SIZE=240*1024
MIN_DAY=31
MIN_MONTH=1
MIN_YEAR=1990
MIN_DATE=date(MIN_YEAR,MIN_MONTH,MIN_DAY)

MONTH_MAP={'JAN':1,'FEB':2,'MAR':3,'APR':4,'MAY':5,'JUN':6,'JUL':7,'AUG':8,'SEP':9,'OCT':10,'NOV':11,'DEC':12}

CODELIST=[True,False,'Excepted 5 values','Excepted int','Invalid Day','Invalid Month','Invalid Year','Invalid Date','Unknown']

def solution(s):
	retval=[]
	slist=s.split('\n')

	errors=[]
	for entry in slist:
		entry=entry.strip()
		values=entry.strip().split()
		if len(values)==5:#assume must be 5 entries
			code=processValues(values)
			if code==0:
				retval.append(entry)
			else:
				errors.append({entry:CODELIST[code]})
		else:
			errors.append({entry:CODELIST[2]})

	print(errors)
	print(retval)
	return len(retval)

def processValues(values):
	fsize=values[0]

	vfile=validFileSize(fsize)
	code=validDate(values[1],values[2],values[3]) if vfile==0 else vfile

	return code

def checkDay(day):
	try:
		day=int(day)
		code=0 if day>0 and day<=31 else 4
		#invalid against month will be checked later
	except Exception as e:
		code=4
		day=-1

	return day,code

def checkMonth(month):
	try:
		month=month.upper()
		month=MONTH_MAP[month]
		code=0
	except Exception as e:
		code=5
		month=-1
	return month,code

def checkYear(year):
	try:
		year=int(year)
		code=0
	except Exception as e:
		code=6
	return year,code

def validDate(day,month,year):
	day,code=checkDay(day)
	if code==0:
		month,code=checkMonth(month)
		if code==0:
			year,code=checkYear(year)
			if code==0:
				code=compareDate(year,month,day)
	return code

def compareDate(year,month,day):
	try:
		fdate=date(year,month,day)
		code=0 if fdate>MIN_DATE else 1
	except Exception as e:
		code=7
	return code

def validFileSize(fsize):
	try:
		fsize=int(fsize)
		code=0 if fsize>=MIN_SIZE else 1
	except Exception as e:
		code=3
	return code

if __name__=='__main__':
	S="""779091968 23 Sep 2009 system.zip
	245760 31 Jan 1990 old.zip
	245760 01 Feb 1990 exact_size.zip
	245759 05 Mar 2000 small.zip
	300000 01 Jan 1988 legacy.zip
	300000 01 Feb 1990 good.zip"""

	result=solution(S)
	print(f'Retval: {result}')
