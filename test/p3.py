import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans

def solution(train,test,k):
	model=KMeans(n_clusters=k,random_state=17,n_init=10)
	scaler=StandardScaler()

	try:
		trainDF,testDF=prepareFeatures(train,test)

		scaledTrain=scaler.fit_transform(trainDF)
		scaledTest=scaler.transform(testDF)

		model.fit(scaledTrain)
		predictions=model.predict(scaledTest)
		retval=predictions.tolist()
	except Exception as e:
		#log errors here
		print(e)
		retval=[]

	return retval

def prepareFeatures(train,test):
	trainDF=pd.DataFrame(train).select_dtypes(include='number')
	testDF=pd.DataFrame(test)

	features=trainDF.columns
	diff=features.difference(testDF.columns)
	if diff.empty:
		testDF=testDF.loc[:,features]
		if testDF.select_dtypes(include='number').shape[1]==testDF.shape[1]:
			#we should log what are the values and information used for training & testing
			pass
		else:
			raise ValueError(f'Test Features Not Number: {testDF}')
	else:
		raise ValueError(f'Missing Features: {list(diff)}')

	return trainDF,testDF

if __name__=='__main__':
	train = pd.DataFrame({
		    "income": [40000, 45000, 150000, 160000],
			    "debt_ratio": [0.2, 0.3, 0.7, 0.8],
				    "region": ["SG", "SG", "MY", "SG"]
					})

	test = pd.DataFrame({
		    "income": [42000, 155000],
			    "debt_ratio": [0.25, 0.75],
				    "region": ["MY", "SG"]
					})
	result=solution(train,test,k=2)
	print(f'Retval: {result}')
