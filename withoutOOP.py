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



def initCentroids(listofx, listofy, K):
    return [(listofx[i],listofy[i]) for i in range(K)]

def initClusters(K):
    clusters = [[[],[]] for i in range(K)]
    return clusters

def rebuildClusters(pointCount, Centroids, listofx, listofy, K):
    clusters = initClusters(K)
    for i in range(pointCount):
        distances = [Distance(listofx[i],Centroids[j][0],listofy[i],Centroids[j][1]) for j in range(K)]
        minDistance = min(distances)
        clusterIndex = distances.index(minDistance)
        clusters[clusterIndex][0].append(listofx[i])
        clusters[clusterIndex][1].append(listofy[i])
    
    return clusters

    

def reCalclculateCentroids(clusters, K):
    NewCentroids = [[Average(clusters[i][0]),Average(clusters[i][1])] for i in range(K)]
    return NewCentroids

def calculateLossValue(NewCentroids, Centroids,K):
    lossValue = sum([Distance(NewCentroids[i][0],Centroids[i][0],NewCentroids[i][1],Centroids[i][1]) for i in range(K)])
    return lossValue

def K_Means_iteration(pointCount,listofx, listofy, Centroids, K ):
    clusters = rebuildClusters(pointCount,Centroids,listofx,listofy,K)
    NewCentroids = reCalclculateCentroids(clusters,K)
    lossValue = calculateLossValue(NewCentroids,Centroids,K)
    return (clusters,lossValue,NewCentroids)


def showClusters(clusters, Xlabel, Ylabel, K,  Colors):
    for i in range(K):
        plt.scatter(clusters[i][0],clusters[i][1],color=Colors[i])
    plt.show()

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

Centroids = initCentroids(listofx, listofy,K)
while iterations >= 0:
    clusters, loss, Centroids = K_Means_iteration(pointCount,listofx, listofy, Centroids, K )
    print("Epoch = %d"%(totalIterations - iterations+1 ))
    print("Loss Function = %0.4f"%(loss))
    if(loss <Minimumloss):
        break
    iterations -= 1

Colors = ["red", "blue", "green", "black", "yellow", "purple","magenta"]
showClusters(clusters, Xlabel, Ylabel, K , Colors)
