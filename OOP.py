import matplotlib.pyplot as plt
def Average(lst): 
    return sum(lst)/len(lst)
    

def Distance(point1X, point2X, point1Y, point2Y):
    return ((point1X - point2X) ** 2 + (point1Y - point2Y) ** 2) ** 0.5
    

def readPoints(fileName):
    file = open(fileName,"r")
    lines = file.read().split('\n')
    lines = lines[1:-1]
    pointCount = len(lines)
    file.close()
    columns = [line.split(',') for line in lines]
    listofx = list(map(float,[row[0] for row in columns]))
    listofy = list(map(float,[row[1] for row in columns]))
    return (listofx,listofy,pointCount)

class KMeans:
    def __init__(self, K, totalIterations=50, Minimumloss=0.0001):
        self.K = K
        self.totalIterations = totalIterations
        self.Minimumloss = Minimumloss
        self.Centroids = []
        self.clusters = []



    def initCentroids(self,listofx, listofy):
        self.Centroids = [(listofx[i],listofy[i]) for i in range(self.K)]

    def initClusters(self):
        self.clusters = [[[],[]] for i in range(self.K)]

    def rebuildClusters(self,pointCount, listofx, listofy):
        self.initClusters()
        for i in range(pointCount):
            distances = [Distance(listofx[i],self.Centroids[j][0],listofy[i],self.Centroids[j][1]) for j in range(self.K)]
            minDistance = min(distances)
            clusterIndex = distances.index(minDistance)
            self.clusters[clusterIndex][0].append(listofx[i])
            self.clusters[clusterIndex][1].append(listofy[i])
        

        

    def reCalclculateCentroids(self):
        NewCentroids = [[Average(self.clusters[i][0]),Average(self.clusters[i][1])] for i in range(self.K)]
        return NewCentroids

    def calculateLossValue(self,NewCentroids):
        lossValue = sum([Distance(NewCentroids[i][0],self.Centroids[i][0],NewCentroids[i][1],self.Centroids[i][1]) for i in range(self.K)])
        return lossValue

    def K_Means_iteration(self,pointCount,listofx, listofy):
        self.rebuildClusters(pointCount,listofx,listofy)
        NewCentroids = self.reCalclculateCentroids()
        lossValue = self.calculateLossValue(NewCentroids)
        return (lossValue,NewCentroids)


    def showClusters(self,Xlabel, Ylabel,  Colors):
        for i in range(self.K):
            plt.scatter(self.clusters[i][0],self.clusters[i][1],color=Colors[i])
        plt.xlabel(Xlabel)
        plt.ylabel(Ylabel)
        plt.show()
    
    def fit(self,listofx,listofy,pointCount):
        self.initCentroids(listofx,listofy)
        iterations = self.totalIterations
        while iterations >= 0:
            loss, self.Centroids = self.K_Means_iteration(pointCount,listofx, listofy)
            print("Epoch = %d"%(self.totalIterations - iterations+1 ))
            print("Loss Function = %0.4f"%(loss))
            if(loss <Minimumloss):
                break
            iterations -= 1



# Please do not change after this point

listofx, listofy, pointCount = readPoints("data.csv")
Xlabel = "X"
Ylabel = "Y"

plt.scatter(listofx, listofy)
plt.xlabel(Xlabel)
plt.ylabel(Ylabel)
plt.show()


totalIterations = 50
iterations = totalIterations
K = 6
Minimumloss = 0.0001
Colors = ["red", "blue", "green", "black", "yellow", "purple","magenta"]

kmeans = KMeans(K,totalIterations,Minimumloss)

kmeans.fit(listofx,listofy,pointCount)

kmeans.showClusters(Xlabel, Ylabel,Colors)
