with open("inputs/day1-ids.txt", "r") as f:
    ids = f.read().split()

idCounts = {}
for id in ids:
    if id not in idCounts:
        idCounts[id] = 1
    else:
        idCounts[id]+=1

topThreeIds = {"id1":0, "id2":0, "id3":0}
for id, count in idCounts.items():
    for topId, topCount in topThreeIds.items():
        if count > topCount:
            topThreeIds[id] = topThreeIds.pop(topId)
            topThreeIds[id] = count
            break

print(topThreeIds)

bottomThreeIds = {"id1":8, "id2":8, "id3":8}
for id, count in idCounts.items():
    for topId, topCount in bottomThreeIds.items():
        if count < topCount:
            bottomThreeIds[id] = bottomThreeIds.pop(topId)
            bottomThreeIds[id] = count
            break

print(bottomThreeIds)