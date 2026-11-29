import json
import sys  
from pathlib import Path  
sys.path.append(str(Path(__file__).parent.parent))

from search.pipeline import answer

evalSets = []
foundInFive = 0
totalInFive = 0

correctNormal = 0
totalNormal = 0

correctCombined = 0
totalCombined = 0

correctNegatives = 0
totalNegatives = 0

totalUncertain = 0

incorrectQuestions = []
setId = 0

with open('tests/gold-set.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        line = line.strip()
        if line: 
            evalSets.append(json.loads(line))

for set in evalSets:
    setId += 1

    print(f"\nChecking following request: {set['request']}")
    ans, isSure, ids = answer(set["request"])
    print(f"\nReceived answer: {ans}")
    print(f"Answer is certain: {isSure}")
    if not isSure:
        totalUncertain += 1
    if set["type"] == "Negative":
        totalNegatives += 1 
        if "i apologize, but i was unable to find the answer to your question" in ans.lower():
            correctNegatives += 1
    else:
        correctIds = set["related_chunks"]
        for id in correctIds:
            totalInFive += 1
            if id in ids:
                foundInFive += 1
        if  ("i apologize, but i was unable to find the answer to your question" 
                            in ans.lower()):
            incorrectQuestions.append(setId)
        else:
            if set["type"] == "Normal":
                totalNormal += 1
                found = True
                for w in set["response"]:
                    if not w in ans:
                        found = False
                        break
                if found:
                    correctNormal += 1
                else:
                    incorrectQuestions.append(setId)
                    print("The answer is false!")

            if set["type"] == "Variable":
                totalNormal += 1
                found = False
                for w in set["response"]:
                    if w in ans:
                        found = True
                        break
                if found:
                    correctNormal += 1
                else:
                    incorrectQuestions.append(setId)
                    print("The answer is false!")
            if set["type"] == "Combined":
                totalCombined += 1
                found = True
                for w in set["response"]:
                    if not w in ans:
                        found = False
                        break
                if found:
                    correctCombined += 1
                else:
                    incorrectQuestions.append(setId)
                    print("The answer is false!")

print("\n\nResults:")
print(f"Recall@5: {foundInFive / totalInFive}")
print(f"Certainty: {(len(evalSets) - totalUncertain) / len(evalSets)}")
print(f"Correctly answered Normal queries: {correctNormal} / {totalNormal} = {correctNormal / totalNormal}")
print(f"Correctly answered Combined queries: {correctCombined} / {totalCombined} = {correctCombined / totalCombined}")
print(f"Correctly answered Negative queries: {correctNegatives} / {totalNegatives} = {correctNegatives / totalNegatives}")
print(f"Incorrectly answered queries: {incorrectQuestions}")