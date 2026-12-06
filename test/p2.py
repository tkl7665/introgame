
def solution(points:list[list[int]]):
	retval=False
	if len(points)==4:
		distList=calculateDistance(points)
		distList.sort()
		print(distList)

		sideA=distList[0]
		if sideA>0:
			if sideA==distList[1] and sideA==distList[2] and sideA==distList[3]:
				longSide=distList[4]
				if longSide==distList[5]:
					if sideA*2==longSide:
						retval=True
					else:
						print(f'Failed Pythagorean Therom {sideA}*2!={longSide}')
				else:
					print(f'Diagonals are not equal {longSide}:{distList[5]}')
			else:
				print(f'First 4 shortest edges are not equal {distList[:4]}')
		else:
			print(f'First side is length {sideA}')
	else:
		print(f'Expected 4 coordinates gotten {len(points)}')

	return retval

def sqDist(p1,p2):
	dx=p2[0]-p1[0]
	dy=p2[1]-p1[1]
	return (dx*dx)+(dy*dy)

def calculateDistance(points:list[list[int]]):
	retval=[]
	length=len(points)

	for i in range(length):
		for j in range(i+1,length):
			dist=sqDist(points[i],points[j])
			retval.append(dist)
	return retval

def noDuplicate(points:list[list[int]]):
	i=0
	dup=False

	while not dup and i<len(points):
		dup=checkDuplicate(points[i],points[i+1:])
		i+=1
	return dup

def checkDuplicate(pt1:list[int],points:list[list[int]]):
	i=0
	dup=False

	while not dup and i<len(points):
		pt=points[i]
		dup=pt1[0]==pt[0] and pt1[1]==pt[1]
		i+=1
	return dup

if __name__=='__main__':
	points=[[0,0],[2,0],[2,2],[0,2]]#valid simple square
	result=solution(points)
	print(f'Retval: {result}')
