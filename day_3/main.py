class spot:
    def __init__(self, char, x, y):
        if char == '#':
            self.isTree = True
        else:
            self.isTree = False

        self.x = x
        self.y = y

    def __str__(self):
        if self.isTree:
            return '#'
        else:
            return '.'

    def getDistanceX(self, spot):
        return spot.x - self.x

    def getDistanceY(self, spot):
        return spot.y - self.y


class forestObj:
    def __init__(self, forest_str):
        row = 0
        col = 0
        forest = []

        for char in forest_str:
            if col == 0:
                forest.append([])
            if char == '\n':
                row = row + 1
                col = 0
                continue
            forest[row].append(spot(char, col, row))
            col = col + 1

        self.forest = forest
        self.height = len(forest)
        self.width = len(forest[0])

    def __str__(self):
        output = ''
        for row in self.forest:
            for col in row:
                output = output + col.__str__()

            output = output + '\n'
        return output


def getForest():
    with open('./input.txt') as f:
        return f.read().strip()


def getForestSize(forest):
    return forest.index('\n') - 1


forestObj = forestObj(getForest())
forest = forestObj.forest

print(forestObj)

noSquares = 0
for x in range(forestObj.height):
    trees = []
    for y in range(forestObj.width):
        if forest[x][y].isTree:
            trees.append(forest[x][y])

    if len(trees) >= 2:
        for cornerLeftTopIndex in range(len(trees) - 1):
            cornerLeftTopSpot = trees[cornerLeftTopIndex]
            for cornerRightTopIndex in range(len(trees[cornerLeftTopIndex + 1:])):
                cornerRightTopSpot = trees[cornerRightTopIndex +
                                           cornerLeftTopIndex + 1]
                distance = cornerLeftTopSpot.getDistanceX(cornerRightTopSpot)
                if cornerLeftTopSpot.y + distance >= forestObj.height:
                    continue

                cornerLeftBottom = spot('t',
                                        cornerLeftTopSpot.x,
                                        cornerLeftTopSpot.y + distance)

                cornerRightBottom = spot('t',
                                         cornerRightTopSpot.x,
                                         cornerRightTopSpot.y + distance)

                cornersAreTrees = forest[cornerLeftBottom.y][cornerLeftBottom.x].isTree \
                    and forest[cornerRightBottom.y][cornerRightBottom.x].isTree

                if cornersAreTrees:
                    noSquares = noSquares + 1

print(forestObj)
print(noSquares)
