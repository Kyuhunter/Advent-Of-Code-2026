waypoints = ["r", "o", "y", "g", "b", "v"]


def getDistances():
    distances = dict()
    for point in waypoints:
        for nextPoint in waypoints:
            distance = waypoints.index(nextPoint) - waypoints.index(point)
            if distance <= 0:
                distance = len(waypoints) + distance

            distances[point + nextPoint] = distance
    return distances


def getProgram():
    with open('./input2.txt') as f:
        return f.read().strip()


def calcDistance():
    distances = getDistances()
    program = getProgram()
    totalDistance = 0
    currentPoint = "r"

    for point in program:
        distance = distances.get(currentPoint + point)
        totalDistance = totalDistance + distance
        currentPoint = point

    return totalDistance


print(calcDistance())
