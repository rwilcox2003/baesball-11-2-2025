#prioritize by (prefence + postion rank) / their cost minus average cost, lowest number means they get hired

import csv

rankingPref =  "greedyPositions.csv"
playerRankL = "greedyPlayers.csv"
cheatNum = 0
budget = 180
currentBudget = 0
remaingBudget = 180
fields = []
playerPref = []
pStats = []
trueRanking = []
draftResults = []

positionImportance = {}
with open(rankingPref, 'r') as csvfileA:
    csvreader = csv.DictReader(csvfileA)
    
    for row in csvreader:
        position = row['Position']
        rank = int(row['Rank'])
        positionImportance[position] = rank

with open(playerRankL, 'r') as csvfileB:
    csvreader = csv.DictReader(csvfileB)
    
    fields = next(csvreader)
    for row in csvreader:
        cheatNum = cheatNum +1
        pName = row['Player']
        pPosition = row['Position']
        pPrice = int(row['Cost'])
        pPosRank = int(row['Prank'])
        
        if pPosition in positionImportance:
            posScore = positionImportance[pPosition]
            pValue = (posScore + pPosRank ) / (pPrice-13.1)
        
        trueRanking.append({
            'name' : pName,
            'position' : pPosition,
            'price' : pPrice,
            'pval' : pValue
            })
        
    def quicksort(players):
        if len(players) <= 1:
            return players
        pivot = players[len(players) // 2]['pval']
        left = [p for p in players if p['pval'] < pivot]
        middle = [p for p in players if p['pval'] == pivot]
        right = [p for p in players if p['pval'] > pivot]
        return quicksort(left) + middle + quicksort(right)
        
    trueRanking = quicksort(trueRanking)

for player in trueRanking:
    if currentBudget +player['price'] <= budget:
        currentBudget += player['price']
        draftResults.append(player)

print(f"\n=== Draft Board (Budget Cap: {budget}) ===")
print(f"{'Rank':<5}{'Name':<20}{'Pos':<8}{'Remaining':<12}{'Value':<8}")
for rank, player in enumerate(draftResults, start=1):
    print(f"{rank:<5}{player['name']:<20}{player['position']:<8}"
          f"{player['price']:<12}{player['pval']:<8}")
    
print(f"\nTotal Spent: {currentBudget}")
print(f"Budget Remaining: {budget - currentBudget}")